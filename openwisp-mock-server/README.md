# OpenWISP Mock Server

A WireMock-based mock server for the OpenWISP API. This allows you to develop and test applications against the OpenWISP API without requiring a full OpenWISP deployment.

## Prerequisites

- Docker and Docker Compose installed
- Basic understanding of REST APIs

## Project Structure

```
openwisp-mock-server/
├── docker-compose.yml          # Docker Compose configuration
├── mappings/                   # API endpoint mappings (stubs)
│   ├── example-monitoring-dashboard.json
│   ├── example-devices-list.json
│   └── default-404.json
├── __files/                    # Response body files
│   └── sample-device-response.json
└── schemas/                    # OpenAPI schema definitions
    └── openwisp-api-schema.json
```

## Quick Start

### 1. Start the Mock Server

```bash
cd ~/Desktop/openwisp/openwisp-mock-server
docker compose up -d
```

The mock server will be available at: `http://localhost:8080`

### 2. Test the Mock Server

```bash
# Test monitoring dashboard endpoint
curl http://localhost:8080/api/v1/monitoring/dashboard/

# Test devices endpoint
curl http://localhost:8080/api/v1/controller/device/
```

### 3. View Logs

```bash
docker compose logs -f wiremock
```

### 4. Stop the Mock Server

```bash
docker compose down
```

## How to Add Custom Endpoints

### Method 1: Create Mapping Files

Create a new JSON file in the `mappings/` directory:

**Example: `mappings/my-custom-endpoint.json`**

```json
{
  "request": {
    "method": "GET",
    "urlPathPattern": "/api/v1/my-endpoint/.*"
  },
  "response": {
    "status": 200,
    "headers": {
      "Content-Type": "application/json"
    },
    "jsonBody": {
      "message": "Hello from WireMock!",
      "timestamp": "{{now format='yyyy-MM-dd HH:mm:ss'}}"
    },
    "transformers": ["response-template"]
  }
}
```

The server will automatically reload mappings.

### Method 2: Use Response Files

For larger responses, create a file in `__files/`:

**`__files/large-response.json`:**
```json
{
  "data": "your large response here"
}
```

**Reference it in your mapping:**
```json
{
  "request": {
    "method": "GET",
    "urlPath": "/api/v1/large-data"
  },
  "response": {
    "status": 200,
    "headers": {
      "Content-Type": "application/json"
    },
    "bodyFileName": "large-response.json"
  }
}
```

## WireMock Features Used

### Response Templating

Dynamic responses using Handlebars templates:

```json
{
  "jsonBody": {
    "id": "{{randomValue type='UUID'}}",
    "timestamp": "{{now}}",
    "random_number": "{{randomValue type='NUMERIC' length=5}}"
  },
  "transformers": ["response-template"]
}
```

**Available helpers:**
- `{{now}}` - Current timestamp
- `{{randomValue type='UUID'}}` - Random UUID
- `{{randomValue type='NUMERIC' length=3}}` - Random number
- `{{randomValue type='ALPHANUMERIC' length=10}}` - Random string
- `{{randomValue type='MAC_ADDRESS'}}` - Random MAC address

### Request Matching

Match requests by:

```json
{
  "request": {
    "method": "POST",
    "urlPath": "/api/v1/exact/path",
    "urlPathPattern": "/api/v1/pattern/.*/path",
    "headers": {
      "Content-Type": {
        "equalTo": "application/json"
      }
    },
    "bodyPatterns": [
      {
        "matchesJsonPath": "$.device.name"
      }
    ]
  }
}
```

### Priority

Control which mapping is used first (lower number = higher priority):

```json
{
  "priority": 1,
  "request": {...}
}
```

## Advanced Configuration

### Add More Command-Line Options

Edit `docker-compose.yml`:

```yaml
command:
  - --global-response-templating
  - --verbose
  - --port=8080
  - --max-request-journal=100
```

### Enable HTTPS

Mount SSL certificates and update the command:

```yaml
volumes:
  - ./certs:/home/wiremock/certs
command:
  - --https-port=8443
  - --https-keystore=/home/wiremock/certs/keystore.jks
```

## Using the OpenAPI Schema

The OpenAPI schema is available at `schemas/openwisp-api-schema.json`. Use it to:

1. **Reference for creating mappings** - See all available endpoints
2. **Validate requests/responses** - Ensure compatibility
3. **Generate test data** - Based on schema definitions

To view the schema:
```bash
cat schemas/openwisp-api-schema.json | jq '.paths | keys'
```

## Troubleshooting

### Mappings not loading
- Check JSON syntax: `cat mappings/your-file.json | jq .`
- Check logs: `docker compose logs wiremock`
- Restart: `docker compose restart`

### Port already in use
Change the port in `docker-compose.yml`:
```yaml
ports:
  - "9090:8080"  # Use port 9090 instead
```

### Reset all mocks
```bash
docker compose down -v
docker compose up -d
```

## WireMock Documentation

For more advanced usage, see:
- [WireMock Documentation](https://wiremock.org/docs/)
- [Request Matching](https://wiremock.org/docs/request-matching/)
- [Response Templating](https://wiremock.org/docs/response-templating/)
- [Stubbing](https://wiremock.org/docs/stubbing/)

## Team Collaboration

### Committing to Git

```bash
git init
git add .
git commit -m "Initial WireMock setup for OpenWISP API"
git remote add origin <your-repo-url>
git push -u origin main
```

### Sharing with Team

Team members can clone and run:

```bash
git clone <your-repo-url>
cd openwisp-mock-server
docker compose up -d
```

## License

This mock server setup is for development and testing purposes only.
OpenWISP is licensed under the BSD 3-Clause License.

## Notes

- Mock server is **not** a replacement for integration testing
- Authentication is not enforced by default (add if needed)
- For production-like testing, use the actual OpenWISP instance
