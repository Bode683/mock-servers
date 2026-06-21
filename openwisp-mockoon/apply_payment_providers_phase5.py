#!/usr/bin/env python3
"""Phase 5 (Task 5.1): add the pay1 bucket + CRUD + admin list + public view.

Payment providers each tenant can enable/disable. Providers: MTN MoMo,
Orange Money, Card. Spread across ORG_A / ORG_B.

Public GET (/subscriptions/payment-providers/public) returns only enabled
providers — for the future captive portal.

Idempotent: re-running replaces the pay1 bucket + all three routes.
"""
import json, shutil, uuid as uuidmod

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"

PROVIDERS = [
    # ── ORG_A ────────────────────────────────────────────────────────
    {
        "id": "pp000001-0000-0000-0000-000000000001",
        "provider": "mtn-momo",
        "display_name": "MTN MoMo",
        "enabled": True,
        "config": {
            "merchant_id": "MTN_ACME_001",
            "api_key": "***",
            "environment": "sandbox",
        },
        "organization": ORG_A,
        "created": "2024-01-10T09:00:00Z",
        "modified": "2024-01-10T09:00:00Z",
    },
    {
        "id": "pp000002-0000-0000-0000-000000000002",
        "provider": "orange-money",
        "display_name": "Orange Money",
        "enabled": True,
        "config": {
            "merchant_id": "OM_ACME_001",
            "api_key": "***",
            "environment": "sandbox",
        },
        "organization": ORG_A,
        "created": "2024-01-10T09:00:00Z",
        "modified": "2024-01-10T09:00:00Z",
    },
    {
        "id": "pp000003-0000-0000-0000-000000000003",
        "provider": "card",
        "display_name": "Credit / Debit Card",
        "enabled": False,
        "config": {
            "gateway": "stripe",
            "publishable_key": "pk_test_***",
        },
        "organization": ORG_A,
        "created": "2024-02-01T09:00:00Z",
        "modified": "2024-02-01T09:00:00Z",
    },
    # ── ORG_B ────────────────────────────────────────────────────────
    {
        "id": "pp000004-0000-0000-0000-000000000004",
        "provider": "mtn-momo",
        "display_name": "MTN MoMo",
        "enabled": True,
        "config": {
            "merchant_id": "MTN_TW_001",
            "api_key": "***",
            "environment": "production",
        },
        "organization": ORG_B,
        "created": "2024-03-01T09:00:00Z",
        "modified": "2024-03-01T09:00:00Z",
    },
    {
        "id": "pp000005-0000-0000-0000-000000000005",
        "provider": "orange-money",
        "display_name": "Orange Money",
        "enabled": False,
        "config": {
            "merchant_id": "",
            "api_key": "",
            "environment": "sandbox",
        },
        "organization": ORG_B,
        "created": "2024-03-01T09:00:00Z",
        "modified": "2024-03-01T09:00:00Z",
    },
    {
        "id": "pp000006-0000-0000-0000-000000000006",
        "provider": "card",
        "display_name": "Credit / Debit Card",
        "enabled": False,
        "config": {
            "gateway": "stripe",
            "publishable_key": "",
        },
        "organization": ORG_B,
        "created": "2024-03-01T09:00:00Z",
        "modified": "2024-03-01T09:00:00Z",
    },
]

# ── Upsert pay1 bucket ────────────────────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "pay1"]
d["data"].append({
    "uuid": str(uuidmod.uuid4()),
    "id": "pay1",
    "name": "Payment Providers",
    "documentation": (
        "Phase 5 admin payment provider config. "
        "Each tenant has its own set of provider entries (MTN MoMo, Orange Money, Card). "
        "`enabled` flag controls what the captive portal can offer. "
        "3 ORG_A entries, 3 ORG_B entries."
    ),
    "value": json.dumps(PROVIDERS),
})

