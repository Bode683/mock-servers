# Quick Start Guide

## Getting Started (3 Simple Steps)

### 1. Start the Server
```bash
make start
# OR
./start.sh
# OR
docker compose up -d
```

### 2. Test It Works
```bash
make test
# OR manually test:
curl http://localhost:8080/api/v1/monitoring/dashboard/
curl http://localhost:8080/api/v1/controller/device/
```

### 3. Stop the Server
```bash
make stop
# OR
docker compose down
```

## Available Commands

| Command | Description |
|---------|-------------|
| `make start` | Start the mock server |
| `make stop` | Stop the mock server |
| `make restart` | Restart (reload mappings) |
| `make logs` | View server logs |
| `make test` | Test all endpoints |
| `make help` | Show help |

## Adding New Endpoints

1. Create a new file in `mappings/` directory:

```json
{
  "request": {
    "method": "GET",
    "urlPath": "/api/v1/your-endpoint"
  },
  "response": {
    "status": 200,
    "headers": {
      "Content-Type": "application/json"
    },
    "jsonBody": {
      "message": "Your response here"
    }
  }
}
```

2. Restart the server:
```bash
make restart
```

3. Test your endpoint:
```bash
curl http://localhost:8080/api/v1/your-endpoint
```

## Example Endpoints

### ✅ Working Endpoints:
- `GET /api/v1/monitoring/dashboard/` - Returns monitoring stats
- `GET /api/v1/controller/device/` - Returns device list

### 📝 To Add More:
- Check `schemas/openwisp-api-schema.json` for all available API endpoints
- Create mapping files following the examples in `mappings/`

## Sharing with Team

### Initial Setup (One Time)
```bash
cd ~/openwisp-mock-server
git init
git add .
git commit -m "Initial WireMock setup for OpenWISP API"
git remote add origin <your-repo-url>
git push -u origin main
```

### Team Member Setup
```bash
git clone <your-repo-url>
cd openwisp-mock-server
make start
```

## Troubleshooting

### Port 8080 already in use?
Edit `docker-compose.yml` and change:
```yaml
ports:
  - "9090:8080"  # Use port 9090 instead
```

### Changes not reflecting?
```bash
make restart
```

### Server not responding?
```bash
make logs  # Check for errors
```

## Need Help?
See the full [README.md](./README.md) for detailed documentation.
