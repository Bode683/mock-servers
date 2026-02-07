.PHONY: start stop restart logs test help endpoints

# Start the Prism mock server
start:
	@echo "Starting OpenWISP Prism Mock Server..."
	@docker compose up -d
	@sleep 2
	@echo "✅ Prism mock server running at http://localhost:4010"
	@echo "📖 All OpenAPI endpoints are automatically mocked!"

# Stop the mock server
stop:
	@echo "Stopping Prism Mock Server..."
	@docker compose down
	@echo "✅ Prism mock server stopped"

# Restart the mock server
restart:
	@echo "Restarting Prism Mock Server..."
	@docker compose restart
	@sleep 2
	@echo "✅ Prism mock server restarted"

# View logs
logs:
	@docker compose logs -f prism

# Test some endpoints
test:
	@./test-api.sh

# List all available endpoints from OpenAPI spec
endpoints:
	@echo "Available API Endpoints:"
	@cat openwisp-api-schema.json | jq -r '.paths | keys[]' 2>/dev/null || echo "Install jq to see endpoints: sudo apt install jq"

# Show available commands
help:
	@echo "OpenWISP Prism Mock Server - Available Commands:"
	@echo ""
	@echo "  make start      - Start the Prism mock server"
	@echo "  make stop       - Stop the mock server"
	@echo "  make restart    - Restart the mock server"
	@echo "  make logs       - View server logs"
	@echo "  make test       - Test sample endpoints"
	@echo "  make endpoints  - List all available API endpoints"
	@echo "  make help       - Show this help message"
	@echo ""
	@echo "Server URL: http://localhost:4010"
	@echo ""
