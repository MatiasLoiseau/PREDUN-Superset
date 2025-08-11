#!/bin/bash

# PREDUN Superset Setup Script
# This script helps you set up Superset with your existing PostgreSQL database

set -e

echo "🚀 Setting up PREDUN Superset..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Check if PostgreSQL container is running
if ! docker ps | grep -q "predun-postgres"; then
    echo "⚠️  PostgreSQL container 'predun-postgres' is not running."
    echo "Please start your PostgreSQL container first:"
    echo "docker start predun-postgres"
    exit 1
fi

# Load environment variables
if [ -f .env ]; then
    echo "📄 Loading environment variables from .env file..."
    export $(grep -v '^#' .env | xargs)
else
    echo "❌ .env file not found. Please create it first."
    exit 1
fi

# Generate a random secret key if not provided
if [ "$SUPERSET_SECRET_KEY" = "your-secret-key-change-this-in-production" ]; then
    echo "🔐 Generating random secret key..."
    SECRET_KEY=$(openssl rand -base64 42)
    sed -i.bak "s|SUPERSET_SECRET_KEY=.*|SUPERSET_SECRET_KEY=$SECRET_KEY|" .env
    echo "✅ Secret key generated and saved to .env"
fi

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p superset_config
mkdir -p data/superset
mkdir -p logs

# Pull latest Superset image
echo "🐳 Pulling latest Superset image..."
docker pull apache/superset:latest

# Start services
echo "🚀 Starting Superset services..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 30

# Check if Superset is running
if docker ps | grep -q "superset_app"; then
    echo "✅ Superset is running!"
    echo ""
    echo "🎉 Setup completed successfully!"
    echo ""
    echo "📊 Access Superset at: http://localhost:8088"
    echo "👤 Admin username: $SUPERSET_ADMIN_USERNAME"
    echo "🔑 Admin password: $SUPERSET_ADMIN_PASSWORD"
    echo ""
    echo "🗄️  Superset Metadata Database (Internal):"
    echo "   This is automatically configured and managed by Docker"
    echo ""
    echo "🗄️  PREDUN Data Source Connection Details:"
    echo "   Host: $POSTGRES_HOST (from container: host.docker.internal)"
    echo "   Port: $POSTGRES_PORT"
    echo "   Database: $POSTGRES_DB"
    echo "   Username: $POSTGRES_USER"
    echo "   Schema: base"
    echo ""
    echo "💡 Tips:"
    echo "   - Use 'docker-compose logs -f superset' to view logs"
    echo "   - Use 'docker-compose down' to stop services"
    echo "   - Use 'docker-compose up -d' to restart services"
    echo ""
    echo "📖 To connect to your PREDUN PostgreSQL database in Superset:"
    echo "   1. Go to Settings > Database Connections"
    echo "   2. Click '+ DATABASE'"
    echo "   3. Select 'PostgreSQL'"
    echo "   4. Use the PREDUN connection details shown above"
    echo "   5. SQLAlchemy URI: postgresql://$POSTGRES_USER:$POSTGRES_PASSWORD@host.docker.internal:$POSTGRES_PORT/$POSTGRES_DB"
    echo "   6. In Advanced settings, set Default Schema to: base"
else
    echo "❌ Failed to start Superset. Check logs with: docker-compose logs superset"
    exit 1
fi
