#!/bin/bash

# PREDUN Superset Update Script
# This script updates Superset to the latest version

echo "🔄 Updating PREDUN Superset..."

# Stop current services
echo "⏹️  Stopping current services..."
docker-compose down

# Pull latest images
echo "🐳 Pulling latest Superset image..."
docker pull apache/superset:latest
docker pull redis:7

# Start services with updated images
echo "🚀 Starting services with updated images..."
docker-compose up -d

# Wait for services
echo "⏳ Waiting for services to start..."
sleep 30

# Check status
if docker ps | grep -q "superset_app"; then
    echo "✅ Superset updated and running!"
    echo "📊 Access at: http://localhost:8088"
else
    echo "❌ Update failed. Check logs: docker-compose logs superset"
fi
