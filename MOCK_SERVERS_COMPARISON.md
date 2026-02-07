# OpenWISP Mock Servers - Complete Comparison

You now have **three mock servers** set up for the OpenWISP API. Here's a complete comparison to help you choose the right one.

## 📁 Locations

```
~/
├── openwisp-mock-server/      # WireMock
├── openwisp-prism-server/     # Stoplight Prism  ⭐ RECOMMENDED
└── openwisp-mockserver/       # MockServer
```

## 🏆 Quick Recommendation

**For Development & Testing:** Use **Prism**
- ✅ All 115 endpoints work out-of-the-box
- ✅ Zero configuration needed
- ✅ Perfect OpenAPI compliance

**For Advanced Testing:** Use **MockServer**
- ✅ Request verification
- ✅ Stateful scenarios
- ✅ Web dashboard

**For Custom Scenarios:** Use **WireMock**
- ✅ Manual control over responses
- ✅ Template-based responses
- ✅ Good for specific test cases

---

## Detailed Comparison

### 1. Stoplight Prism ⭐ (BEST FOR OPENAPI)

**Location:** `~/openwisp-prism-server/`

**Port:** 4010

**Status:** ✅ Fully Working - All 115 endpoints mocked automatically

**Start:**
```bash
cd ~/openwisp-prism-server
make start
```

**Test:**
```bash
./test-api.sh
curl -H "Authorization: Bearer test" http://localhost:4010/controller/device/
```

**Pros:**
- ✅ **Native OpenAPI Support** - Reads spec directly
- ✅ **Zero Configuration** - Just start and go
- ✅ **All Endpoints Work** - 115/115 endpoints mocked
- ✅ **Request Validation** - Validates requests against schema
- ✅ **Dynamic Responses** - Generates realistic data
- ✅ **Example-Based** - Uses examples from spec when available
- ✅ **Fast** - Starts in seconds
- ✅ **CORS Enabled** - Works from browsers

**Cons:**
- ❌ No request verification
- ❌ No web dashboard
- ❌ No stateful scenarios
- ❌ Cannot customize individual responses easily

**Best For:**
- Development against the full OpenWISP API
- Quick prototyping
- Frontend development
- Integration testing

**Key Commands:**
```bash
make start       # Start server
make test        # Test endpoints
./test-api.sh    # Run test script
make stop        # Stop server
```

---

### 2. WireMock

**Location:** `~/openwisp-mock-server/`

**Port:** 8080

**Status:** ✅ Working - 3 example endpoints + manual mappings

**Start:**
```bash
cd ~/openwisp-mock-server
make start
```

**Test:**
```bash
make test
curl http://localhost:8080/api/v1/monitoring/dashboard/
```

**Pros:**
- ✅ **Flexible Mappings** - Full control over responses
- ✅ **Template Responses** - Dynamic with Handlebars
- ✅ **Priority System** - Control which mapping matches first
- ✅ **Response Files** - Store large responses in `__files/`
- ✅ **Well Documented** - Mature project with good docs
- ✅ **Popular** - Large community

**Cons:**
- ❌ **No Native OpenAPI** - Requires manual mappings
- ❌ **Time-Consuming Setup** - Must create JSON files per endpoint
- ❌ **Limited Dashboard** - No built-in web UI
- ❌ **Manual Maintenance** - Update mappings when API changes

**Best For:**
- Specific test scenarios
- Custom response logic
- When you need exact control
- Testing edge cases

**Key Commands:**
```bash
make start      # Start server
make test       # Test example endpoints
make restart    # Reload mappings
make stop       # Stop server
```

**Adding Endpoints:**
Create `mappings/your-endpoint.json`:
```json
{
  "request": {
    "method": "GET",
    "urlPath": "/api/v1/your-path"
  },
  "response": {
    "status": 200,
    "jsonBody": {"your": "response"}
  }
}
```

---

### 3. MockServer

**Location:** `~/openwisp-mockserver/`

**Port:** 1080

**Status:** ⚠️  Partial - OpenAPI auto-loading has issues, manual expectations work

**Start:**
```bash
cd ~/openwisp-mockserver
make start
```

**Dashboard:** http://localhost:1080/mockserver/dashboard

**Pros:**
- ✅ **Web Dashboard** - Excellent UI for managing expectations
- ✅ **Request Verification** - See what requests were made
- ✅ **Stateful Mocking** - Different responses based on state
- ✅ **Proxy Mode** - Record real API calls
- ✅ **Rich Matching** - Complex request matching rules
- ✅ **REST API** - Full programmatic control

**Cons:**
- ❌ **OpenAPI Integration Issues** - Doesn't work well with OpenWISP spec
- ❌ **Requires Manual Setup** - Like WireMock, need custom expectations
- ❌ **Complex** - Steeper learning curve
- ❌ **Heavier** - More resource intensive

