from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    symptoms = db.Column(db.String(200))
    phone = db.Column(db.String(15))
    status = db.Column(db.String(20), default="Waiting")
