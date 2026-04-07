from flask import Flask
from config import Config
from extensions import db

# Import models
from models import *

# Import routes
from routes.product_routes import product_bp
from routes.alert_routes import alert_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(product_bp)
    app.register_blueprint(alert_bp)

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

@app.route('/')
def home():
    return {"message": "StockFlow API Running 🚀"}