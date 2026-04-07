from app import app
from extensions import db
from models import Company, Warehouse, Product, Inventory, Sale, Supplier, SupplierProduct
from datetime import datetime

def seed_data():
    with app.app_context():

        # Clean old data (optional but useful)
        db.drop_all()
        db.create_all()

        # Create Company
        company = Company(name="Demo Company")
        db.session.add(company)
        db.session.commit()

        # Create Warehouse
        warehouse = Warehouse(name="Main Warehouse", company_id=company.id)
        db.session.add(warehouse)
        db.session.commit()

        # Create Product
        product = Product(
            name="Laptop",
            sku="LAP-001",
            price=50000,
            low_stock_threshold=10
        )
        db.session.add(product)
        db.session.commit()

        # Inventory
        inventory = Inventory(
            product_id=product.id,
            warehouse_id=warehouse.id,
            quantity=5  # LOW STOCK
        )
        db.session.add(inventory)
        db.session.commit()

        # Supplier
        supplier = Supplier(
            name="Tech Supplier",
            contact_email="orders@techsupplier.com"
        )
        db.session.add(supplier)
        db.session.commit()

        supplier_product = SupplierProduct(
            supplier_id=supplier.id,
            product_id=product.id
        )
        db.session.add(supplier_product)
        db.session.commit()

        # Sales (for alert logic)
        sale = Sale(
            product_id=product.id,
            warehouse_id=warehouse.id,
            quantity=30,
            created_at=datetime.utcnow()
        )
        db.session.add(sale)
        db.session.commit()

        print("Database seeded successfully!")
        print(f"Company ID: {company.id}")
        print(f"Warehouse ID: {warehouse.id}")
        print(f"Product ID: {product.id}")

if __name__ == "__main__":
    seed_data()