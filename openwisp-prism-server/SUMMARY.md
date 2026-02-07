# OpenWISP Prism Mock Server - Summary

## ✅ Setup Complete!

Your Prism mock server is up and running with **115 OpenWISP API endpoints** automatically mocked!

## 🚀 Server Info

- **Status:** Running ✅
- **URL:** http://localhost:4010
- **Endpoints:** 115 (all from OpenAPI spec)
- **Authentication:** Bearer token (any value works for mocking)

## 📁 Project Structure

```
openwisp-prism-server/
├── docker-compose.yml          # Docker configuration
├── openwisp-api-schema.json   # OpenAPI specification (185KB)
├── Makefile                    # Quick commands
├── test-api.sh                 # Helper script for testing
├── ENDPOINTS.txt               # Complete list of 115 endpoints
├── README.md                   # Full documentation
├── QUICK_START.md              # Quick reference
└── .gitignore                  # Git ignore rules
```

## 🎯 Quick Commands

```bash
# Start server
make start

# Test endpoints
make test
./test-api.sh                    # Test common endpoints
./test-api.sh /controller/device/  # Test specific endpoint

# View all endpoints
cat ENDPOINTS.txt
make endpoints

# View logs
make logs

# Stop server
make stop
```

## 📡 Example API Calls

All requests require Bearer authentication header:

```bash
# Devices
curl -H "Authorization: Bearer test-token" \
  http://localhost:4010/controller/device/

# Templates
curl -H "Authorization: Bearer test-token" \
  http://localhost:4010/controller/template/

# Monitoring
curl -H "Authorization: Bearer test-token" \
  http://localhost:4010/monitoring/device/

# Network Topology
curl -H "Authorization: Bearer test-token" \
  http://localhost:4010/network-topology/topology/

# RADIUS
curl -H "Authorization: Bearer test-token" \
  http://localhost:4010/radius/organization/
```

## 📚 Available API Categories

- **Controller** (40+ endpoints)
  - Devices, Templates, Credentials
  - CAs, Certificates
  - Groups, Locations, VPNs

- **Monitoring** (8 endpoints)
  - Dashboard, Devices
  - WiFi Sessions, GeoJSON

- **Network Topology** (8 endpoints)
  - Topology, Links, Nodes

- **RADIUS** (15 endpoints)
  - Organizations, Accounts
  - NAS, Sessions, Batches

- **Firmware Upgrader** (10+ endpoints)
  - Builds, Categories, Images

- **IPAM** (10+ endpoints)
  - Subnets, IP Addresses

- **Notifications** (20+ endpoints)
  - User notifications, Settings

## 🔑 Key Features

✅ **Zero Configuration** - No manual setup needed
✅ **Auto-Generated Responses** - Based on OpenAPI schema
✅ **Request Validation** - Invalid requests return proper errors
✅ **Dynamic Data** - New random data on each request
✅ **All 115 Endpoints** - Every OpenAPI path is mocked

## 🆚 Prism vs WireMock Comparison

| Feature | Prism | WireMock |
|---------|-------|----------|
| Setup Time | 5 minutes | 30+ minutes |
| Endpoints Mocked | 115 (auto) | 3 (manual) |
| Configuration | Zero | Per-endpoint |
| OpenAPI Native | ✅ Yes | ❌ No |
| Maintenance | None | High |

## 📝 Important Notes

### API Path Format
- ❌ **Not:** `/api/v1/controller/device/`
- ✅ **Correct:** `/controller/device/`

The OpenAPI spec uses paths without the `/api/v1/` prefix.

### Authentication
All endpoints require Bearer token authentication:
```bash
-H "Authorization: Bearer test-token"
```

Any token value works for the mock server.

### Response Data
- Responses are generated from OpenAPI schema
- Data includes realistic types and formats
- UUIDs, dates, and enums use example values
- Each request may return different random data

## 🤝 Sharing with Team

```bash
# Initialize Git repository
cd ~/openwisp-prism-server
git init
git add .
git commit -m "Add OpenWISP Prism mock server"

# Push to remote
git remote add origin <your-repo-url>
git push -u origin main
```

Team members setup:
```bash
git clone <your-repo-url>
cd openwisp-prism-server
make start
./test-api.sh
```

## 📖 Documentation

- `README.md` - Complete documentation and configuration
- `QUICK_START.md` - Quick reference for common tasks
- `ENDPOINTS.txt` - All 115 available endpoints
- `test-api.sh --help` - Test script usage

## 🐛 Troubleshooting

**401 Unauthorized?**
```bash
# Add auth header
curl -H "Authorization: Bearer test-token" http://localhost:4010/controller/device/
```

**404 Not Found?**
```bash
# Check correct path (no /api/v1/ prefix)
cat ENDPOINTS.txt | grep device
```

**Port in use?**
```bash
# Edit docker-compose.yml and change 4010 to another port
```

## ✨ Next Steps

1. ✅ Test more endpoints with `./test-api.sh`
2. ✅ View all available endpoints in `ENDPOINTS.txt`
3. ✅ Share with your team via Git
4. ✅ Integrate with your development environment

Your mock server is production-ready! 🎉
