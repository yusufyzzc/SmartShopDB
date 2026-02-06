"""Report API endpoints with advanced SQL queries."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract, case, text
from typing import List, Optional
from datetime import date, datetime
from ..database import get_db
from ..models.order import Order, OrderItem
from ..models.product import Product
from ..models.customer import Customer
from ..models.payment import Payment
from ..schemas.report import (
    BestSellerReport,
    RevenueByMonthReport,
    CustomerSpendReport,
    AverageOrderValueReport,
    PendingOrderReport
)

router = APIRouter(prefix="/api/reports", tags=["reports"])


@router.get("/best-sellers", response_model=List[BestSellerReport])
def get_best_sellers(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get best-selling products by quantity sold."""
    query = db.query(
        Product.id.label("product_id"),
        Product.name.label("product_name"),
        Product.sku,
        func.sum(OrderItem.quantity).label("total_quantity_sold"),
        func.sum(OrderItem.subtotal).label("total_revenue")
    ).join(OrderItem, Product.id == OrderItem.product_id)\
     .join(Order, OrderItem.order_id == Order.id)
    
    if start_date:
        query = query.filter(func.date(Order.order_date) >= start_date)
    if end_date:
        query = query.filter(func.date(Order.order_date) <= end_date)
    
    results = query.group_by(Product.id, Product.name, Product.sku)\
                   .order_by(func.sum(OrderItem.quantity).desc())\
                   .limit(limit)\
                   .all()
    
    return [
        BestSellerReport(
            product_id=r.product_id,
            product_name=r.product_name,
            sku=r.sku,
            total_quantity_sold=r.total_quantity_sold or 0,
            total_revenue=r.total_revenue or 0
        )
        for r in results
    ]


@router.get("/revenue-by-month", response_model=List[RevenueByMonthReport])
def get_revenue_by_month(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db)
):
    """Get revenue aggregated by month."""
    month_names = ['', 'January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    
    query = db.query(
        extract('year', Order.order_date).label('year'),
        extract('month', Order.order_date).label('month'),
        func.sum(Order.total_amount).label('total_revenue'),
        func.count(Order.id).label('order_count')
    )
    
    if start_date:
        query = query.filter(func.date(Order.order_date) >= start_date)
    if end_date:
        query = query.filter(func.date(Order.order_date) <= end_date)
    
    results = query.group_by(
        extract('year', Order.order_date),
        extract('month', Order.order_date)
    ).order_by(
        extract('year', Order.order_date).desc(),
        extract('month', Order.order_date).desc()
    ).all()
    
    return [
        RevenueByMonthReport(
            year=int(r.year),
            month=int(r.month),
            month_name=month_names[int(r.month)],
            total_revenue=r.total_revenue or 0,
            order_count=r.order_count or 0
        )
        for r in results
    ]


@router.get("/customer-spend", response_model=List[CustomerSpendReport])
def get_customer_spend(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get top customers by total spend."""
    query = db.query(
        Customer.id.label("customer_id"),
        Customer.full_name.label("customer_name"),
        Customer.email.label("customer_email"),
        func.sum(Order.total_amount).label("total_spent"),
        func.count(Order.id).label("order_count")
    ).join(Order, Customer.id == Order.customer_id)
    
    if start_date:
        query = query.filter(func.date(Order.order_date) >= start_date)
    if end_date:
        query = query.filter(func.date(Order.order_date) <= end_date)
    
    results = query.group_by(Customer.id, Customer.full_name, Customer.email)\
                   .order_by(func.sum(Order.total_amount).desc())\
                   .limit(limit)\
                   .all()
    
    return [
        CustomerSpendReport(
            customer_id=r.customer_id,
            customer_name=r.customer_name,
            customer_email=r.customer_email,
            total_spent=r.total_spent or 0,
            order_count=r.order_count or 0
        )
        for r in results
    ]


@router.get("/average-order-value", response_model=List[AverageOrderValueReport])
def get_average_order_value(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db)
):
    """Get average order value trends over time."""
    query = db.query(
        func.date(Order.order_date).label('date'),
        func.count(Order.id).label('order_count'),
        func.sum(Order.total_amount).label('total_revenue'),
        func.avg(Order.total_amount).label('average_order_value')
    )
    
    if start_date:
        query = query.filter(func.date(Order.order_date) >= start_date)
    if end_date:
        query = query.filter(func.date(Order.order_date) <= end_date)
    
    results = query.group_by(func.date(Order.order_date))\
                   .order_by(func.date(Order.order_date).desc())\
                   .all()
    
    return [
        AverageOrderValueReport(
            date=r.date,
            order_count=r.order_count or 0,
            total_revenue=r.total_revenue or 0,
            average_order_value=r.average_order_value or 0
        )
        for r in results
    ]


@router.get("/pending-orders", response_model=List[PendingOrderReport])
def get_pending_orders(
    status_filter: Optional[str] = Query(None, description="Filter by order status"),
    db: Session = Depends(get_db)
):
    """Get orders that are pending or unpaid."""
    query = db.query(
        Order.id.label("order_id"),
        Order.order_number,
        Customer.full_name.label("customer_name"),
        Order.order_date,
        Order.total_amount,
        Order.status,
        func.coalesce(Payment.status, 'unpaid').label("payment_status")
    ).join(Customer, Order.customer_id == Customer.id)\
     .outerjoin(Payment, Order.id == Payment.order_id)
    
    if status_filter:
        query = query.filter(Order.status == status_filter)
    else:
        # Default: show pending/processing orders or unpaid orders
        query = query.filter(
            (Order.status.in_(['pending', 'processing'])) |
            (Payment.status.is_(None)) |
            (Payment.status == 'pending')
        )
    
    results = query.order_by(Order.order_date.desc()).all()
    
    return [
        PendingOrderReport(
            order_id=r.order_id,
            order_number=r.order_number,
            customer_name=r.customer_name,
            order_date=r.order_date,
            total_amount=r.total_amount,
            status=r.status,
            payment_status=r.payment_status
        )
        for r in results
    ]
