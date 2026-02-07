.PHONY: start stop restart logs test help

# Start the mock server
start:
	@echo "Starting OpenWISP Mock Server..."
	@docker compose up -d
	@sleep 2
	@echo "✅ Mock server running at http://localhost:8080"

# Stop the mock server
stop:
	@echo "Stopping OpenWISP Mock Server..."
	@docker compose down
	@echo "✅ Mock server stopped"

# Restart the mock server (useful after changing mappings)
restart:
	@echo "Restarting OpenWISP Mock Server..."
	@docker compose restart wiremock
	@sleep 2
	@echo "✅ Mock server restarted"

# View logs
logs:
	@docker compose logs -f wiremock

# Test the mock server
test:
	@echo "Testing mock endpoints..."
	@echo "\n📊 Monitoring Dashboard:"
	@curl -s http://localhost:8080/api/v1/monitoring/dashboard/ | jq .
	@echo "\n📱 Devices List:"
	@curl -s http://localhost:8080/api/v1/controller/device/ | jq .
	@echo "\n✅ Tests complete"

# Show available commands
help:
	@echo "OpenWISP Mock Server - Available Commands:"
	@echo ""
	@echo "  make start    - Start the mock server"
	@echo "  make stop     - Stop the mock server"
	@echo "  make restart  - Restart the mock server"
	@echo "  make logs     - View server logs"
	@echo "  make test     - Test mock endpoints"
	@echo "  make help     - Show this help message"
	@echo ""
