from flask import Blueprint

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def main_bp_home():
    return "This is the main home page; TESTING"

@main_bp.route("/testing")
def main_test():
    return "THIS IS A TEST"
