"""Order API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from ..database import get_db
from ..models.order import Order, OrderItem
from ..models.product import Product
from ..schemas.order import OrderCreate, OrderUpdate, OrderResponse, OrderItemCreate, OrderItemResponse

router = APIRouter(prefix="/api/orders", tags=["orders"])


def generate_order_number() -> str:
    """Generate a unique order number."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"ORD-{timestamp}"


@router.get("", response_model=List[OrderResponse])
def get_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all orders with pagination."""
    orders = db.query(Order).offset(skip).limit(limit).all()
    return orders


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Get a specific order by ID."""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    """Create a new order."""
    # Create order
    db_order = Order(
        customer_id=order.customer_id,
        order_number=generate_order_number(),
        status=order.status,
        total_amount=0
    )
    db.add(db_order)
    db.flush()  # Get order ID without committing
    
    # Add order items if provided
    total = 0
    for item in order.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        if product.stock_quantity < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for product {product.name}"
            )
        
        subtotal = product.price * item.quantity
        db_item = OrderItem(
            order_id=db_order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=product.price,
            subtotal=subtotal
        )
        db.add(db_item)
        total += subtotal
        
        # Update stock
        product.stock_quantity -= item.quantity
    
    db_order.total_amount = total
    db.flush()  # Flush changes without committing
    db.refresh(db_order)
    return db_order


@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, order: OrderUpdate, db: Session = Depends(get_db)):
    """Update an order (mainly status)."""
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    update_data = order.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_order, field, value)
    
    db.flush()  # Flush changes without committing
    db.refresh(db_order)
    return db_order


@router.post("/{order_id}/items", response_model=OrderItemResponse, status_code=status.HTTP_201_CREATED)
def add_order_item(order_id: int, item: OrderItemCreate, db: Session = Depends(get_db)):
    """Add an item to an existing order."""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    product = db.query(Product).filter(Product.id == item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.stock_quantity < item.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    subtotal = product.price * item.quantity
    db_item = OrderItem(
        order_id=order_id,
        product_id=item.product_id,
        quantity=item.quantity,
        unit_price=product.price,
        subtotal=subtotal
    )
    db.add(db_item)
    
    # Update stock and order total
    product.stock_quantity -= item.quantity
    order.total_amount += subtotal
    
    db.flush()  # Flush changes without committing
    db.refresh(db_item)
    return db_item


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order_item(item_id: int, db: Session = Depends(get_db)):
    """Remove an item from an order."""
    db_item = db.query(OrderItem).filter(OrderItem.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Order item not found")
    
    # Restore stock
    product = db.query(Product).filter(Product.id == db_item.product_id).first()
    if product:
        product.stock_quantity += db_item.quantity
    
    # Update order total
    order = db.query(Order).filter(Order.id == db_item.order_id).first()
    if order:
        order.total_amount -= db_item.subtotal
    
    db.delete(db_item)
    db.flush()  # Flush deletion without committing
    return None


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    """Delete an order and restore product stock."""
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Restore stock for all order items
    for item in db_order.order_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if product:
            product.stock_quantity += item.quantity
    
    # Delete order (cascade will delete order items)
    db.delete(db_order)
    db.flush()  # Flush deletion without committing
    return None
