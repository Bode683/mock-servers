#!/bin/bash
# Helper script to test OpenWISP API endpoints with authentication

# Default auth token (can be any value for the mock server)
AUTH_TOKEN="${AUTH_TOKEN:-test-token}"
BASE_URL="${BASE_URL:-http://localhost:4010}"

# Function to make authenticated requests
api_get() {
    local endpoint="$1"
    echo "📡 GET ${BASE_URL}${endpoint}"
    curl -s -H "Authorization: Bearer ${AUTH_TOKEN}" "${BASE_URL}${endpoint}" | jq . 2>/dev/null || curl -s -H "Authorization: Bearer ${AUTH_TOKEN}" "${BASE_URL}${endpoint}"
}

# Show usage
if [ "$1" == "--help" ] || [ "$1" == "-h" ]; then
    echo "Usage: ./test-api.sh [endpoint]"
    echo ""
    echo "Examples:"
    echo "  ./test-api.sh /controller/device/"
    echo "  ./test-api.sh /controller/template/"
    echo "  ./test-api.sh /monitoring/device/"
    echo ""
    echo "Or run without arguments to test common endpoints"
    exit 0
fi

# If endpoint provided, test it
if [ -n "$1" ]; then
    api_get "$1"
    exit 0
fi

# Otherwise, test common endpoints
echo "Testing common OpenWISP API endpoints..."
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📱 Controller - Devices"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
api_get "/controller/device/"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📝 Controller - Templates"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
api_get "/controller/template/"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔐 Controller - Credentials"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
api_get "/controller/credential/"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 Monitoring - Devices"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
api_get "/monitoring/device/"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🌐 Network Topology"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
api_get "/network-topology/topology/"
echo ""

echo "✅ Testing complete!"
