"""Report schemas for response validation."""
from pydantic import BaseModel, ConfigDict
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal


class BestSellerReport(BaseModel):
    """Schema for best seller report."""
    product_id: int
    product_name: str
    sku: str
    total_quantity_sold: int
    total_revenue: Decimal
    
    model_config = ConfigDict(from_attributes=True)


class RevenueByMonthReport(BaseModel):
    """Schema for revenue by month report."""
    year: int
    month: int
    month_name: str
    total_revenue: Decimal
    order_count: int
    
    model_config = ConfigDict(from_attributes=True)


class CustomerSpendReport(BaseModel):
    """Schema for customer spend report."""
    customer_id: int
    customer_name: str
    customer_email: str
    total_spent: Decimal
    order_count: int
    
    model_config = ConfigDict(from_attributes=True)


class AverageOrderValueReport(BaseModel):
    """Schema for average order value report."""
    date: date
    order_count: int
    total_revenue: Decimal
    average_order_value: Decimal
    
    model_config = ConfigDict(from_attributes=True)


class PendingOrderReport(BaseModel):
    """Schema for pending order report."""
    order_id: int
    order_number: str
    customer_name: str
    order_date: datetime
    total_amount: Decimal
    status: str
    payment_status: str
    
    model_config = ConfigDict(from_attributes=True)


class ReportFilters(BaseModel):
    """Schema for report filters."""
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    limit: int = 10
