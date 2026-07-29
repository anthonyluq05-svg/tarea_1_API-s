from flask import Blueprint, jsonify, request

from app.repositories.user_repository import (
    get_all_users,
    get_user_by_id
)


api_users_bp = Blueprint(
    "api_users",
    __name__
)


# ==========================
# GET /api/users
# Obtener todos los usuarios
# ==========================

@api_users_bp.route("/api/users", methods=["GET"])
def api_get_users():

    users = get_all_users()

    users_list = []

    for user in users:
        users_list.append(dict(user))


    return jsonify(users_list)



# ==========================
# GET /api/users/<id>
# Obtener usuario por ID
# ==========================

@api_users_bp.route("/api/users/<int:id>", methods=["GET"])
def api_get_user(id):

    user = get_user_by_id(id)


    if user is None:
        return jsonify({
            "message": "Usuario no encontrado"
        }), 404


    return jsonify(dict(user))



# ==========================
# GET /api/users/search?given_name=Juan
# Buscar por nombre
# ==========================

@api_users_bp.route("/api/users/search", methods=["GET"])
def api_search_users():

    name = request.args.get("given_name")


    users = get_all_users()


    result = []

    for user in users:

        if name.lower() in user["given_name"].lower():

            result.append(dict(user))


    return jsonify(result)