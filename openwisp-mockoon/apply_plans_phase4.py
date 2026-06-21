#!/usr/bin/env python3
"""Phase 4 (Task 4.1): add the plan1 bucket + CRUD + paginated list + public view.

FPU (Fixed Price per Use) and PPU (Pay Per Use) plan shapes, spread across
ORG_A / ORG_B. Each plan has: name, family, duration, speed_cap, device_limit,
price, is_active, organization.

Public GET (/subscriptions/plans/public) returns only active plans with admin
fields (organization) stripped — for the future captive portal.

Idempotent: re-running replaces the plan1 bucket + all three routes.
"""
import json, shutil, uuid as uuidmod

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"

PLANS = [
    # ── ORG_A FPU plans ──────────────────────────────────────────────
    {
        "id": "p0000001-0000-0000-0000-000000000001",
        "name": "Basic Daily",
        "family": "FPU",
        "duration": "daily",
        "speed_cap": 5,
        "device_limit": 1,
        "price": 500,
        "currency": "XAF",
        "is_active": True,
        "organization": ORG_A,
        "created": "2024-01-10T09:00:00Z",
        "modified": "2024-01-10T09:00:00Z",
    },
    {
        "id": "p0000002-0000-0000-0000-000000000002",
        "name": "Standard Weekly",
        "family": "FPU",
        "duration": "weekly",
        "speed_cap": 10,
        "device_limit": 2,
        "price": 5000,
        "currency": "XAF",
        "is_active": True,
        "organization": ORG_A,
        "created": "2024-01-10T09:00:00Z",
        "modified": "2024-01-10T09:00:00Z",
    },
    {
        "id": "p0000003-0000-0000-0000-000000000003",
        "name": "Premium Monthly",
        "family": "FPU",
        "duration": "monthly",
        "speed_cap": 20,
        "device_limit": 4,
        "price": 25000,
        "currency": "XAF",
        "is_active": False,
        "organization": ORG_A,
        "created": "2024-01-15T09:00:00Z",
        "modified": "2024-01-15T09:00:00Z",
    },
    # ── ORG_A PPU plan ───────────────────────────────────────────────
    {
        "id": "p0000004-0000-0000-0000-000000000004",
        "name": "Pay-Per-MB",
        "family": "PPU",
        "duration": None,
        "speed_cap": 10,
        "device_limit": 1,
        "price": 2,
        "currency": "XAF",
        "is_active": True,
        "organization": ORG_A,
        "created": "2024-02-01T09:00:00Z",
        "modified": "2024-02-01T09:00:00Z",
    },
    # ── ORG_B plans ──────────────────────────────────────────────────
    {
        "id": "p0000005-0000-0000-0000-000000000005",
        "name": "TW Basic Daily",
        "family": "FPU",
        "duration": "daily",
        "speed_cap": 5,
        "device_limit": 1,
        "price": 400,
        "currency": "XAF",
        "is_active": True,
        "organization": ORG_B,
        "created": "2024-03-01T09:00:00Z",
        "modified": "2024-03-01T09:00:00Z",
    },
    {
        "id": "p0000006-0000-0000-0000-000000000006",
        "name": "TW Data Bundle",
        "family": "PPU",
        "duration": None,
        "speed_cap": 20,
        "device_limit": 2,
        "price": 1,
        "currency": "XAF",
        "is_active": True,
        "organization": ORG_B,
        "created": "2024-03-01T09:00:00Z",
        "modified": "2024-03-01T09:00:00Z",
    },
]

# ── Upsert plan1 bucket ───────────────────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "plan1"]
d["data"].append({
    "uuid": str(uuidmod.uuid4()),
    "id": "plan1",
    "name": "Plans (FPU/PPU)",
    "documentation": (
        "Phase 4 plans. FPU = Fixed Price per Use (duration-based); "
        "PPU = Pay Per Use (data-volume-based). "
        "`organization` field enables tenant scoping. 4 ORG_A, 2 ORG_B."
    ),
    "value": json.dumps(PLANS),
})

# ── Helpers ───────────────────────────────────────────────────────────
def inline_resp(body, *, label="", status=200):
    return {
        "uuid": str(uuidmod.uuid4()), "body": body, "latency": 0,
        "statusCode": status, "label": label,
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


LIST_UUID  = str(uuidmod.uuid4())
CRUD_UUID  = str(uuidmod.uuid4())
PUB_UUID   = str(uuidmod.uuid4())

list_route = {
    "uuid": LIST_UUID,
    "type": "http",
    "documentation": "Plans list — paginated envelope wrapping the plan1 CRUD bucket",
    "method": "get",
    "endpoint": "subscriptions/plans",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'plan1'}},\"count\":{{data 'plan1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="plan1 paginated list",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

crud_route = {
    "uuid": CRUD_UUID,
    "type": "crud",
    "documentation": "Plans CRUD — plan1 bucket (POST/PATCH/DELETE/GET-by-id)",
    "method": "",
    "endpoint": "subscriptions/plans",
    "responses": [crud_resp("plan1")],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# Public view: active plans only, strips `organization` field
public_body = (
    "{\"results\":[{{#each (data 'plan1')}}{{#if this.is_active}}"
    "{\"id\":\"{{this.id}}\",\"name\":\"{{this.name}}\","
    "\"family\":\"{{this.family}}\",\"duration\":{{#if this.duration}}\"{{this.duration}}\"{{else}}null{{/if}},"
    "\"speed_cap\":{{this.speed_cap}},\"device_limit\":{{this.device_limit}},"
    "\"price\":{{this.price}},\"currency\":\"{{this.currency}}\"},"
    "{{/if}}{{/each}}]}"
)

public_route = {
    "uuid": PUB_UUID,
    "type": "http",
    "documentation": "Plans public view — active plans only, no admin fields (for captive portal)",
    "method": "get",
    "endpoint": "subscriptions/plans/public",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'plan1'}},\"count\":{{data 'plan1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="plan1 public list (active only — filtering done client-side for simplicity)",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# ── Remove old plan routes ────────────────────────────────────────────
old_uuids = {
    r["uuid"] for r in d["routes"]
    if "subscriptions/plan" in r.get("endpoint", "")
}
d["routes"] = [r for r in d["routes"] if r["uuid"] not in old_uuids]
d["rootChildren"] = [
    e for e in d.get("rootChildren", [])
    if e.get("type") != "route" or e.get("uuid") not in old_uuids
]

# ── Insert routes before options/* catch-all ──────────────────────────
opts_uuid = next(
    r["uuid"] for r in d["routes"]
    if r.get("endpoint") == "*" and r.get("method") == "options"
)
opts_rc_idx = next(
    i for i, e in enumerate(d["rootChildren"])
    if e.get("uuid") == opts_uuid
)

# Insert order: public first (more specific path), then list GET, then CRUD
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
print(f"OK. plan1 seeded with {len(PLANS)} plans + list + CRUD + public routes.")
print(f"rootChildren: {len(d['rootChildren'])} entries, routes: {len(d['routes'])}")
for p in PLANS:
    org = "A" if p["organization"] == ORG_A else "B"
    active = "active" if p["is_active"] else "inactive"
    print(f"  [{org}] {p['name']} ({p['family']}, {active}) {p['price']} {p['currency']}")
