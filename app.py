from flask import Flask, render_template
from extensions import db, migrate
from flask_jwt_extended import JWTManager
from routes.hospital import hospital_bp


# -------------------
# APP SETUP
# -------------------
app = Flask(__name__)

app.config["SECRET_KEY"] = "secret-key"
app.config["JWT_SECRET_KEY"] = "jwt-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://hospital_user:hospital123@localhost/db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# -------------------
# INIT EXTENSIONS
# -------------------
db.init_app(app)
migrate.init_app(app, db)
jwt = JWTManager(app)

# -------------------
# IMPORT MODELS
# -------------------
from models.user import User
from models.hospital import Hospital
from models.bed import Bed

# -------------------
# IMPORT & REGISTER BLUEPRINTS (ONCE)
# -------------------
from routes.auth import auth_bp
from routes.hospital import hospital_bp
from routes.booking import booking_bp

app.register_blueprint(auth_bp)
app.register_blueprint(hospital_bp)
app.register_blueprint(booking_bp)


# -------------------
# WEB PAGES
# -------------------
@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/hospitals")
def hospitals_page():
    return render_template("hospitals.html")

@app.route("/beds.html")
def beds_page():
    return render_template("beds.html")

@app.route("/book.html")
def book_page():
    return render_template("book.html")
@app.route("/login")
def login_page():
    return render_template("login.html")
@app.route("/hospital/dashboard")
def hospital_dashboard():
    return render_template("hospital_dashboard.html")


@app.route("/register")
def register_page():
    return render_template("register.html")
@app.route("/patient")
def patient_home():
    return render_template("patient_home.html")



# -------------------
# RUN
# -------------------
if __name__ == "__main__":
    app.run(debug=True)
