#!/bin/bash

# PREDUN Superset Stop Script
# This script stops all Superset services

echo "🛑 Stopping PREDUN Superset services..."

# Stop and remove containers
docker-compose down

echo "✅ Superset services stopped successfully!"
echo ""
echo "💡 To start again, run: ./setup.sh or docker-compose up -d"
echo "🗑️  To remove all data, run: docker-compose down -v"
