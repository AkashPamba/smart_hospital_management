from flask import Blueprint, request, jsonify
from models.bed import Bed
from extensions import db

booking_bp = Blueprint("booking", __name__, url_prefix="/booking")

@booking_bp.route("/beds/<int:hospital_id>", methods=["GET"])
def get_beds(hospital_id):
    beds = Bed.query.filter_by(hospital_id=hospital_id).all()

    result = []
    for b in beds:
        result.append({
            "bed_type": b.bed_type,
            "total": b.total_beds,
            "available": b.available_beds
        })

    return jsonify(result), 200


@booking_bp.route("/book", methods=["POST"])
def book_bed():
    data = request.get_json()

    hospital_id = int(data.get("hospital_id"))
    bed_type = data.get("bed_type")

    bed = Bed.query.filter_by(
        hospital_id=hospital_id,
        bed_type=bed_type
    ).first()

    if not bed or bed.available_beds <= 0:
        return jsonify({"error": "No beds available"}), 400

    bed.available_beds -= 1
    db.session.commit()

    return jsonify({
        "message": "Booking successful",
        "remaining_beds": bed.available_beds
    }), 200
