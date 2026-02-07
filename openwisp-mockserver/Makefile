.PHONY: start stop restart logs test dashboard reset verify expectations requests help

# Start MockServer and load OpenAPI spec
start:
	@echo "Starting OpenWISP MockServer..."
	@docker compose up -d
	@sleep 5
	@echo "Loading OpenAPI spec..."
	@./load-openapi.sh > /dev/null 2>&1 || echo "⚠️  OpenAPI spec loading had issues"
	@echo "✅ MockServer running at http://localhost:1080"
	@echo "📊 Dashboard: http://localhost:1080/mockserver/dashboard"
	@echo ""
	@echo "⚠️  Note: MockServer's OpenAPI integration has limitations."
	@echo "   You may need to create custom expectations in the expectations/ folder."

# Stop MockServer
stop:
	@echo "Stopping MockServer..."
	@docker compose down
	@echo "✅ MockServer stopped"

# Restart MockServer
restart:
	@echo "Restarting MockServer..."
	@docker compose restart
	@sleep 3
	@echo "✅ MockServer restarted"

# View logs
logs:
	@docker compose logs -f mockserver

# Test some endpoints
test:
	@echo "Testing MockServer endpoints..."
	@echo "\n📱 Controller - Devices:"
	@curl -s http://localhost:1080/controller/device/ | jq . 2>/dev/null || curl -s http://localhost:1080/controller/device/
	@echo "\n📝 Controller - Templates:"
	@curl -s http://localhost:1080/controller/template/ | jq . 2>/dev/null || curl -s http://localhost:1080/controller/template/
	@echo "\n📊 Monitoring - Devices:"
	@curl -s http://localhost:1080/monitoring/device/ | jq . 2>/dev/null || curl -s http://localhost:1080/monitoring/device/
	@echo "\n✅ Tests complete"

# Open dashboard
dashboard:
	@echo "Opening MockServer Dashboard..."
	@echo "Dashboard URL: http://localhost:1080/mockserver/dashboard"
	@command -v xdg-open >/dev/null && xdg-open http://localhost:1080/mockserver/dashboard || echo "Open this URL in your browser: http://localhost:1080/mockserver/dashboard"

# Reset all expectations
reset:
	@echo "Resetting all expectations..."
	@curl -X PUT http://localhost:1080/mockserver/reset
	@echo "\n✅ All expectations reset"

# Verify requests
verify:
	@echo "Recent requests:"
	@curl -s -X PUT http://localhost:1080/mockserver/retrieve?type=requests | jq . 2>/dev/null || curl -X PUT http://localhost:1080/mockserver/retrieve?type=requests

# List active expectations
expectations:
	@echo "Active expectations:"
	@curl -s -X PUT http://localhost:1080/mockserver/retrieve?type=active_expectations | jq . 2>/dev/null || curl -X PUT http://localhost:1080/mockserver/retrieve?type=active_expectations

# List recorded requests
requests:
	@echo "Recorded requests:"
	@curl -s -X PUT http://localhost:1080/mockserver/retrieve?type=recorded_expectations | jq . 2>/dev/null || curl -X PUT http://localhost:1080/mockserver/retrieve?type=recorded_expectations

# Show help
help:
	@echo "OpenWISP MockServer - Available Commands:"
	@echo ""
	@echo "  make start        - Start MockServer"
	@echo "  make stop         - Stop MockServer"
	@echo "  make restart      - Restart MockServer"
	@echo "  make logs         - View server logs"
	@echo "  make test         - Test sample endpoints"
	@echo "  make dashboard    - Open web dashboard"
	@echo "  make reset        - Reset all expectations"
	@echo "  make expectations - List active expectations"
	@echo "  make verify       - Show request history"
	@echo "  make requests     - Show recorded requests"
	@echo "  make help         - Show this help"
	@echo ""
	@echo "Server URL: http://localhost:1080"
	@echo "Dashboard:  http://localhost:1080/mockserver/dashboard"
	@echo ""
