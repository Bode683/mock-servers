#!/bin/bash
# Quick start script for OpenWISP Mock Server

echo "Starting OpenWISP Mock Server..."
docker compose up -d

echo ""
echo "Waiting for server to be ready..."
sleep 3

echo ""
echo "✅ Mock Server is running!"
echo ""
echo "📍 Server URL: http://localhost:8080"
echo ""
echo "🧪 Test endpoints:"
echo "  curl http://localhost:8080/api/v1/monitoring/dashboard/"
echo "  curl http://localhost:8080/api/v1/controller/device/"
echo ""
echo "📖 View logs:"
echo "  docker compose logs -f wiremock"
echo ""
echo "🛑 Stop server:"
echo "  docker compose down"
echo ""
