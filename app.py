# app.py
from flask import Flask, jsonify, request, abort
from markupsafe import escape
import db

app = Flask(__name__)

@app.errorhandler(400)
def bad_request(e):
    return jsonify({"error": "Bad Request", "message": str(e)}), 400

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not Found", "message": str(e)}), 404

@app.errorhandler(409)
def conflict(e):
    return jsonify({"error": "Conflict", "message": str(e)}), 409

@app.route("/")
def main():
    return jsonify({"mensaje": "API REST con Flask"})

# GET /users -> lista de usuarios
@app.route("/users", methods=["GET"])
def users_get():
    users = db.get_all_users()
    return jsonify(users), 200

# GET /users/<id> -> usuario por id
@app.route("/users/<int:user_id>", methods=["GET"])
def user_get(user_id):
    user = db.get_user_by_id(user_id)
    if not user:
        abort(404, description=f"Usuario {user_id} no encontrado")
    return jsonify(user), 200

# POST /users -> crear usuario
@app.route("/users", methods=["POST"])
def user_post():
    if not request.is_json:
        abort(400, description="Se requiere JSON")
    data = request.get_json()
    if not data.get("username") or not data.get("email"):
        abort(400, description="Falta 'username' o 'email'")
    try:
        user = db.create_user(data)
    except Exception as e:
        # Asumimos posible conflicto por UNIQUE constraint
        abort(409, description=str(e))
    return jsonify(user), 201

# PUT /users/<id> -> actualizar
@app.route("/users/<int:user_id>", methods=["PUT"])
def user_put(user_id):
    if not request.is_json:
        abort(400, description="Se requiere JSON")
    data = request.get_json()
    user = db.update_user(user_id, data)
    if not user:
        abort(404, description=f"Usuario {user_id} no encontrado o sin cambios")
    return jsonify(user), 200

# DELETE /users/<id>
@app.route("/users/<int:user_id>", methods=["DELETE"])
def user_delete(user_id):
    deleted = db.delete_user(user_id)
    if not deleted:
        abort(404, description=f"Usuario {user_id} no encontrado")
    return jsonify({"message": f"Usuario {user_id} eliminado"}), 200

if __name__ == "__main__":
    app.run(debug=True)
