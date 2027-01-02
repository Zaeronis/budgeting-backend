from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from api.extensions import db
from api.models import User

main_bp = Blueprint("main", __name__)

def validate_username(username):
    if not isinstance(username, str) or not username.strip():
        return (False, "Username is required.")
    if len(username) > 30:
        return (False, "Username must not exceed 30 characters.")
    return (True, None)

def validate_email(email):
    if not isinstance(email, str) or not email.strip():
        return (False, "Email is required.")
    if len(email) > 255:
        return (False, "Email must not exceed 255 characters.")
    if "@" not in email:
        return (False, "Invalid email address.")
    return (True, None)

def validate_password(password):
    special_chars = "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~"
    if not isinstance(password, str) or not password.strip():
        return (False, "Password is required.")
    if len(password) < 8:
        return (False, "Password must be at least 8 characters long.")
    if not any(ch.isalpha() for ch in password):
        return (False, "Password must contain at least one letter.")
    if not any(ch.isdigit() for ch in password):
        return (False, "Password must contain at least one number.")
    if not any(ch in special_chars for ch in password):
        return (False, "Password must contain at least one special character.")
    return (True, None)

@main_bp.route("/")
def main_bp_home():
    return "This is the main home page; TESTING"

@main_bp.post("/account/register")
def account_register():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
                "ERROR": "VALIDATION_ERROR",
                "MESSAGE": "Request body must be valid JSON."
            }), 400

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    ok, msg = validate_username(username)
    if not ok:
        return jsonify({
                "ERROR": "VALIDATION_ERROR",
                "MESSAGE": f"{msg}"
            }), 400
    ok, msg = validate_email(email)
    if not ok:
        return jsonify({
                "ERROR": "VALIDATION_ERROR",
                "MESSAGE": f"{msg}"
            }), 400
    ok, msg = validate_password(password)
    if not ok:
        return jsonify({
                "ERROR": "VALIDATION_ERROR",
                "MESSAGE": f"{msg}"
            }), 400
    existing = User.query.filter_by(email=email).first()
    if existing is not None:
        return jsonify({
                "ERROR": "DUPLICATE_EMAIL",
                "MESSAGE": "Email is already in use."
            }), 409

    password_hash = generate_password_hash(password)

    user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )

    db.session.add(user)
    db.session.commit()

    return jsonify({
            "id": user.id,
            "username": user.username,
            "email": user.email
        }), 201

@main_bp.post("/account/login")
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
                "ERROR": "VALIDATION_ERROR",
                "MESSAGE": "Request body must be valid JSON."
            }), 400

    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()
    if user is None or not check_password_hash(user.password_hash, password):
        return jsonify({
                "ERROR": "INVALID_CREDENTIALS",
                "MESSAGE": "Email/Password is incorrect."
            }), 401
    else:
        return jsonify({
                "LOGIN": "Login successful."
            }), 200

@main_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"Status": "Live", "Message": "API is online."}), 200
