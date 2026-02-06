# SmartShopDB - Quick Start Guide

## Get Started in 3 Steps

### 1. Start the Application

```bash
cd SmartShopDB
docker-compose up -d
```

### 2. Load Sample Data

```bash
docker-compose exec db psql -U smartshop -d smartshopdb < db/seeds/seed_data.sql
```

Or copy and paste the SQL from `db/seeds/seed_data.sql` into psql:

```bash
docker-compose exec db psql -U smartshop -d smartshopdb
# Then paste the SQL content
```

### 3. Open the Application

Visit: **http://localhost:8000**


## Troubleshooting

**Port already in use?**
```bash
# Change port in .env
PORT=8001
```

**Database connection failed?**
```bash
# Check services
docker-compose ps

# View logs
docker-compose logs db
docker-compose logs app
```

**Reset database?**
```bash
docker-compose down -v
docker-compose up -d
```