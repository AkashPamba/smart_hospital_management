from extensions import db

class Hospital(db.Model):
    __tablename__ = "hospitals"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.String(300))
    city = db.Column(db.String(100), nullable=False)

    doctors = db.Column(db.Integer, default=0)
    verified = db.Column(db.Boolean, default=False)
    trust_score = db.Column(db.Integer, default=0)

    beds = db.relationship("Bed", backref="hospital", lazy=True)
