# PREDUN Superset Starter Pack

A complete Apache Superset starter pack configured to work with Docker. It creates its own PostgreSQL database for Superset metadata and connects to your existing PREDUN PostgreSQL database for dashboard data.

## 📋 Prerequisites

- Docker and Docker Compose installed
- PREDUN PostgreSQL database running (like `predun-postgres`)
- User and schema configured in PREDUN PostgreSQL

## 🏗️ Architecture

This starter pack creates:
- **Superset Metadata Database**: A separate PostgreSQL container for Superset's internal data
- **Redis Cache**: For improved performance
- **Superset Application**: The main analytics platform

Your existing `predun-postgres` database remains untouched and is used only as a data source for creating dashboards.

## 🚀 Quick Installation

### 1. Clone and Setup

```bash
git clone <repository-url>
cd PREDUN-Superset
```

### 2. Configure Environment Variables

Edit the `.env` file with your credentials:

```bash
# Superset Admin Configuration
SUPERSET_ADMIN_USERNAME=admin
SUPERSET_ADMIN_PASSWORD=admin123
SUPERSET_ADMIN_EMAIL=admin@predun.com

# PREDUN PostgreSQL Data Source Configuration
POSTGRES_HOST=host.docker.internal
POSTGRES_PORT=5432
POSTGRES_DB=postgres
POSTGRES_USER=user
POSTGRES_PASSWORD=password
```

### 3. Run Automatic Setup

```bash
./setup.sh
```

### 4. Access Superset

- URL: http://localhost:8088
- User: admin (or configured in `.env`)
- Password: admin123 (or configured in `.env`)

## 🔧 Manual Configuration

If you prefer manual setup:

### 1. Start Services

```bash
docker-compose up -d
```

### 2. Configure Data Source Connection

Once in Superset, go to **Settings > Database Connections** and add your PREDUN database:

- **Database Type**: PostgreSQL
- **Host**: `host.docker.internal` (to connect from Docker to localhost)
- **Port**: `5432`
- **Database**: `postgres`
- **Username**: `user`
- **Password**: `password`
- **SQLAlchemy URI**: `postgresql://user:password@host.docker.internal:5432/postgres`

### 3. Default Schema

In **Advanced > SQL Alchemy > Schema**, specify: `base`

## 📁 Project Structure

```
PREDUN-Superset/
├── docker-compose.yml          # Docker Compose configuration
├── .env                        # Environment variables
├── setup.sh                   # Automatic installation script
├── superset_config/
│   └── superset_config.py     # Custom Superset configuration
├── data/
│   └── superset/             # Persistent Superset data
└── logs/                     # Application logs

Docker Services:
├── superset-db                 # PostgreSQL for Superset metadata
├── redis                       # Cache layer
└── superset                   # Main Superset application
```

## ⚙️ Custom Configuration

### superset_config.py

The `superset_config/superset_config.py` file contains:

- Superset metadata database configuration (internal PostgreSQL)
- Data source database configuration (PREDUN PostgreSQL)
- Redis configuration for caching
- Enabled feature flags
- Security configuration
- Timeouts and limits

## 🐳 Useful Docker Commands

```bash
# View Superset logs
docker-compose logs -f superset

# Restart services
docker-compose restart

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Access Superset container
docker-compose exec superset bash

# View container status
docker-compose ps
```
