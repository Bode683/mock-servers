# OpenWISP MockServer

A MockServer instance configured to mock the OpenWISP API based on the OpenAPI specification.

## Why MockServer?

- ✅ **OpenAPI Integration** - Automatically creates mocks from OpenAPI specs
- ✅ **Advanced Matching** - Powerful request matching and verification
- ✅ **Recording & Proxying** - Can record real API calls
- ✅ **Verification** - Verify which requests were received
- ✅ **Dynamic Responses** - Template-based response generation
- ✅ **UI Dashboard** - Built-in web UI for managing expectations
- ✅ **Stateful Mocking** - Support for stateful scenarios

## Prerequisites

- Docker and Docker Compose installed

## Quick Start

### 1. Start MockServer

```bash
docker compose up -d
```

The mock server will be available at: `http://localhost:1080`

Dashboard UI: `http://localhost:1080/mockserver/dashboard`

### 2. Test the Mock Server

```bash
# List devices
curl http://localhost:1080/controller/device/

# Get templates
curl http://localhost:1080/controller/template/

# Any endpoint from the OpenAPI spec
curl http://localhost:1080/monitoring/device/
```

### 3. View Dashboard

Open in browser: `http://localhost:1080/mockserver/dashboard`

The dashboard allows you to:
- View active expectations
- See request logs
- Add/modify expectations
- Verify requests

### 4. Stop MockServer

```bash
docker compose down
```

## Features

### Automatic OpenAPI Mocking

MockServer automatically loads the OpenWISP OpenAPI spec and creates expectations for all endpoints. No manual configuration needed!

### Web Dashboard

Access the dashboard at: `http://localhost:1080/mockserver/dashboard`

Features:
- 📊 View all active expectations
- 🔍 Search and filter requests
- ✏️ Edit expectations in real-time
- 📈 Request analytics
- 🧪 Test expectations

### Request Verification

You can verify that specific requests were made:

```bash
# Via REST API
curl -X PUT http://localhost:1080/mockserver/verify \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/controller/device/"
  }'
```

### Clear Expectations

Reset all expectations:

```bash
curl -X PUT http://localhost:1080/mockserver/reset
```

### View Active Expectations

```bash
curl -X PUT http://localhost:1080/mockserver/retrieve?type=active_expectations
```

### View Request Log

```bash
curl -X PUT http://localhost:1080/mockserver/retrieve?type=requests
```

## Configuration

### MockServer Properties

Edit `config/mockserver.properties` to customize:

```properties
# Enable CORS
mockserver.enableCORSForAllResponses=true

# Log level
mockserver.logLevel=INFO

# Pretty print JSON
mockserver.prettyPrintJSON=true
```

### OpenAPI Initialization

Edit `config/initializerJson.json` to change which operations are mocked:

```json
{
  "openAPIDefinition": {
    "specUrlOrPayload": "/config/openwisp-api-schema.json",
    "operationsAndResponses": {
      ".*": ".*"
    }
  }
}
```

**Match specific operations:**
```json
{
  "openAPIDefinition": {
    "specUrlOrPayload": "/config/openwisp-api-schema.json",
    "operationsAndResponses": {
      "/controller/.*": "200",
      "/monitoring/.*": "200|201"
    }
  }
}
```

### Change Port

Edit `docker-compose.yml`:

```yaml
ports:
  - "8080:1080"  # Use port 8080 instead
```

## Advanced Usage

### Add Custom Expectations

Create a new expectation file in `expectations/`:

**expectations/custom-device.json:**
```json
{
  "httpRequest": {
    "method": "GET",
    "path": "/controller/device/.*"
  },
  "httpResponse": {
    "statusCode": 200,
    "headers": {
      "Content-Type": ["application/json"]
    },
    "body": {
      "id": "custom-device-123",
      "name": "Custom Device",
      "status": "online"
    }
  }
}
```

Then restart MockServer to load it.

### Response Templates

Use templates for dynamic responses:

