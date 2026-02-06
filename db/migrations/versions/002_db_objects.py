"""Add database views, functions, and triggers

Revision ID: 002_db_objects
Revises: 001_initial
Create Date: 2026-02-04

"""
from typing import Sequence, Union
from alembic import op

# revision identifiers, used by Alembic.
revision: str = '002_db_objects'
down_revision: Union[str, None] = '001_initial'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create view: v_order_summary
    op.execute("""
        CREATE VIEW v_order_summary AS
        SELECT 
            o.id,
            o.order_number,
            o.order_date,
            o.status,
            o.total_amount,
            c.full_name as customer_name,
            c.email as customer_email,
            COUNT(oi.id) as item_count,
            COALESCE(p.status, 'unpaid') as payment_status
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        LEFT JOIN order_items oi ON o.id = oi.order_id
        LEFT JOIN payments p ON o.id = p.order_id
        GROUP BY o.id, o.order_number, o.order_date, o.status, o.total_amount, 
                 c.full_name, c.email, p.status;
    """)
    
    # Create function: fn_order_total
    op.execute("""
        CREATE OR REPLACE FUNCTION fn_order_total(p_order_id INT)
        RETURNS DECIMAL(10,2) AS $$
        DECLARE
            v_total DECIMAL(10,2);
        BEGIN
            SELECT COALESCE(SUM(subtotal), 0)
            INTO v_total
            FROM order_items
            WHERE order_id = p_order_id;
            
            RETURN v_total;
        END;
        $$ LANGUAGE plpgsql;
    """)
    
    # Create function for stock update trigger
    op.execute("""
        CREATE OR REPLACE FUNCTION fn_update_product_stock()
        RETURNS TRIGGER AS $$
        BEGIN
            IF TG_OP = 'INSERT' THEN
                UPDATE products
                SET stock_quantity = stock_quantity - NEW.quantity
                WHERE id = NEW.product_id;
                RETURN NEW;
            ELSIF TG_OP = 'UPDATE' THEN
                UPDATE products
                SET stock_quantity = stock_quantity + OLD.quantity - NEW.quantity
                WHERE id = NEW.product_id;
                RETURN NEW;
            ELSIF TG_OP = 'DELETE' THEN
                UPDATE products
                SET stock_quantity = stock_quantity + OLD.quantity
                WHERE id = OLD.product_id;
                RETURN OLD;
            END IF;
        END;
        $$ LANGUAGE plpgsql;
    """)
    
    # Create trigger: trg_update_product_stock
    op.execute("""
        CREATE TRIGGER trg_update_product_stock
        AFTER INSERT OR UPDATE OR DELETE ON order_items
        FOR EACH ROW EXECUTE FUNCTION fn_update_product_stock();
    """)
    
    # Create function for order total update trigger
    op.execute("""
        CREATE OR REPLACE FUNCTION fn_update_order_total()
        RETURNS TRIGGER AS $$
        BEGIN
            UPDATE orders
            SET total_amount = fn_order_total(COALESCE(NEW.order_id, OLD.order_id))
            WHERE id = COALESCE(NEW.order_id, OLD.order_id);
            RETURN NEW;
        END;
        $$ LANGUAGE plpgsql;
    """)
    
    # Create trigger: trg_update_order_total
    op.execute("""
        CREATE TRIGGER trg_update_order_total
        AFTER INSERT OR UPDATE OR DELETE ON order_items
        FOR EACH ROW EXECUTE FUNCTION fn_update_order_total();
    """)


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS trg_update_order_total ON order_items;")
    op.execute("DROP FUNCTION IF EXISTS fn_update_order_total();")
    op.execute("DROP TRIGGER IF EXISTS trg_update_product_stock ON order_items;")
    op.execute("DROP FUNCTION IF EXISTS fn_update_product_stock();")
    op.execute("DROP FUNCTION IF EXISTS fn_order_total(INT);")
    op.execute("DROP VIEW IF EXISTS v_order_summary;")
