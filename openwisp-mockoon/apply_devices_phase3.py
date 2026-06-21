#!/usr/bin/env python3
"""Phase 3 (Task 3.1): add the dev1 bucket + CRUD + paginated list route.

OpenWISP controller/device shape. Devices spread across ORG_A / ORG_B,
linked to existing sites. Each device has a status (pending | managed).
Idempotent: re-running replaces the dev1 bucket + both routes.

IMPORTANT: Mockoon CLI only activates routes listed in `rootChildren`.
This script manages rootChildren along with routes/data.
"""
import json, shutil, uuid as uuidmod

PATH = "openwisp-mock.json"
shutil.copy(PATH, PATH + ".bak")
d = json.load(open(PATH))

ORG_A = "3fa85f64-5717-4562-b3fc-2c963f66afa6"
ORG_B = "7c9e6679-7425-40de-944b-e07fc1f90ae7"

# Site IDs from Phase 2 (loc1)
SITE_A1 = "s0000001-0000-0000-0000-000000000001"  # Acme HQ
SITE_A2 = "s0000002-0000-0000-0000-000000000002"  # Acme Branch East
SITE_B1 = "s0000004-0000-0000-0000-000000000004"  # TechWave Campus

DEVICES = [
    {
        "id": "d0000001-0000-0000-0000-000000000001",
        "name": "AP-HQ-01",
        "mac_address": "AA:BB:CC:11:00:01",
        "model": "Ubiquiti UAP-AC-Pro",
        "os": "OpenWRT 23.05",
        "status": "managed",
        "organization": ORG_A,
        "location": SITE_A1,
        "created": "2024-03-10T09:00:00Z",
        "modified": "2024-03-10T09:00:00Z",
    },
    {
        "id": "d0000002-0000-0000-0000-000000000002",
        "name": "AP-HQ-02",
        "mac_address": "AA:BB:CC:11:00:02",
        "model": "TP-Link EAP620",
        "os": "OpenWRT 23.05",
        "status": "pending",
        "organization": ORG_A,
        "location": SITE_A1,
        "created": "2024-04-01T10:00:00Z",
        "modified": "2024-04-01T10:00:00Z",
    },
    {
        "id": "d0000003-0000-0000-0000-000000000003",
        "name": "AP-BRANCH-01",
        "mac_address": "AA:BB:CC:22:00:01",
        "model": "MikroTik hAP ac3",
        "os": "OpenWRT 22.03",
        "status": "managed",
        "organization": ORG_A,
        "location": SITE_A2,
        "created": "2024-04-15T11:00:00Z",
        "modified": "2024-04-15T11:00:00Z",
    },
    {
        "id": "d0000004-0000-0000-0000-000000000004",
        "name": "AP-BRANCH-02",
        "mac_address": "AA:BB:CC:22:00:02",
        "model": "GL.iNet GL-MT3000",
        "os": "OpenWRT 23.05",
        "status": "pending",
        "organization": ORG_A,
        "location": SITE_A2,
        "created": "2024-05-20T08:30:00Z",
        "modified": "2024-05-20T08:30:00Z",
    },
    {
        "id": "d0000005-0000-0000-0000-000000000005",
        "name": "AP-TW-01",
        "mac_address": "BB:CC:DD:33:00:01",
        "model": "Ubiquiti UAP-AC-Lite",
        "os": "OpenWRT 23.05",
        "status": "managed",
        "organization": ORG_B,
        "location": SITE_B1,
        "created": "2024-02-20T07:00:00Z",
        "modified": "2024-02-20T07:00:00Z",
    },
    {
        "id": "d0000006-0000-0000-0000-000000000006",
        "name": "AP-TW-02",
        "mac_address": "BB:CC:DD:33:00:02",
        "model": "TP-Link EAP225",
        "os": "OpenWRT 22.03",
        "status": "pending",
        "organization": ORG_B,
        "location": SITE_B1,
        "created": "2024-06-05T12:00:00Z",
        "modified": "2024-06-05T12:00:00Z",
    },
]

# ── Upsert dev1 bucket ────────────────────────────────────────────────
d["data"] = [b for b in d["data"] if b.get("id") != "dev1"]
d["data"].append({
    "uuid": str(uuidmod.uuid4()),
    "id": "dev1",
    "name": "Devices (controller/device)",
    "documentation": (
        "Phase 3 devices. Matches OpenWISP controller/device shape. "
        "`organization` field enables tenant scoping. "
        "4 ORG_A devices (2 managed, 2 pending), 2 ORG_B (1 managed, 1 pending)."
    ),
    "value": json.dumps(DEVICES),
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
    "documentation": "Devices list — paginated envelope wrapping the dev1 CRUD bucket",
    "method": "get",
    "endpoint": "controller/device",
    "responses": [
        inline_resp(
            "{\"results\":{{data 'dev1'}},\"count\":{{data 'dev1' 'length'}},"
            "\"next\":null,\"previous\":null}",
            label="dev1 paginated list",
        ),
    ],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

crud_route = {
    "uuid": CRUD_UUID,
    "type": "crud",
    "documentation": "Devices CRUD — dev1 bucket (POST/PATCH/DELETE/GET-by-id)",
    "method": "",
    "endpoint": "controller/device",
    "responses": [crud_resp("dev1")],
    "responseMode": None, "streamingMode": None, "streamingInterval": 0,
}

# ── Remove old dev1 routes from routes[] and rootChildren ─────────────
old_uuids = {
    r["uuid"] for r in d["routes"]
    if "controller/device" in r.get("endpoint", "")
}
d["routes"] = [r for r in d["routes"] if r["uuid"] not in old_uuids]
d["rootChildren"] = [
    e for e in d.get("rootChildren", [])
    if e.get("type") != "route" or e.get("uuid") not in old_uuids
]

# ── Insert routes: list GET first (handles bare /device), CRUD second ──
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
print(f"OK. dev1 seeded with {len(DEVICES)} devices + GET list + CRUD routes.")
print(f"rootChildren: {len(d['rootChildren'])} entries, routes: {len(d['routes'])}")
for dv in DEVICES:
    org = "A" if dv["organization"] == ORG_A else "B"
    print(f"  [{org}] {dv['name']} ({dv['model']}) status={dv['status']}")
