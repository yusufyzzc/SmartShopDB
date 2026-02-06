"""Order schemas for request/response validation."""
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List
from decimal import Decimal


from .product import ProductResponse
from .customer import CustomerResponse


class OrderItemBase(BaseModel):
    """Base order item schema."""
    product_id: int
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(ge=0)
    
    # Do not include subtotal here as it's calculated


class OrderItemCreate(BaseModel):
    """Schema for creating an order item."""
    product_id: int
    quantity: int = Field(gt=0)


class OrderItemResponse(BaseModel):
    """Schema for order item response."""
    id: int
    product_id: int
    quantity: int
    unit_price: float
    product: Optional[ProductResponse] = None
    
    model_config = ConfigDict(from_attributes=True)


class OrderBase(BaseModel):
    """Base order schema."""
    customer_id: int
    status: str = "pending"


class OrderCreate(OrderBase):
    """Schema for creating a new order."""
    items: Optional[List[OrderItemCreate]] = []


class OrderUpdate(BaseModel):
    """Schema for updating an order."""
    status: Optional[str] = None


class OrderResponse(OrderBase):
    """Schema for order response."""
    id: int
    order_number: str
    total_amount: Decimal
    order_date: datetime
    created_at: datetime
    updated_at: datetime
    order_items: List[OrderItemResponse] = []
    customer: Optional[CustomerResponse] = None
    
    model_config = ConfigDict(from_attributes=True)
