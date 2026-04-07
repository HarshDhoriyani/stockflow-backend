from flask import Blueprint, jsonify
from datetime import datetime, timedelta
from sqlalchemy import func
from extensions import db
from models import Product, Inventory, Warehouse, Company, Sale, Supplier, SupplierProduct

alert_bp = Blueprint('alerts', __name__)

@alert_bp.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    last_30_days = datetime.utcnow() - timedelta(days=30)

    results = db.session.query(
        Product.id,
        Product.name,
        Product.sku,
        Product.low_stock_threshold,
        Inventory.quantity,
        Warehouse.id,
        Warehouse.name,
        Supplier.id,
        Supplier.name,
        Supplier.contact_email,
        func.coalesce(func.sum(Sale.quantity), 0)
    ).join(Inventory, Product.id == Inventory.product_id)\
     .join(Warehouse, Inventory.warehouse_id == Warehouse.id)\
     .join(Company, Warehouse.company_id == Company.id)\
     .outerjoin(Sale, (Sale.product_id == Product.id) &
                       (Sale.warehouse_id == Warehouse.id) &
                       (Sale.created_at >= last_30_days))\
     .outerjoin(SupplierProduct, SupplierProduct.product_id == Product.id)\
     .outerjoin(Supplier, Supplier.id == SupplierProduct.supplier_id)\
     .filter(Company.id == company_id)\
     .group_by(Product.id, Warehouse.id, Supplier.id)\
     .all()

    alerts = []

    for row in results:
        total_sales = row[10]

        if total_sales == 0:
            continue

        threshold = row[3] or 0
        stock = row[4] or 0

        if stock >= threshold:
            continue

        avg_sales = total_sales / 30
        days = None if avg_sales == 0 else round(stock / avg_sales)

        alerts.append({
            "product_id": row[0],
            "product_name": row[1],
            "sku": row[2],
            "warehouse_id": row[5],
            "warehouse_name": row[6],
            "current_stock": stock,
            "threshold": threshold,
            "days_until_stockout": days,
            "supplier": {
                "id": row[7],
                "name": row[8],
                "contact_email": row[9]
            } if row[7] else None
        })

    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    })