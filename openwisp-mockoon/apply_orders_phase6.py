#!/usr/bin/env python3
"""Phase 6 (Task 6.1): add the ord1 bucket + CRUD + paginated list.

Orders reference plans + payment providers. Each order has a payment record
embedded. Spread across ORG_A / ORG_B. Admin views are read-mostly; the
captive portal will POST here later.

Idempotent: re-running replaces the ord1 bucket + both routes.
"""
import json, shutil, uuid as uuidmod

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"

# Plan IDs from Phase 4
PLAN_A_DAILY   = "p0000001-0000-0000-0000-000000000001"
PLAN_A_WEEKLY  = "p0000002-0000-0000-0000-000000000002"
PLAN_A_PPU     = "p0000004-0000-0000-0000-000000000004"
PLAN_B_DAILY   = "p0000005-0000-0000-0000-000000000005"
PLAN_B_PPU     = "p0000006-0000-0000-0000-000000000006"

# Provider IDs from Phase 5
PROV_A_MOMO    = "pp000001-0000-0000-0000-000000000001"
PROV_A_ORANGE  = "pp000002-0000-0000-0000-000000000002"
PROV_B_MOMO    = "pp000004-0000-0000-0000-000000000004"

ORDERS = [
    # ── ORG_A ────────────────────────────────────────────────────────
    {
        "id": "o0000001-0000-0000-0000-000000000001",
        "reference": "ORD-2024-0001",
        "plan": PLAN_A_DAILY,
        "plan_name": "Basic Daily",
        "user_email": "guest1@example.com",
        "amount": 500,
        "currency": "XAF",
        "status": "completed",
        "payment": {
            "id": "pay-a001",
            "provider": PROV_A_MOMO,
            "provider_name": "MTN MoMo",
            "transaction_id": "TXN-MTN-00001",
            "status": "success",
            "paid_at": "2024-05-01T10:15:00Z",
        },
        "organization": ORG_A,
        "created": "2024-05-01T10:10:00Z",
        "modified": "2024-05-01T10:15:00Z",
    },
    {
        "id": "o0000002-0000-0000-0000-000000000002",
        "reference": "ORD-2024-0002",
        "plan": PLAN_A_WEEKLY,
        "plan_name": "Standard Weekly",
        "user_email": "guest2@example.com",
        "amount": 5000,
        "currency": "XAF",
        "status": "completed",
        "payment": {
            "id": "pay-a002",
            "provider": PROV_A_ORANGE,
            "provider_name": "Orange Money",
            "transaction_id": "TXN-OM-00002",
            "status": "success",
            "paid_at": "2024-05-10T14:30:00Z",
        },
        "organization": ORG_A,
        "created": "2024-05-10T14:25:00Z",
        "modified": "2024-05-10T14:30:00Z",
    },
    {
        "id": "o0000003-0000-0000-0000-000000000003",
        "reference": "ORD-2024-0003",
        "plan": PLAN_A_DAILY,
        "plan_name": "Basic Daily",
        "user_email": "guest3@example.com",
        "amount": 500,
        "currency": "XAF",
        "status": "pending",
        "payment": {
            "id": "pay-a003",
            "provider": PROV_A_MOMO,
            "provider_name": "MTN MoMo",
            "transaction_id": None,
            "status": "pending",
            "paid_at": None,
        },
        "organization": ORG_A,
        "created": "2024-06-01T09:05:00Z",
        "modified": "2024-06-01T09:05:00Z",
    },
    {
        "id": "o0000004-0000-0000-0000-000000000004",
        "reference": "ORD-2024-0004",
        "plan": PLAN_A_PPU,
        "plan_name": "Pay-Per-MB",
        "user_email": "guest4@example.com",
        "amount": 240,
        "currency": "XAF",
        "status": "completed",
        "payment": {
            "id": "pay-a004",
            "provider": PROV_A_MOMO,
            "provider_name": "MTN MoMo",
            "transaction_id": "TXN-MTN-00004",
            "status": "success",
            "paid_at": "2024-06-15T16:00:00Z",
        },
        "organization": ORG_A,
        "created": "2024-06-15T15:55:00Z",
        "modified": "2024-06-15T16:00:00Z",
    },
    {
        "id": "o0000005-0000-0000-0000-000000000005",
        "reference": "ORD-2024-0005",
        "plan": PLAN_A_DAILY,
        "plan_name": "Basic Daily",
        "user_email": "guest5@example.com",
        "amount": 500,
        "currency": "XAF",
        "status": "failed",
        "payment": {
            "id": "pay-a005",
            "provider": PROV_A_ORANGE,
            "provider_name": "Orange Money",
            "transaction_id": "TXN-OM-00005",
            "status": "failed",
            "paid_at": None,
        },
        "organization": ORG_A,
        "created": "2024-06-20T11:00:00Z",
        "modified": "2024-06-20T11:02:00Z",
    },
    # ── ORG_B ────────────────────────────────────────────────────────
    {
        "id": "o0000006-0000-0000-0000-000000000006",
        "reference": "ORD-2024-0006",
        "plan": PLAN_B_DAILY,
        "plan_name": "TW Basic Daily",
        "user_email": "tw-guest1@example.com",
        "amount": 400,
        "currency": "XAF",
        "status": "completed",
        "payment": {
            "id": "pay-b001",
            "provider": PROV_B_MOMO,
            "provider_name": "MTN MoMo",
            "transaction_id": "TXN-MTN-B0001",
            "status": "success",
            "paid_at": "2024-05-05T08:00:00Z",
        },
        "organization": ORG_B,
        "created": "2024-05-05T07:55:00Z",
        "modified": "2024-05-05T08:00:00Z",
    },
    {
        "id": "o0000007-0000-0000-0000-000000000007",
        "reference": "ORD-2024-0007",
        "plan": PLAN_B_PPU,
        "plan_name": "TW Data Bundle",
        "user_email": "tw-guest2@example.com",
        "amount": 180,
        "currency": "XAF",
        "status": "completed",
        "payment": {
            "id": "pay-b002",
            "provider": PROV_B_MOMO,
            "provider_name": "MTN MoMo",
            "transaction_id": "TXN-MTN-B0002",
            "status": "success",
            "paid_at": "2024-06-10T13:20:00Z",
        },
        "organization": ORG_B,
        "created": "2024-06-10T13:15:00Z",
        "modified": "2024-06-10T13:20:00Z",
    },
]

