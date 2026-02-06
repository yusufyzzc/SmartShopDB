"""Page routes for serving HTML templates."""
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from ..models.customer import Customer
from ..models.product import Product
from ..models.order import Order

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Login page."""
    return templates.TemplateResponse("login.html", {"request": request})


@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    """Registration page."""
    return templates.TemplateResponse("register.html", {"request": request})


@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request, db: Session = Depends(get_db)):
    """Dashboard page with KPIs."""
    total_customers = db.query(func.count(Customer.id)).scalar()
    total_products = db.query(func.count(Product.id)).scalar()
    total_orders = db.query(func.count(Order.id)).scalar()
    total_revenue = db.query(func.sum(Order.total_amount)).scalar() or 0
    
    recent_orders = db.query(Order).order_by(Order.order_date.desc()).limit(10).all()
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "total_customers": total_customers,
        "total_products": total_products,
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "recent_orders": recent_orders
    })


@router.get("/customers", response_class=HTMLResponse)
async def customers_page(request: Request, db: Session = Depends(get_db)):
    """Customers management page."""
    customers = db.query(Customer).all()
    return templates.TemplateResponse("customers.html", {
        "request": request,
        "customers": customers
    })


@router.get("/products", response_class=HTMLResponse)
async def products_page(request: Request, db: Session = Depends(get_db)):
    """Products management page."""
    products = db.query(Product).all()
    categories = db.query(Product.category).distinct().all()
    return templates.TemplateResponse("products.html", {
        "request": request,
        "products": products,
        "categories": [c[0] for c in categories if c[0]]
    })


@router.get("/orders", response_class=HTMLResponse)
async def orders_page(request: Request, db: Session = Depends(get_db)):
    """Orders management page."""
    orders = db.query(Order).order_by(Order.order_date.desc()).all()
    customers = db.query(Customer).all()
    products = db.query(Product).filter(Product.is_active == True).all()
    return templates.TemplateResponse("orders.html", {
        "request": request,
        "orders": orders,
        "customers": customers,
        "products": products
    })


@router.get("/orders/{order_id}", response_class=HTMLResponse)
async def order_view_page(request: Request, order_id: int, db: Session = Depends(get_db)):
    """Individual order view page."""
    from fastapi import HTTPException
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return templates.TemplateResponse("order_view.html", {
        "request": request,
        "order": order
    })


@router.get("/reports", response_class=HTMLResponse)
async def reports_page(request: Request):
    """Reports page."""
    return templates.TemplateResponse("reports.html", {
        "request": request
    })


@router.get("/settings", response_class=HTMLResponse)
async def settings_page(request: Request):
    """Settings page."""
    return templates.TemplateResponse("settings.html", {
        "request": request
    })
