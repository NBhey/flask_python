from flask import Blueprint, jsonify

users_bp = Blueprint("users", __name__, url_prefix="/users")

@users_bp.route("/<int:user_id>", methods=["POST"])
def get_user(user_id):
    return jsonify({"user_id": user_id, "name":"Vasya"})