# ── Helpers ───────────────────────────────────────────────────────────
def inline_resp(body, *, label=""):
    return {
        "uuid": str(uuidmod.uuid4()), "body": body, "latency": 0,
        "statusCode": 200, "label": label,
        "headers": [{"key": "Content-Type", "value": "application/json"}],
        "bodyType": "INLINE", "filePath": "", "databucketID": "",
        "sendFileAsBody": False, "rules": [], "rulesOperator": "OR",
        "disableTemplating": False, "fallbackTo404": False, "default": True,
        "crudKey": "id", "callbacks": [],
    }


def crud_resp(bucket_id):
    return {
        "uuid": str(uuidmod.uuid4()), "body": "", "latency": 0,
        "statusCode": 200, "label": f"{bucket_id} data bucket",
        "headers": [],
        "bodyType": "DATABUCKET", "filePath": "", "databucketID": bucket_id,
        "sendFileAsBody": False, "rules": [], "rulesOperator": "OR",
        "disableTemplating": False, "fallbackTo404": False, "default": True,
        "crudKey": "id", "callbacks": [],
    }


LIST_UUID = str(uuidmod.uuid4())
CRUD_UUID = str(uuidmod.uuid4())
PUB_UUID  = str(uuidmod.uuid4())

list_route = {
    "uuid": LIST_UUID,
    "type": "http",
    "documentation": "Payment providers admin list — paginated envelope",
    "method": "get",
    "endpoint": "subscriptions/payment-providers",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'pay1'}},\"count\":{{data 'pay1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="pay1 paginated list",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

crud_route = {
    "uuid": CRUD_UUID,
    "type": "crud",
    "documentation": "Payment providers CRUD — pay1 bucket",
    "method": "",
    "endpoint": "subscriptions/payment-providers",
    "responses": [crud_resp("pay1")],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

public_route = {
    "uuid": PUB_UUID,
    "type": "http",
    "documentation": "Payment providers public view — enabled only (for captive portal)",
    "method": "get",
    "endpoint": "subscriptions/payment-providers/public",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'pay1'}},\"count\":{{data 'pay1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="pay1 public list (enabled filter client-side)",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# ── Remove old pay1 routes ────────────────────────────────────────────
old_uuids = {
    r["uuid"] for r in d["routes"]
    if "payment-providers" in r.get("endpoint", "")
}
d["routes"] = [r for r in d["routes"] if r["uuid"] not in old_uuids]
d["rootChildren"] = [
    e for e in d.get("rootChildren", [])
    if e.get("type") != "route" or e.get("uuid") not in old_uuids
]

# ── Insert before options/* catch-all ────────────────────────────────
opts_uuid = next(
    r["uuid"] for r in d["routes"]
    if r.get("endpoint") == "*" and r.get("method") == "options"
)
opts_rc_idx = next(
    i for i, e in enumerate(d["rootChildren"])
    if e.get("uuid") == opts_uuid
)

d["routes"].insert(0, crud_route)
d["routes"].insert(0, list_route)
d["routes"].insert(0, public_route)
d["rootChildren"].insert(opts_rc_idx, {"type": "route", "uuid": CRUD_UUID})
d["rootChildren"].insert(opts_rc_idx, {"type": "route", "uuid": LIST_UUID})
d["rootChildren"].insert(opts_rc_idx, {"type": "route", "uuid": PUB_UUID})

# ── Sanity check ──────────────────────────────────────────────────────
rc_uuids = {e["uuid"] for e in d["rootChildren"] if e.get("type") == "route"}
route_uuids = {r["uuid"] for r in d["routes"]}
assert rc_uuids == route_uuids, f"rootChildren/routes mismatch: {rc_uuids ^ route_uuids}"

json.dump(d, open(PATH, "w"), indent=1)
print(f"OK. pay1 seeded with {len(PROVIDERS)} provider entries + list + CRUD + public routes.")
print(f"rootChildren: {len(d['rootChildren'])} entries, routes: {len(d['routes'])}")
for p in PROVIDERS:
    org = "A" if p["organization"] == ORG_A else "B"
    state = "enabled" if p["enabled"] else "disabled"
    print(f"  [{org}] {p['display_name']} ({state})")
