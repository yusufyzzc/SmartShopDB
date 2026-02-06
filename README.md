# SmartShopDB - Online Shop Admin Dashboard

A production-ready admin dashboard for managing an online shop, built with FastAPI, PostgreSQL, and modern web technologies. This project demonstrates advanced database concepts including views, functions, triggers, and complex SQL queries.

## 🎯 Project Overview

SmartShopDB is a full-stack web application designed for Database II coursework, featuring:

- **Backend**: Python FastAPI with SQLAlchemy ORM
- **Database**: PostgreSQL 15+ with advanced features
- **Frontend**: Jinja2 templates + Tailwind CSS + HTMX
- **Deployment**: Docker Compose (local) + Railway/Render (production)

### Key Features

✅ **CRUD Operations**: Customers, Products, Orders  
✅ **Order Management**: Dynamic item addition with real-time total calculation  
✅ **Advanced Reports**: 5 SQL-based reports with date filtering  
✅ **Database Objects**:
- 1 VIEW: `v_order_summary` (aggregates order data)
- 1 FUNCTION: `fn_order_total()` (calculates order totals)
- 2 TRIGGERS: Auto-update stock & order totals  
✅ **Normalized Schema**: 3NF with proper constraints  
✅ **Production Ready**: Health checks, migrations, seed data

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Quick Start with Docker](#quick-start-with-docker)
3. [Manual Setup](#manual-setup)
4. [Database Migrations](#database-migrations)
5. [Deployment to Railway](#deployment-to-railway)
6. [Deployment to Render](#deployment-to-render)
7. [Database II Assignment Guide](#database-ii-assignment-guide)
8. [API Documentation](#api-documentation)
9. [Project Structure](#project-structure)

---

## 🔧 Prerequisites

- **Docker & Docker Compose** (recommended) OR
- **Python 3.11+**
- **PostgreSQL 15+**
- **Git**

---

## 🚀 Quick Start with Docker

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd SmartShopDB
```

### 2. Create Environment File

```bash
cp .env.example .env
```

### 3. Start Services

```bash
docker-compose up -d
```

This will:
- Start PostgreSQL database
- Start FastAPI application
- Run migrations automatically
- Expose app at http://localhost:8000

### 4. Load Seed Data

```bash
docker-compose exec db psql -U smartshop -d smartshopdb -f /app/db/seeds/seed_data.sql
```

Or manually:

```bash
docker-compose exec db psql -U smartshop -d smartshopdb
# Then paste the contents of db/seeds/seed_data.sql
```

### 5. Access the Application

Open your browser to: **http://localhost:8000**

Default credentials: Admin User (no authentication required for demo)

---

## 🛠️ Manual Setup

### 1. Install Python Dependencies

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Set Up PostgreSQL

Create database and user:

```sql
CREATE USER smartshop WITH PASSWORD 'smartshop123';
CREATE DATABASE smartshopdb OWNER smartshop;
GRANT ALL PRIVILEGES ON DATABASE smartshopdb TO smartshop;
```

### 3. Configure Environment

Create `.env` file in project root:

```env
DATABASE_URL=postgresql://smartshop:smartshop123@localhost:5432/smartshopdb
PORT=8000
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### 4. Run Migrations

```bash
# From project root
alembic upgrade head
```

### 5. Load Seed Data

```bash
psql -U smartshop -d smartshopdb -f db/seeds/seed_data.sql
```

### 6. Start the Application

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

Visit: **http://localhost:8000**

---

## 🗄️ Database Migrations

### View Migration Status

```bash
alembic current
alembic history
```

### Create New Migration

```bash
alembic revision -m "description of changes"
```

### Apply Migrations

```bash
# Upgrade to latest
alembic upgrade head

# Upgrade one version
alembic upgrade +1

# Downgrade one version
alembic downgrade -1

# Downgrade to base
alembic downgrade base
```

### Migration Files

- `001_initial.py`: Creates all tables with constraints and indexes
- `002_db_objects.py`: Creates view, functions, and triggers

---

## 🚂 Deployment to Railway

### Method 1: Using Railway CLI

1. **Install Railway CLI**

```bash
npm install -g @railway/cli
```

2. **Login to Railway**

```bash
railway login
```

3. **Initialize Project**

```bash
railway init
```

4. **Add PostgreSQL**

```bash
railway add postgresql
```

5. **Deploy**

```bash
railway up
```

6. **Set Environment Variables**

Railway will automatically set `DATABASE_URL` and `PORT`. Add:

```bash
railway variables set SECRET_KEY=your-production-secret-key
railway variables set DEBUG=False
```

7. **Run Migrations**

```bash
railway run alembic upgrade head
```

8. **Load Seed Data** (optional)

```bash
railway run psql $DATABASE_URL -f db/seeds/seed_data.sql
```

### Method 2: Using Railway Dashboard

1. Go to [railway.app](https://railway.app)
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Add PostgreSQL database from the dashboard
5. Set environment variables in Settings
6. Railway will auto-deploy on push to main branch

---

## 🎨 Deployment to Render

### 1. Create PostgreSQL Database

1. Go to [render.com](https://render.com)
2. Click "New +" → "PostgreSQL"
3. Configure:
   - Name: `smartshopdb`
   - Database: `smartshopdb`
   - User: `smartshop`
   - Region: Choose closest to you
4. Copy the **Internal Database URL**

### 2. Create Web Service

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: `smartshopdb-app`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r backend/requirements.txt && alembic upgrade head`
   - **Start Command**: `cd backend && gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:$PORT`

### 3. Set Environment Variables

In the Render dashboard, add:

```
DATABASE_URL=<your-internal-database-url>
SECRET_KEY=<generate-a-secure-key>
DEBUG=False
```

### 4. Deploy

Click "Create Web Service". Render will:
- Install dependencies
- Run migrations
- Start the application

### 5. Load Seed Data (Optional)

Use Render Shell or connect via psql:

```bash
psql <your-external-database-url> -f db/seeds/seed_data.sql
```

---

## 📚 Database II Assignment Guide

### Required Screenshots for Submission

#### 1. Schema Design (Week 1-2)
- **Screenshot**: pgAdmin or psql showing table structure
- **Command**: `\d+ customers`, `\d+ products`, `\d+ orders`, etc.
- **What to capture**: All tables with columns, types, constraints

#### 2. Constraints & Indexes (Week 1-2)
- **Screenshot**: Constraint definitions
- **Command**: `\d+ orders` (shows CHECK constraints)
- **What to capture**: PK, FK, UNIQUE, CHECK, NOT NULL constraints

#### 3. Migration Files (Week 3)
- **Screenshot**: `db/migrations/versions/` directory
- **What to capture**: Both migration files with code visible

#### 4. Database View (Week 9)
- **Screenshot**: View definition and sample query
- **Commands**:
  ```sql
  \d+ v_order_summary
  SELECT * FROM v_order_summary LIMIT 5;
  ```

#### 5. Database Function (Week 9)
- **Screenshot**: Function definition and execution
- **Commands**:
  ```sql
  \df+ fn_order_total
  SELECT fn_order_total(1);
  ```

#### 6. Database Triggers (Week 9)
- **Screenshot**: Trigger definitions
- **Commands**:
  ```sql
  \d order_items
  -- Shows triggers attached to table
  ```

#### 7. Reports Output (Week 6)
- **Screenshot**: All 5 reports with data
- **URL**: `/reports` page showing:
  - Best Sellers
  - Revenue by Month
  - Customer Spend
  - Average Order Value
  - Pending Orders

#### 8. CRUD Operations (Week 3-4)
- **Screenshots**: 
  - Customer list and add form
  - Product list and edit form
  - Order creation with items

#### 9. Live Deployment (Week 12)
- **Screenshot**: Browser showing deployed app URL
- **What to capture**: Railway or Render URL with working dashboard

#### 10. Database Logs (Week 9)
- **Screenshot**: PostgreSQL logs showing trigger execution
- **How**: Enable logging in PostgreSQL and capture INSERT/UPDATE on order_items

### Weekly Implementation Plan

| Week | Tasks | Deliverables |
|------|-------|--------------|
| 1-2 | Schema design, ER diagram | Schema DDL, constraints documentation |
| 3-4 | Backend API, models | CRUD endpoints, API tests |
| 5-6 | Frontend, reports | UI screenshots, report queries |
| 7-8 | Order management | Order flow demonstration |
| 9-10 | Views, functions, triggers | SQL code, execution screenshots |
| 11-12 | Deployment, testing | Live URL, final documentation |

### Grading Checklist

- ✅ Normalized schema (3NF)
- ✅ All constraint types used
- ✅ Proper indexing strategy
- ✅ 1 VIEW implemented
- ✅ 1 FUNCTION implemented
- ✅ 1+ TRIGGER implemented
- ✅ 5 advanced SQL reports
- ✅ CRUD operations functional
- ✅ Seed data loaded
- ✅ Deployed to cloud platform

---

## 📖 API Documentation

### Base URL

- Local: `http://localhost:8000`
- Production: `https://your-app.railway.app` or `https://your-app.onrender.com`

### Health Check

```
GET /health
```

### Customers

```
GET    /api/customers          # List all customers
GET    /api/customers/{id}     # Get customer by ID
POST   /api/customers          # Create customer
PUT    /api/customers/{id}     # Update customer
DELETE /api/customers/{id}     # Delete customer
```

### Products

```
GET    /api/products           # List all products
GET    /api/products/{id}      # Get product by ID
POST   /api/products           # Create product
PUT    /api/products/{id}      # Update product
DELETE /api/products/{id}      # Delete product
```

### Orders

```
GET    /api/orders             # List all orders
GET    /api/orders/{id}        # Get order by ID
POST   /api/orders             # Create order with items
PUT    /api/orders/{id}        # Update order status
POST   /api/orders/{id}/items  # Add item to order
DELETE /api/order-items/{id}   # Remove item from order
```

### Reports

```
GET /api/reports/best-sellers?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&limit=10
GET /api/reports/revenue-by-month?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
GET /api/reports/customer-spend?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&limit=10
GET /api/reports/average-order-value?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
GET /api/reports/pending-orders?status_filter=pending
```

### Pages (HTML)

```
GET /              # Dashboard
GET /customers     # Customers page
GET /products      # Products page
GET /orders        # Orders page
GET /reports       # Reports page
GET /settings      # Settings page
```

---

## 📁 Project Structure

```
SmartShopDB/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routers/         # API endpoints
│   │   ├── templates/       # Jinja2 HTML templates
│   │   ├── config.py        # Configuration
│   │   ├── database.py      # Database connection
│   │   └── main.py          # FastAPI app
│   ├── static/
│   │   ├── css/            # Custom styles
│   │   └── js/             # JavaScript
│   └── requirements.txt
├── db/
│   ├── migrations/
│   │   ├── versions/       # Alembic migrations
│   │   └── env.py
│   └── seeds/
│       └── seed_data.sql   # Sample data
├── docker-compose.yml
├── Dockerfile
├── alembic.ini
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔍 Database Schema

### Tables

1. **customers**: Customer information
2. **products**: Product inventory
3. **orders**: Customer orders
4. **order_items**: Items in each order
5. **payments**: Payment records

### Database Objects

- **View**: `v_order_summary` - Aggregated order information
- **Function**: `fn_order_total(order_id)` - Calculate order total
- **Trigger**: `trg_update_product_stock` - Auto-update stock on order changes
- **Trigger**: `trg_update_order_total` - Auto-update order total on item changes

---

## 🐛 Troubleshooting

### Database Connection Issues

```bash
# Check PostgreSQL is running
docker-compose ps

# View logs
docker-compose logs db
docker-compose logs app
```

### Migration Errors

```bash
# Reset database (WARNING: deletes all data)
alembic downgrade base
alembic upgrade head
```

### Port Already in Use

```bash
# Change port in .env
PORT=8001

# Or stop conflicting service
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

---

## 📝 License

This project is created for educational purposes as part of Database II coursework.

---

## 👨‍💻 Author

Created for Database II Assignment - 2026

---

## 🙏 Acknowledgments

- FastAPI documentation
- SQLAlchemy documentation
- Tailwind CSS
- PostgreSQL community
