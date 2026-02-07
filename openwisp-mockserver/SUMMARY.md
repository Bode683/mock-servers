# OpenWISP MockServer - Setup Summary

## ✅ What's Working

- **MockServer Running:** Container is up on port 1080
- **Dashboard Available:** http://localhost:1080/mockserver/dashboard
- **OpenAPI Spec Converted:** Swagger 2.0 → OpenAPI 3.0 (492KB)
- **Management API:** Full REST API for managing expectations

## ⚠️ Current Limitations

MockServer's automatic OpenAPI integration has limitations:
- OpenAPI spec loading creates expectations but they don't match incoming requests properly
- The `operationId`-based matching doesn't work as expected with the OpenWISP spec
- 224 expectations were created but none are triggered by actual HTTP requests

## 🎯 Recommended Approach

**Use MockServer for its strengths:**
1. **Custom Expectations** - Manually define specific endpoints you need
2. **Request Verification** - Track which requests your app makes
3. **Stateful Mocking** - Complex scenarios with state
4. **Proxy Mode** - Record real API calls

**For automatic OpenAPI mocking, use:**
- ✅ **Prism** (already set up at `~/openwisp-prism-server`)
  - Works perfectly with OpenAPI specs
  - All 115 endpoints automatically mocked
  - Zero configuration needed

## 📁 Project Structure

```
openwisp-mockserver/
├── docker-compose.yml              # Docker configuration
├── config/
│   ├── openwisp-api-schema.json   # Original Swagger 2.0 spec
│   ├── openwisp-api-schema-v3.json # Converted OpenAPI 3.0 spec (492KB)
│   └── mockserver.properties       # MockServer settings
├── expectations/                   # Custom expectations go here
├── load-openapi.sh                # Script to load OpenAPI spec
├── Makefile                       # Quick commands
├── README.md                      # Full documentation
├── QUICK_START.md                 # Quick reference
└── .gitignore
```

## 🚀 Quick Commands

```bash
make start      # Start MockServer
make dashboard  # Open web UI
make test       # Test (currently returns 404s)
make reset      # Clear all expectations
make stop       # Stop server
```

## 💡 How to Use MockServer Effectively

### 1. Create Custom Expectations

Create files in `expectations/` directory:

**expectations/device-list.json:**
```json
{
  "httpRequest": {
    "method": "GET",
    "path": "/controller/device/"
  },
  "httpResponse": {
    "statusCode": 200,
    "headers": {
      "Content-Type": ["application/json"]
    },
    "body": {
      "count": 2,
      "next": null,
      "previous": null,
      "results": [
        {
          "id": "device-123",
          "name": "Test Device",
          "mac_address": "00:11:22:33:44:55"
        }
      ]
    }
  }
}
```

Then restart: `make restart`

### 2. Use Dashboard

Open: http://localhost:1080/mockserver/dashboard

- Add expectations visually
- See request logs in real-time
- Test endpoints interactively

### 3. Verify Requests

Check what requests were made:
```bash
make verify
```

### 4. Dynamic Responses

Use templates:
```json
{
  "httpResponse": {
    "body": {
      "id": "${json-unit.any-string}",
      "timestamp": "${now}",
      "path": "$!request.path"
    }
  }
}
```

## 📊 Comparison: MockServer vs Prism

| Feature | MockServer | Prism |
|---------|------------|-------|
| **OpenAPI Auto-Mock** | ❌ Limited | ✅ Perfect |
| **Custom Expectations** | ✅ Excellent | ❌ No |
| **Request Verification** | ✅ Yes | ❌ No |
| **Web Dashboard** | ✅ Yes | ❌ No |
| **Stateful Scenarios** | ✅ Yes | ❌ No |
| **Proxy & Recording** | ✅ Yes | ❌ No |
| **Setup for OpenAPI** | ⚠️ Manual | ✅ Automatic |

**Recommendation:**
- **Use Prism** for development with full OpenAPI coverage
- **Use MockServer** for testing, verification, and complex scenarios

## 📝 Next Steps

### Option 1: Use Prism Instead
The Prism server is already set up and working perfectly:
```bash
cd ~/openwisp-prism-server
make start
make test
```

All 115 OpenWISP endpoints work automatically!

### Option 2: Add Custom Expectations to MockServer
1. Create expectation files in `expectations/`
2. Run `make restart`
3. Use the dashboard to test

### Option 3: Use Both
- **Prism** for general API mocking
- **MockServer** for specific test scenarios needing verification

## 🔗 Resources

- [MockServer Documentation](https://www.mock-server.com/)
- [Creating Expectations](https://www.mock-server.com/mock_server/creating_expectations.html)
- [Request Matching](https://www.mock-server.com/mock_server/getting_started.html#request_matchers)
- [Verification](https://www.mock-server.com/mock_server/verification.html)

## 📌 Key Endpoints

- **Server:** http://localhost:1080
- **Dashboard:** http://localhost:1080/mockserver/dashboard
- **Reset:** `curl -X PUT http://localhost:1080/mockserver/reset`
- **Expectations:** `curl -X PUT http://localhost:1080/mockserver/retrieve?type=active_expectations`

## ✨ Summary

MockServer is powerful for **testing and verification**, but its automatic OpenAPI integration doesn't work well with the OpenWISP spec. For automatic API mocking from the OpenAPI spec, **Prism is the better choice** (already working in `openwisp-prism-server/`).

Use MockServer when you need:
- Custom, hand-crafted expectations
- Request verification in tests
- Stateful mocking scenarios
- Proxy/recording capabilities
