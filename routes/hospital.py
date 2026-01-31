from flask import Blueprint, request, jsonify
from models.hospital import Hospital
from models.bed import Bed
from extensions import db

hospital_bp = Blueprint("hospital", __name__, url_prefix="/hospital")


# -------------------------------
# CREATE HOSPITAL PROFILE
# -------------------------------
@hospital_bp.route("/create", methods=["POST"])
def create_hospital():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid data"}), 400

    hospital = Hospital(
        name=data["name"],
        address=data["address"],
        city=data["city"],
        doctors=data["doctors"]
    )

    db.session.add(hospital)
    db.session.commit()

    return jsonify({
        "message": "Hospital profile created",
        "hospital_id": hospital.id
    }), 201


# -------------------------------
# ADD / UPDATE BED DETAILS
# -------------------------------
@hospital_bp.route("/add-beds", methods=["POST"])
def add_beds():
    data = request.get_json()

    if "hospital_id" not in data:
        return jsonify({"error": "hospital_id is required"}), 400

    hospital = Hospital.query.get(data["hospital_id"])
    if not hospital:
        return jsonify({"error": "Hospital not found"}), 404

    # Remove old beds (overwrite)
    Bed.query.filter_by(hospital_id=hospital.id).delete()

    for bed in data["beds"]:
        db.session.add(Bed(
            hospital_id=hospital.id,
            bed_type=bed["type"],
            total=bed["total"],
            available=bed["available"]
        ))

    db.session.commit()
    return jsonify({"message": "Beds updated successfully"})


# -------------------------------
# LIST HOSPITALS (PATIENT)
# -------------------------------
@hospital_bp.route("/list", methods=["GET"])
def list_hospitals():
    city = request.args.get("city")

    if city:
        hospitals = Hospital.query.filter(
            Hospital.city.ilike(f"%{city}%")
        ).all()
    else:
        hospitals = Hospital.query.all()

    result = []
    for h in hospitals:
        result.append({
            "id": h.id,
            "name": h.name,
            "city": h.city,
            "doctors": h.doctors,
            "verified": h.verified
        })

    return jsonify(result), 200



# -------------------------------
# HOSPITAL DETAILS + BEDS
# -------------------------------
@hospital_bp.route("/details/<int:hospital_id>", methods=["GET"])
def hospital_details(hospital_id):
    hospital = Hospital.query.get(hospital_id)
    if not hospital:
        return jsonify({"error": "Hospital not found"}), 404

    beds = Bed.query.filter_by(hospital_id=hospital.id).all()

    return jsonify({
        "id": hospital.id,
        "name": hospital.name,
        "address": hospital.address,
        "city": hospital.city,
        "doctors": hospital.doctors,
        "beds": [
            {
                "type": b.bed_type,
                "total": b.total,
                "available": b.available
            } for b in beds
        ]
    })
@hospital_bp.route("/my-dashboard/<int:hospital_id>")
def my_dashboard(hospital_id):
    hospital = Hospital.query.get(hospital_id)

    if not hospital:
        return jsonify({"error": "Hospital not found"}), 404

    beds = Bed.query.filter_by(hospital_id=hospital_id).all()

    bed_list = []
    for b in beds:
        bed_list.append({
            "type": b.bed_type,
            "total": b.total,
            "available": b.available
        })

    return jsonify({
        "name": hospital.name,
        "city": hospital.city,
        "doctors": hospital.doctors,
        "beds": bed_list
    })