# ── Upsert ord1 bucket ────────────────────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "ord1"]
d["data"].append({
    "uuid": str(uuidmod.uuid4()),
    "id": "ord1",
    "name": "Orders (+ embedded payments)",
    "documentation": (
        "Phase 6 orders. Each order embeds its payment record. "
        "Admin views are read-only; the captive portal will POST here. "
        "5 ORG_A orders (3 completed, 1 pending, 1 failed), 2 ORG_B (both completed)."
    ),
    "value": json.dumps(ORDERS),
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

list_route = {
    "uuid": LIST_UUID,
    "type": "http",
    "documentation": "Orders list — paginated envelope wrapping the ord1 CRUD bucket",
    "method": "get",
    "endpoint": "subscriptions/orders",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'ord1'}},\"count\":{{data 'ord1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="ord1 paginated list",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

crud_route = {
    "uuid": CRUD_UUID,
    "type": "crud",
    "documentation": "Orders CRUD — ord1 bucket (portal will POST; admin reads)",
    "method": "",
    "endpoint": "subscriptions/orders",
    "responses": [crud_resp("ord1")],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# ── Remove old ord1 routes ────────────────────────────────────────────
old_uuids = {
    r["uuid"] for r in d["routes"]
    if r.get("endpoint", "") in ("subscriptions/orders",)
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
d["rootChildren"].insert(opts_rc_idx, {"type": "route", "uuid": CRUD_UUID})
d["rootChildren"].insert(opts_rc_idx, {"type": "route", "uuid": LIST_UUID})

# ── Sanity check ──────────────────────────────────────────────────────
rc_uuids = {e["uuid"] for e in d["rootChildren"] if e.get("type") == "route"}
route_uuids = {r["uuid"] for r in d["routes"]}
assert rc_uuids == route_uuids, f"rootChildren/routes mismatch: {rc_uuids ^ route_uuids}"

json.dump(d, open(PATH, "w"), indent=1)
print(f"OK. ord1 seeded with {len(ORDERS)} orders + list + CRUD routes.")
print(f"rootChildren: {len(d['rootChildren'])} entries, routes: {len(d['routes'])}")
for o in ORDERS:
    org = "A" if o["organization"] == ORG_A else "B"
    print(f"  [{org}] {o['reference']} {o['plan_name']} {o['amount']} {o['currency']} [{o['status']}]")
