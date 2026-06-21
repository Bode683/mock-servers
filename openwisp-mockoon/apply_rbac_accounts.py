#!/usr/bin/env python3
"""Phase 0 (Task 0.2 + 0.6): add 4 role-spread login accounts, credential-keyed
token endpoint, and auth/me that returns the matching account.

Idempotent: re-running replaces the accounts bucket + token/auth.me routes.
"""
import json, base64, copy, shutil, uuid, sys

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

# ── Test orgs (already seeded in org1) ────────────────────────────────
ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"  # acme-network-solutions
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"  # techwave-systems

def ou(org, is_admin, is_owner):
    return {"organization": org, "is_admin": is_admin, "is_owner": is_owner}

def user(uid, username, first, last, *, is_superuser, is_staff, org_users):
    return {
        "id": uid, "username": username, "first_name": first, "last_name": last,
        "email": f"{username}@wiweeb.dev", "email_verified": True,
        "bio": "", "url": "", "company": "Wiweeb", "location": "",
        "phone_number": None, "birth_date": None, "notes": "",
        "is_active": True, "is_staff": is_staff, "is_superuser": is_superuser,
        "last_login": "2026-06-01T09:00:00.000Z",
        "date_joined": "2024-01-01T08:00:00.000Z",
        "groups": [], "user_permissions": [],
        "organization_users": org_users,
    }

# Stable UUIDs so tokens are deterministic
ID_SUPER = "11111111-1111-1111-1111-111111111111"
ID_DELE  = "22222222-2222-2222-2222-222222222222"
ID_ADMIN = "33333333-3333-3333-3333-333333333333"
ID_VIEW  = "44444444-4444-4444-4444-444444444444"

ACCOUNTS = [
    # Super Admin (owner) — superuser, bypasses tenant scoping, owns org A
    user(ID_SUPER, "superadmin", "Sara", "Owner",
         is_superuser=True, is_staff=True,
         org_users=[ou(ORG_A, True, True)]),
    # Super Admin Delegate — staff, admin of A and B, owns none
    user(ID_DELE, "delegate", "Dan", "Delegate",
         is_superuser=False, is_staff=True,
         org_users=[ou(ORG_A, True, False), ou(ORG_B, True, False)]),
    # Admin — admin of org A only
    user(ID_ADMIN, "admin", "Amina", "Admin",
         is_superuser=False, is_staff=False,
         org_users=[ou(ORG_A, True, False)]),
    # Viewer — member (not admin) of org B only
    user(ID_VIEW, "viewer", "Victor", "Viewer",
         is_superuser=False, is_staff=False,
         org_users=[ou(ORG_B, False, False)]),
]

# ── Deterministic fake JWT per account (decode-able sub claim) ─────────
def b64url(obj):
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")

HEADER = b64url({"alg": "none", "typ": "JWT"})
IAT, EXP = 1750000000, 1900000000  # fixed → deterministic token strings

def make_token(acc):
    payload = b64url({
        "sub": acc["id"], "user_id": acc["id"], "username": acc["username"],
        "email": acc["email"], "iat": IAT, "exp": EXP,
    })
    return f"{HEADER}.{payload}.mock-signature"

TOKENS = {acc["username"]: make_token(acc) for acc in ACCOUNTS}

# ── Upsert the accounts data bucket ───────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "accounts"]
d["data"].append({
    "uuid": str(uuid.uuid4()), "id": "accounts", "name": "Login Accounts",
    "documentation": "4 role-spread login accounts (Phase 0 RBAC). "
                     "organization_users is a list (multi-tenant).",
    "value": json.dumps(ACCOUNTS),
})

# ── Rebuild token + auth/me routes ────────────────────────────────────
def base_response(uuid_str, body, *, default=False, rules=None, label=""):
    return {
        "uuid": uuid_str, "body": body, "latency": 0, "statusCode": 200,
        "label": label, "headers": [{"key": "Content-Type", "value": "application/json"}],
        "bodyType": "INLINE", "filePath": "", "databucketID": "",
        "sendFileAsBody": False, "rules": rules or [], "rulesOperator": "OR",
        "disableTemplating": False, "fallbackTo404": False, "default": default,
        "crudKey": "id", "callbacks": [],
    }

# token: one rule-matched response per account, matched by username OR email
# (the login form labels the field "email" but users may type either).
token_responses = []
for acc in ACCOUNTS:
    u = acc["username"]
    resp = base_response(
        str(uuid.uuid4()),
        json.dumps({"token": TOKENS[u]}),
        rules=[
            {"target": "body", "modifier": "username", "value": u,
             "operator": "equals", "invert": False},
            {"target": "body", "modifier": "username", "value": acc["email"],
             "operator": "equals", "invert": False},
            {"target": "body", "modifier": "email", "value": acc["email"],
             "operator": "equals", "invert": False},
        ],
        label=f"token:{u}",
    )
    resp["rulesOperator"] = "OR"
    token_responses.append(resp)
# default fallthrough (unknown username) → superadmin token
token_responses.append(base_response(
    str(uuid.uuid4()), json.dumps({"token": TOKENS["superadmin"]}),
    default=True, label="token:default(superadmin)"))

# auth/me: match Authorization header == "Bearer <token>", return account
me_responses = []
for i, acc in enumerate(ACCOUNTS):
    u = acc["username"]
    me_responses.append(base_response(
        str(uuid.uuid4()),
        "{{data 'accounts' '%d'}}" % i,
        rules=[{"target": "header", "modifier": "Authorization",
                "value": f"Bearer {TOKENS[u]}", "operator": "equals",
                "invert": False}],
        label=f"me:{u}",
    ))
me_responses.append(base_response(
    str(uuid.uuid4()), "{{data 'accounts' '0'}}",
    default=True, label="me:default(superadmin)"))

for r in d["routes"]:
    if r.get("endpoint") == "users/token/" and r.get("method") == "post":
        r["responses"] = token_responses
        r["responseMode"] = None
    if r.get("endpoint") == "auth/me/" and r.get("method") == "get":
        r["responses"] = me_responses
        r["responseMode"] = None

json.dump(d, open(PATH, "w"), indent=1)
print("OK. Accounts + token/auth.me rewritten.")
print("Demo credentials (username, any password):")
for acc in ACCOUNTS:
    role = ("superuser" if acc["is_superuser"] else
            "delegate(staff)" if acc["is_staff"] else
            "admin" if any(o["is_admin"] for o in acc["organization_users"]) else "viewer")
    orgs = ",".join(("A" if o["organization"] == ORG_A else "B") +
                    ("*" if o["is_owner"] else "+" if o["is_admin"] else "-")
                    for o in acc["organization_users"])
    print(f"  {acc['username']:11} role={role:16} orgs[{orgs}]")
