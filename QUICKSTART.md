# SmartShopDB - Quick Start Guide

## 🚀 Get Started in 3 Steps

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

---

## 📊 What You'll See

- **Dashboard**: KPIs and recent orders
- **Customers**: Add, edit, delete customers
- **Products**: Manage inventory with stock tracking
- **Orders**: Create orders with automatic stock updates
- **Reports**: 5 advanced SQL reports with filters

---

## 🗄️ Database Features Demonstrated

✅ **VIEW**: `v_order_summary` - Aggregated order data  
✅ **FUNCTION**: `fn_order_total()` - Calculate order totals  
✅ **TRIGGERS**: Auto-update stock and order totals  
✅ **5 Reports**: Best sellers, revenue trends, customer analytics

---

## 🔍 Verify Database Objects

```bash
# Connect to database
docker-compose exec db psql -U smartshop -d smartshopdb

# Check view
\d+ v_order_summary
SELECT * FROM v_order_summary LIMIT 5;

# Check function
\df+ fn_order_total
SELECT fn_order_total(1);

# Check triggers
\d order_items
```

---

## 📸 Screenshots for Database II Assignment

See [README.md](file:///c:/Users/Hp%20Omen/Desktop/SmartShopDB/README.md) section "Database II Assignment Guide" for complete list.

Key screenshots needed:
1. Schema structure (`\d+ customers`, `\d+ products`, etc.)
2. View definition and results
3. Function definition and execution
4. Trigger definitions
5. All 5 reports with data
6. CRUD operations in UI
7. Live deployment URL

---

## 🚂 Deploy to Railway

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway add postgresql
railway up

# Run migrations
railway run alembic upgrade head
```

---

## 🎨 Deploy to Render

1. Create PostgreSQL database on Render
2. Create Web Service from GitHub repo
3. Set build command: `pip install -r backend/requirements.txt && alembic upgrade head`
4. Set start command: `cd backend && gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:$PORT`
5. Add DATABASE_URL environment variable

---

## 📁 Project Structure

```
SmartShopDB/
├── backend/app/          # FastAPI application
│   ├── models/          # SQLAlchemy models
│   ├── routers/         # API endpoints
│   └── templates/       # HTML pages
├── db/
│   ├── migrations/      # Alembic migrations
│   └── seeds/          # Sample data
├── docker-compose.yml   # Local deployment
└── README.md           # Full documentation
```

---

## 🆘 Troubleshooting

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

---

For complete documentation, see [README.md](file:///c:/Users/Hp%20Omen/Desktop/SmartShopDB/README.md)
