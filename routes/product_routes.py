from flask import Blueprint, request, jsonify
from decimal import Decimal
from extensions import db
from models import Product, Inventory, Warehouse

product_bp = Blueprint('product', __name__)

@product_bp.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()

    try:
        # Validation
        if not all(k in data for k in ["name", "sku", "price"]):
            return jsonify({"error": "Missing fields"}), 400

        if Product.query.filter_by(sku=data['sku']).first():
            return jsonify({"error": "SKU exists"}), 400

        price = Decimal(str(data['price']))

        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=price
        )

        db.session.add(product)
        db.session.flush()

        warehouse_id = data.get("warehouse_id")
        quantity = data.get("initial_quantity", 0)

        if warehouse_id:
            warehouse = Warehouse.query.get(warehouse_id)
            if not warehouse:
                return jsonify({"error": "Invalid warehouse"}), 400

            inventory = Inventory(
                product_id=product.id,
                warehouse_id=warehouse_id,
                quantity=quantity
            )
            db.session.add(inventory)

        db.session.commit()

        return jsonify({"message": "Created", "product_id": product.id}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Server error"}), 500