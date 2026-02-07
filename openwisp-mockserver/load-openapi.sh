#!/bin/bash
# Script to load OpenAPI spec into MockServer

MOCKSERVER_URL="${MOCKSERVER_URL:-http://localhost:1080}"
CONFIG_DIR="$HOME/Desktop/openwisp/openwisp-mockserver/config"

echo "Loading OpenWISP OpenAPI spec into MockServer..."
echo "MockServer URL: $MOCKSERVER_URL"
echo ""

# Create wrapper JSON with spec embedded (using OpenAPI 3.x version)
echo '{"specUrlOrPayload":' > /tmp/openapi-payload.json
cat "$CONFIG_DIR/openwisp-api-schema-v3.json" >> /tmp/openapi-payload.json
echo '}' >> /tmp/openapi-payload.json

# Load OpenAPI spec
curl -X PUT "$MOCKSERVER_URL/mockserver/openapi" \
  -H "Content-Type: application/json" \
  -d @/tmp/openapi-payload.json

rm -f /tmp/openapi-payload.json

echo ""
echo ""
echo "✅ OpenAPI spec loading requested!"
echo ""
echo "Checking if expectations were created..."
sleep 2
curl -s -X PUT "$MOCKSERVER_URL/mockserver/retrieve?type=active_expectations" | jq 'length' 2>/dev/null || echo "Could not retrieve expectations count"

echo ""
echo "Testing an endpoint..."
curl -s "$MOCKSERVER_URL/controller/device/" | jq . 2>/dev/null | head -30 || curl -s "$MOCKSERVER_URL/controller/device/"
