from flask import Blueprint, request, jsonify
from services.users_service import get_all_users, get_user_by_id, add_user, update_user, delete_user

users_bp = Blueprint("users", __name__)

@users_bp.route("/", methods=["GET"])
def list_users():
    """
    Get all users or filter by user ID
    ---
    query:
      id: integer, optional, filter by user ID
    responses:
      200:
        description: Returns a list of users or a single user
      400:
        description: ID must be an integer
      404:
        description: User not found
    """
    user_id = request.args.get("id")
    if user_id:
        try:
            user_id = int(user_id)
        except ValueError:
            return jsonify({"error": "ID must be an integer"}), 400
        user = get_user_by_id(user_id)
        if user:
            return jsonify(user)
        return jsonify({"error": "User not found"}), 404
    return jsonify(get_all_users())

@users_bp.route("/", methods=["POST"])
def create_user():
    """
    Create a new user
    ---
    body:
      name: string, required
      email: string, required
    responses:
      201:
        description: User created
      400:
        description: Name and email required
    """
    data = request.json
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email required"}), 400
    user = add_user(data)
    return jsonify(user), 201

@users_bp.route("/<int:user_id>", methods=["PUT"])
def edit_user(user_id):
    """
    Update an existing user
    ---
    path:
      user_id: integer, required
    body:
      name: string, optional
      email: string, optional
    responses:
      200:
        description: User updated successfully
      404:
        description: User not found
    """
    data = request.json
    user = update_user(user_id, data)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@users_bp.route("/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):
    """
    Delete a user
    ---
    path:
      user_id: integer, required
    responses:
      200:
        description: User deleted successfully
      404:
        description: User not found
    """
    success = delete_user(user_id)
    if success:
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404