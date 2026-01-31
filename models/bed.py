from extensions import db
from datetime import datetime

class Bed(db.Model):
    __tablename__ = "bed"

    id = db.Column(db.Integer, primary_key=True)
    hospital_id = db.Column(
        db.Integer,
        db.ForeignKey("hospitals.id"),
        nullable=False
    )

    bed_type = db.Column(db.String(50), nullable=False)
    total = db.Column(db.Integer, nullable=False)
    available = db.Column(db.Integer, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
