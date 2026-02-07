# Quick Start Guide

## TL;DR - Get Started in 30 Seconds

```bash
# 1. Start the server
make start

# 2. Test it
make test

# 3. Open dashboard
make dashboard
# Or visit: http://localhost:1080/mockserver/dashboard

# 4. Stop when done
make stop
```

## What You Get

✨ **Full-Featured Mock Server** with:
- 🎯 All 115 OpenWISP API endpoints mocked
- 📊 Web dashboard for managing expectations
- 🔍 Request verification and logging
- 🎭 Stateful mocking support
- 🔄 Proxy and recording capabilities

## Basic Commands

```bash
make start         # Start MockServer
make test          # Test endpoints
make dashboard     # Open web UI
make expectations  # List active mocks
make verify        # View request history
make reset         # Clear all expectations
make logs          # View server logs
make stop          # Stop server
```

## Example Requests

```bash
# Simple GET requests
curl http://localhost:1080/controller/device/
curl http://localhost:1080/controller/template/
curl http://localhost:1080/monitoring/device/
curl http://localhost:1080/network-topology/topology/
```

## Web Dashboard

The built-in dashboard is the easiest way to work with MockServer:

**URL:** `http://localhost:1080/mockserver/dashboard`

**Features:**
- View all active expectations
- See request/response history
- Create/edit expectations visually
- Test endpoints interactively
- Monitor API usage

## Key Features

### 1. Automatic OpenAPI Mocking
All endpoints from the OpenAPI spec are automatically mocked!

### 2. Request Verification
Check which requests were received:
```bash
make verify
```

### 3. Stateful Responses
Return different responses based on call count or state.

### 4. Custom Expectations
Add your own custom responses in the `expectations/` directory.

### 5. Response Templates
Use dynamic templates with variables like `${now}`, `${request.path}`, etc.

## Management API

MockServer provides a REST API:

```bash
# Reset all expectations
curl -X PUT http://localhost:1080/mockserver/reset

# View active expectations
curl -X PUT http://localhost:1080/mockserver/retrieve?type=active_expectations

# View request log
curl -X PUT http://localhost:1080/mockserver/retrieve?type=requests
```

## Configuration

### Change Port
Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:1080"  # Use port 8080
```

### Adjust Log Level
Edit `config/mockserver.properties`:
```properties
mockserver.logLevel=DEBUG
```

### Customize OpenAPI Loading
Edit `config/initializerJson.json`:
```json
{
  "openAPIDefinition": {
    "specUrlOrPayload": "/config/openwisp-api-schema.json",
    "operationsAndResponses": {
      "/controller/.*": "200"
    }
  }
}
```

## Common Use Cases

### Development
Use MockServer to develop against the OpenWISP API without a running instance.

### Testing
Verify your application makes the correct API calls:
```bash
# After your tests run
make verify
```

### Integration Tests
Create specific expectations for test scenarios in `expectations/`.

### API Exploration
Use the dashboard to explore and test API endpoints interactively.

## Sharing with Team

```bash
# Setup Git
git init
git add .
git commit -m "Add OpenWISP MockServer"
git push

# Team members:
git clone <repo>
cd openwisp-mockserver
make start
make dashboard
```

## Troubleshooting

**Server not starting?**
```bash
make logs
```

**Port conflict?**
Edit `docker-compose.yml` and change port 1080.

**Expectations not loading?**
```bash
make restart
make expectations  # Verify they loaded
```

**Dashboard not accessible?**
Ensure you're using: `http://localhost:1080/mockserver/dashboard`

## Next Steps

1. ✅ Explore the dashboard
2. ✅ Test the API endpoints
3. ✅ Create custom expectations
4. ✅ Integrate with your development workflow

See the full [README.md](./README.md) for advanced features and configuration.
