from flask import Blueprint, jsonify

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def main_bp_home():
    return "This is the main home page; TESTING"

@main_bp.route("/testing")
def main_test():
    return "THIS IS A TEST"

@main_bp.route("/another-test")
def second_test():
    return "THIS IS A TEST"

@main_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"Status": "Live", "Message": "API is online."}), 200