```json
{
  "httpRequest": {
    "path": "/controller/device/.*"
  },
  "httpResponse": {
    "body": {
      "id": "'${json-unit.any-string}'",
      "timestamp": "'${now}'",
      "path": "'$!request.path'"
    }
  }
}
```

### Proxy Mode

MockServer can proxy requests to a real server and record them:

```bash
# Add to docker-compose.yml environment:
MOCKSERVER_PROXY_REMOTE_HOST: api.openwisp.com
MOCKSERVER_PROXY_REMOTE_PORT: 443
```

### Stateful Responses

Return different responses based on call count:

```json
[
  {
    "httpRequest": {
      "path": "/controller/device/"
    },
    "httpResponse": {
      "body": {"message": "First call"}
    },
    "times": {
      "remainingTimes": 1
    }
  },
  {
    "httpRequest": {
      "path": "/controller/device/"
    },
    "httpResponse": {
      "body": {"message": "Subsequent calls"}
    }
  }
]
```

## API Endpoints

MockServer provides a REST API for management:

| Endpoint | Purpose |
|----------|---------|
| `PUT /mockserver/expectation` | Create expectation |
| `PUT /mockserver/clear` | Clear expectations |
| `PUT /mockserver/reset` | Reset server |
| `PUT /mockserver/retrieve?type=active_expectations` | List expectations |
| `PUT /mockserver/retrieve?type=requests` | List requests |
| `PUT /mockserver/verify` | Verify requests |

## Comparison: MockServer vs Prism vs WireMock

| Feature | MockServer | Prism | WireMock |
|---------|------------|-------|----------|
| OpenAPI Support | ✅ Yes | ✅ Native | ❌ No |
| Web Dashboard | ✅ Yes | ❌ No | ⚠️ Limited |
| Request Verification | ✅ Yes | ❌ No | ✅ Yes |
| Stateful Mocking | ✅ Yes | ❌ No | ✅ Yes |
| Response Templates | ✅ Advanced | ⚠️ Basic | ✅ Yes |
| Proxy & Recording | ✅ Yes | ❌ No | ✅ Yes |
| Setup Complexity | Medium | Easy | Medium |
| Best For | Testing & Verification | Quick Mocking | Java Integration |

## Troubleshooting

### Port already in use
Change port in `docker-compose.yml`:
```yaml
ports:
  - "9090:1080"
```

### Expectations not loading
Check logs:
```bash
docker compose logs mockserver
```

### Can't access dashboard
Make sure you're using the correct URL:
```
http://localhost:1080/mockserver/dashboard
```

### Reset everything
```bash
docker compose down -v
docker compose up -d
```

## Environment Variables

Available environment variables:

```yaml
environment:
  # Log level
  MOCKSERVER_LOG_LEVEL: INFO

  # Server port
  MOCKSERVER_SERVER_PORT: 1080

  # Enable CORS
  MOCKSERVER_ENABLE_CORS_FOR_ALL_RESPONSES: true

  # Pretty print JSON
  MOCKSERVER_PRETTY_PRINT_JSON_IN_LOG: true

  # Watch config file
  MOCKSERVER_WATCH_INITIALIZATION_JSON: true
```

## Sharing with Team

### Initial Setup
```bash
cd ~/Desktop/openwisp/openwisp-mockserver
git init
git add .
git commit -m "Add OpenWISP MockServer setup"
git remote add origin <your-repo-url>
git push -u origin main
```

### Team Member Setup
```bash
git clone <your-repo-url>
cd openwisp-mockserver
docker compose up -d
```

Open dashboard: `http://localhost:1080/mockserver/dashboard`

## Documentation

- [MockServer Documentation](https://www.mock-server.com/)
- [OpenAPI Integration](https://www.mock-server.com/mock_server/creating_expectations_openapi.html)
- [Request Matching](https://www.mock-server.com/mock_server/creating_expectations.html)
- [Verification](https://www.mock-server.com/mock_server/verification.html)

## License

This mock server setup is for development and testing purposes only.
OpenWISP is licensed under the BSD 3-Clause License.
