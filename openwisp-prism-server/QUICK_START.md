# Quick Start Guide

## TL;DR - 3 Commands to Get Started

```bash
# 1. Start the server
make start

# 2. Test it
make test

# 3. Stop when done
make stop
```

## What You Get

✨ **Instant Mock API** - All 100+ OpenWISP API endpoints are automatically mocked!

No configuration, no mapping files, no setup - just start and go.

## Basic Commands

```bash
make start      # Start the server
make test       # Test endpoints
make logs       # View logs
make endpoints  # List all available endpoints
make stop       # Stop the server
```

## Example Requests

```bash
# Devices
curl http://localhost:4010/api/v1/controller/device/

# Templates
curl http://localhost:4010/api/v1/controller/template/

# Monitoring
curl http://localhost:4010/api/v1/monitoring/dashboard/

# Network Topology
curl http://localhost:4010/api/v1/network-topology/topology/

# RADIUS
curl http://localhost:4010/api/v1/radius/organization/

# Any endpoint from the OpenAPI spec works!
```

## How It Works

1. Prism reads `openwisp-api-schema.json`
2. Automatically creates mock endpoints for every path
3. Generates realistic responses based on schemas
4. Validates requests against the spec

## Key Features

- 🚀 **Zero Configuration** - Just start and use
- 📝 **Request Validation** - Invalid requests return proper errors
- 🎲 **Dynamic Responses** - Random realistic data on each request
- 🌐 **CORS Enabled** - Works from web browsers
- 📚 **All Endpoints** - Every OpenAPI endpoint is mocked

## Customization

### Use Static Responses

Edit `docker-compose.yml`:
```yaml
command: mock -h 0.0.0.0 --dynamic false /openapi/openwisp-api-schema.json
```

### Change Port

Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:4010"  # Use port 8080
```

Then restart: `make restart`

## Sharing with Team

```bash
# Setup Git
git init
git add .
git commit -m "Add OpenWISP Prism mock server"
git push

# Team members just need:
git clone <repo>
cd openwisp-prism-server
make start
```

## Need More Details?

See the full [README.md](./README.md) for advanced usage and configuration.

## Troubleshooting

**Server not starting?**
```bash
make logs  # Check for errors
```

**Port already in use?**
Edit `docker-compose.yml` and change `4010` to another port.

**Can't find an endpoint?**
```bash
make endpoints  # List all available endpoints
```
