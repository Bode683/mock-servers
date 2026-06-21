#!/usr/bin/env python3
"""Phase 2 (Task 2.1): add the loc1 bucket + CRUD + paginated list route.

OpenWISP controller/location shape. Sites spread across ORG_A / ORG_B.
Idempotent: re-running replaces the loc1 bucket + both routes.

IMPORTANT: Mockoon CLI only activates routes listed in `rootChildren`.
This script manages rootChildren along with routes/data.
"""
import json, shutil, uuid as uuidmod

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"

SITES = [
    {
        "id": "s0000001-0000-0000-0000-000000000001",
        "name": "Acme HQ",
        "slug": "acme-hq",
        "address": "1 Business Park, Douala",
        "location_type": "outdoor",
        "is_mobile": False,
        "geometry": None,
        "organization": ORG_A,
        "created": "2024-03-01T08:00:00Z",
        "modified": "2024-03-01T08:00:00Z",
    },
    {
        "id": "s0000002-0000-0000-0000-000000000002",
        "name": "Acme Branch East",
        "slug": "acme-branch-east",
        "address": "5 Eastern Ave, Yaoundé",
        "location_type": "indoor",
        "is_mobile": False,
        "geometry": None,
        "organization": ORG_A,
        "created": "2024-04-10T09:00:00Z",
        "modified": "2024-04-10T09:00:00Z",
    },
    {
        "id": "s0000003-0000-0000-0000-000000000003",
        "name": "Acme Mobile Unit",
        "slug": "acme-mobile-unit",
        "address": "",
        "location_type": "outdoor",
        "is_mobile": True,
        "geometry": None,
        "organization": ORG_A,
        "created": "2024-05-20T11:00:00Z",
        "modified": "2024-05-20T11:00:00Z",
    },
    {
        "id": "s0000004-0000-0000-0000-000000000004",
        "name": "TechWave Campus",
        "slug": "techwave-campus",
        "address": "12 Innovation Blvd, Lagos",
        "location_type": "indoor",
        "is_mobile": False,
        "geometry": None,
        "organization": ORG_B,
        "created": "2024-02-14T07:30:00Z",
        "modified": "2024-02-14T07:30:00Z",
    },
    {
        "id": "s0000005-0000-0000-0000-000000000005",
        "name": "TechWave Satellite",
        "slug": "techwave-satellite",
        "address": "99 Link Road, Abuja",
        "location_type": "outdoor",
        "is_mobile": False,
        "geometry": None,
        "organization": ORG_B,
        "created": "2024-06-01T08:00:00Z",
        "modified": "2024-06-01T08:00:00Z",
    },
]

# ── Upsert loc1 bucket ────────────────────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "loc1"]
d["data"].append({
    "uuid": str(uuidmod.uuid4()),
    "id": "loc1",
    "name": "Sites (controller/location)",
    "documentation": (
        "Phase 2 sites. Matches OpenWISP controller/location shape. "
        "`organization` field enables tenant scoping. 3 ORG_A, 2 ORG_B."
    ),
    "value": json.dumps(SITES),
})

# ── Helper: build a standard route response ───────────────────────────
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
    "documentation": "Sites list — paginated envelope wrapping the loc1 CRUD bucket",
    "method": "get",
    "endpoint": "controller/location",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'loc1'}},\"count\":{{data 'loc1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="loc1 paginated list",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

crud_route = {
    "uuid": CRUD_UUID,
    "type": "crud",
    "documentation": "Sites CRUD — loc1 bucket (POST/PATCH/DELETE/GET-by-id)",
    "method": "",
    "endpoint": "controller/location",
    "responses": [crud_resp("loc1")],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# ── Remove old loc1 routes from routes[] and rootChildren ─────────────
old_uuids = {
    r["uuid"] for r in d["routes"]
    if "location" in r.get("endpoint", "")
}
d["routes"] = [r for r in d["routes"] if r["uuid"] not in old_uuids]
d["rootChildren"] = [
    e for e in d.get("rootChildren", [])
    if e.get("type") != "route" or e.get("uuid") not in old_uuids
]

# ── Insert routes: list GET first (handles bare /location), CRUD second ──
# Find insertion point: just before the options/* catch-all.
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
print(f"OK. loc1 seeded with {len(SITES)} sites + GET list + CRUD routes.")
print(f"rootChildren: {len(d['rootChildren'])} entries, routes: {len(d['routes'])}")
for s in SITES:
    org = "A" if s["organization"] == ORG_A else "B"
    mobile = ", mobile" if s["is_mobile"] else ""
    print(f"  [{org}] {s['name']} ({s['location_type']}{mobile})")
