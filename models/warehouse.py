from extensions import db

class Warehouse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'))