**Best For:**
- Integration testing
- Request verification
- Complex stateful scenarios
- When you need the dashboard

**Key Commands:**
```bash
make start        # Start server
make dashboard    # Open web UI
make expectations # List active expectations
make verify       # Show request history
make reset        # Clear all expectations
make stop         # Stop server
```

**Adding Endpoints:**
Create `expectations/your-endpoint.json`:
```json
{
  "httpRequest": {
    "method": "GET",
    "path": "/controller/device/"
  },
  "httpResponse": {
    "statusCode": 200,
    "body": {"your": "response"}
  }
}
```

---

## 📊 Feature Matrix

| Feature | Prism | WireMock | MockServer |
|---------|-------|----------|------------|
| **OpenAPI Auto-Mock** | ✅ Perfect | ❌ No | ⚠️ Limited |
| **Setup Time** | 1 min | 10 min | 15 min |
| **Endpoints Mocked** | 115 auto | 3 manual | 0 auto |
| **Configuration** | Zero | Per-endpoint | Per-endpoint |
| **Request Validation** | ✅ Yes | ❌ No | ✅ Yes |
| **Request Verification** | ❌ No | ⚠️ Limited | ✅ Excellent |
| **Web Dashboard** | ❌ No | ❌ No | ✅ Yes |
| **Stateful Mocking** | ❌ No | ⚠️ Limited | ✅ Yes |
| **Dynamic Responses** | ✅ Auto | ✅ Templates | ✅ Templates |
| **Proxy/Recording** | ❌ No | ❌ No | ✅ Yes |
| **CORS Support** | ✅ Yes | ⚠️ Manual | ✅ Yes |
| **Learning Curve** | Easy | Medium | Hard |
| **Best Use Case** | Development | Custom Tests | Verification |

---

## 🎯 Use Case Recommendations

### Scenario 1: Frontend Development
**Use: Prism** ⭐
- Need all API endpoints
- Want realistic responses
- Quick setup

```bash
cd ~/openwisp-prism-server
make start
```

### Scenario 2: Integration Testing
**Use: MockServer** or **Prism**
- MockServer if you need request verification
- Prism if you just need working endpoints

```bash
# MockServer approach
cd ~/openwisp-mockserver
make start
make verify  # Check requests after tests
```

### Scenario 3: Specific Test Scenarios
**Use: WireMock** or **MockServer**
- Need exact control over responses
- Testing error conditions
- Edge cases

```bash
cd ~/openwisp-mock-server
# Edit mappings/ as needed
make restart
```

### Scenario 4: Exploring the API
**Use: Prism** ⭐
- See what endpoints exist
- Test different parameters
- Learn the API structure

```bash
cd ~/openwisp-prism-server
cat ENDPOINTS.txt  # See all 115 endpoints
./test-api.sh /controller/template/
```

---

## 🚀 Quick Start Guide

### Start All Three (for comparison)

```bash
# Terminal 1 - Prism (port 4010)
cd ~/openwisp-prism-server && make start

# Terminal 2 - WireMock (port 8080)
cd ~/openwisp-mock-server && make start

# Terminal 3 - MockServer (port 1080)
cd ~/openwisp-mockserver && make start
```

### Test Each One

```bash
# Prism
curl -H "Authorization: Bearer test" http://localhost:4010/controller/device/ | jq .

# WireMock
curl http://localhost:8080/api/v1/monitoring/dashboard/ | jq .

# MockServer - via dashboard
open http://localhost:1080/mockserver/dashboard
```

---

## 📝 Summary & Recommendation

### For Most Users: **Use Prism** ⭐

Prism is the clear winner for OpenWISP API mocking because:
1. ✅ All 115 endpoints work immediately
2. ✅ Zero configuration required
3. ✅ Perfect OpenAPI compliance
4. ✅ Fast and lightweight

### Advanced Use Cases

- **Need Request Verification?** → Add MockServer
- **Need Custom Responses?** → Add WireMock expectations
- **Complex Testing Scenarios?** → Use MockServer dashboard

### Best Practice

**Primary:** Prism for development
**Secondary:** MockServer for integration tests
**Tertiary:** WireMock for specific edge cases

---

## 🔗 Quick Links

- **Prism Docs:** https://docs.stoplight.io/docs/prism
- **WireMock Docs:** https://wiremock.org/docs/
- **MockServer Docs:** https://www.mock-server.com/

## 📂 All Documentation

Each server has complete documentation:
- `~/openwisp-prism-server/README.md`
- `~/openwisp-mock-server/README.md`
- `~/openwisp-mockserver/README.md`

---

**TL;DR:** Use Prism. It works perfectly with the OpenWISP OpenAPI spec. ⭐
