# OpenWISP Prism Mock Server

A Stoplight Prism mock server for the OpenWISP API. Prism automatically generates mock responses based on the OpenAPI specification with **zero configuration required**.

## Why Prism?

- ✅ **Native OpenAPI Support** - Directly consumes OpenAPI/Swagger specs
- ✅ **Zero Configuration** - No manual mapping files needed
- ✅ **Example-Based Mocking** - Uses examples from the spec when available
- ✅ **Dynamic Response Generation** - Generates realistic responses from schemas
- ✅ **Request Validation** - Validates requests against the schema
- ✅ **Prefer Examples** - Returns spec examples by default
- ✅ **Fast & Lightweight** - Starts in seconds

## Prerequisites

- Docker and Docker Compose installed

## Quick Start

### 1. Start the Mock Server

```bash
docker compose up -d
```

The mock server will be available at: `http://localhost:4010`

### 2. Test the Mock Server

```bash
# List all devices
curl http://localhost:4010/api/v1/controller/device/

# Get monitoring dashboard
curl http://localhost:4010/api/v1/monitoring/dashboard/

# Any endpoint from the OpenAPI spec works!
curl http://localhost:4010/api/v1/controller/template/
```

### 3. View Logs

```bash
docker compose logs -f prism
```

### 4. Stop the Mock Server

```bash
docker compose down
```

## Features

### Automatic Mock Responses

Prism automatically generates mock responses for **all endpoints** defined in the OpenAPI schema. No manual configuration needed!

### Request Validation

Prism validates incoming requests against the OpenAPI spec:

```bash
# Valid request - works
curl http://localhost:4010/api/v1/controller/device/

# Invalid path - returns 404
curl http://localhost:4010/api/invalid/path
```

### Dynamic vs Static Responses

**Dynamic Mode (default):** Generates random data based on schema
**Static Mode:** Returns the same response every time

To enable static mode:
```yaml
# In docker-compose.yml, change command to:
command: mock -h 0.0.0.0 --dynamic false /openapi/openwisp-api-schema.json
```

### CORS Support

CORS is enabled by default, so you can call the API from web applications.

## Configuration Options

Edit `docker-compose.yml` to customize Prism behavior:

```yaml
services:
  prism:
    command: mock -h 0.0.0.0 [OPTIONS] /openapi/openwisp-api-schema.json
```

**Common Options:**

| Option | Description | Default |
|--------|-------------|---------|
| `--dynamic` | Generate dynamic responses | `true` |
| `--cors` | Enable CORS | `true` |
| `-p, --port` | Port to run on | `4010` |
| `--errors` | Include error responses | `false` |
| `--validateRequest` | Validate incoming requests | `true` |

**Example with options:**
```yaml
command: mock -h 0.0.0.0 --dynamic false --errors /openapi/openwisp-api-schema.json
```

## Advanced Usage

### Use Specific Examples

If your OpenAPI spec has multiple examples, you can prefer specific ones:

```bash
curl -H "Prefer: example=device-example-1" http://localhost:4010/api/v1/controller/device/
```

### Request Validation Errors

When validation fails, Prism returns detailed error messages:

```bash
curl -X POST http://localhost:4010/api/v1/controller/device/ \
  -H "Content-Type: application/json" \
  -d '{"invalid": "data"}'

# Returns validation errors
```

### Change Port

Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:4010"  # Access on port 8080 instead
```

## Updating the OpenAPI Schema

1. Replace `openwisp-api-schema.json` with the new version
2. Restart Prism:
   ```bash
   docker compose restart
   ```

## Comparison: Prism vs WireMock

| Feature | Prism | WireMock |
|---------|-------|----------|
| OpenAPI Native | ✅ Yes | ❌ No (needs conversion) |
| Setup Time | 1 minute | 30+ minutes |
| Auto-generates Responses | ✅ Yes | ❌ Manual mappings |
| Request Validation | ✅ Yes | ❌ No |
| Dynamic Responses | ✅ Yes | Limited |
| Example Preference | ✅ Yes | Manual |
| Learning Curve | Easy | Moderate |

## Testing All Endpoints

Prism automatically mocks **all** endpoints in your OpenAPI spec. To see all available endpoints:

```bash
# Install jq if needed: sudo apt install jq
cat openwisp-api-schema.json | jq -r '.paths | keys[]'
```

Then test any endpoint:
```bash
curl http://localhost:4010/<endpoint-path>
```

## Troubleshooting

### Port already in use
Change the port in `docker-compose.yml`:
```yaml
ports:
  - "9090:4010"  # Use port 9090 instead
```

### Schema validation errors
Check the Prism logs for details:
```bash
docker compose logs prism
```

### Can't access endpoints
Make sure the path matches exactly what's in the OpenAPI spec:
```bash
# Check available paths
cat openwisp-api-schema.json | jq '.paths | keys'
```

## Sharing with Team

### Initial Setup (One Time)
```bash
cd ~/Desktop/openwisp/openwisp-prism-server
git init
git add .
git commit -m "Initial Prism mock server setup for OpenWISP"
git remote add origin <your-repo-url>
git push -u origin main
```

### Team Member Setup
```bash
git clone <your-repo-url>
cd openwisp-prism-server
docker compose up -d
```

That's it! No additional configuration needed.

## Documentation

- [Prism Documentation](https://docs.stoplight.io/docs/prism)
- [Prism CLI Options](https://docs.stoplight.io/docs/prism/9528b5a8272c0-prism-cli)
- [Mock Server Guide](https://docs.stoplight.io/docs/prism/83dbbd75532cf-http-mocking)

## License

This mock server setup is for development and testing purposes only.
OpenWISP is licensed under the BSD 3-Clause License.
