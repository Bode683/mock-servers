#!/usr/bin/env python3
"""Phase 1 (Task 1.1): reseed the usr1 bucket for the Users/Invite/Roles flow.

- organization_users becomes a LIST (multi-tenant), aligned to ORG_A / ORG_B
  so the app can scope the users list to the active org.
- adds `status` ("active" | "pending") and an invite `token` field.
- deterministic ids/usernames so list + curl tests are stable.

The /users/user CRUD route (POST/PATCH/DELETE) is untouched; it already
persists writes into this bucket in memory until the next restart.

Idempotent: re-running replaces the usr1 bucket contents.
"""
import json, shutil

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

# Test orgs (seeded in org1, same as Phase 0 accounts)
ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"  # acme-network-solutions
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"  # techwave-systems


def ou(org, is_admin, is_owner=False):
    return {"organization": org, "is_admin": is_admin, "is_owner": is_owner}


def user(uid, username, first, last, *, is_superuser, is_staff, org_users,
         status="active", token=None):
    return {
        "id": uid, "username": username, "first_name": first, "last_name": last,
        "email": f"{username}@wiweeb.dev", "email_verified": status == "active",
        "password": "pbkdf2_sha256$260000$mock$hashedpassword",
        "bio": "", "url": "", "company": "Wiweeb", "location": "",
        "phone_number": None, "birth_date": None, "notes": "",
        "is_active": status == "active", "is_staff": is_staff,
        "is_superuser": is_superuser,
        "last_login": "2026-06-01T09:00:00.000Z" if status == "active" else None,
        "date_joined": "2024-01-01T08:00:00.000Z",
        "groups": [], "user_permissions": [],
        "organization_users": org_users,
        "status": status,
        "invite_token": token,
    }


# Deterministic seed users spread across ORG_A and ORG_B.
USERS = [
    user("a0000001-0000-0000-0000-000000000001", "amina.admin", "Amina", "Admin",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_A, True)]),
    user("a0000002-0000-0000-0000-000000000002", "owen.owner", "Owen", "Owner",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_A, True, True)]),
    user("a0000003-0000-0000-0000-000000000003", "vera.viewer", "Vera", "Viewer",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_A, False)]),
    user("a0000004-0000-0000-0000-000000000004", "nora.newhire", "Nora", "Newhire",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_A, False)]),
    user("b0000001-0000-0000-0000-000000000001", "bruno.admin", "Bruno", "Admin",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_B, True)]),
    user("b0000002-0000-0000-0000-000000000002", "bella.viewer", "Bella", "Viewer",
         is_superuser=False, is_staff=False, org_users=[ou(ORG_B, False)]),
    # A pre-seeded pending invite in ORG_A to demo the accept flow without
    # first having to invite (token is fixed for a deterministic curl/test).
    user("a0000099-0000-0000-0000-000000000099", "pending.invitee", "Pending",
         "Invitee", is_superuser=False, is_staff=False,
         org_users=[ou(ORG_A, False)], status="pending",
         token="seed-invite-token-org-a"),
]

for b in d["data"]:
    if b.get("id") == "usr1":
        b["value"] = json.dumps(USERS)
        b["documentation"] = ("Users (Phase 1). organization_users is a list; "
                              "status active|pending + invite_token for invites.")
        break

json.dump(d, open(PATH, "w"), indent=1)
print(f"OK. usr1 reseeded with {len(USERS)} users.")
for u in USERS:
    orgs = ",".join(("A" if o["organization"] == ORG_A else "B") +
                    ("*" if o.get("is_owner") else "+" if o["is_admin"] else "-")
                    for o in u["organization_users"])
    print(f"  {u['username']:18} status={u['status']:8} orgs[{orgs}]")
