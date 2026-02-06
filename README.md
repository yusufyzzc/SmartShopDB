# SmartShopDB - Online Shop Admin Dashboard

A production-ready admin dashboard for managing an online shop, built with FastAPI, PostgreSQL, and modern web technologies. This project demonstrates advanced database concepts including views, functions, triggers, and complex SQL queries.

## Project Overview

SmartShopDB is a full-stack web application designed for Database II coursework, featuring:

- **Backend**: Python FastAPI with SQLAlchemy ORM
- **Database**: PostgreSQL 15+ with advanced features
- **Frontend**: Jinja2 templates + CSS + HTML
- **Deployment**: Docker Compose (local) 


## Quick Start with Docker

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

## Manual Setup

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




## Database Schema

### Tables

1. **customers**: Customer information
2. **products**: Product inventory
3. **orders**: Customer orders
4. **order_items**: Items in each order
5. **payments**: Payment records


## Author

Created for Database II Final Project - 2026
