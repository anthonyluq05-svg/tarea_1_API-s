from flask import Blueprint, render_template, request, redirect, url_for

from app.repositories.user_repository import (
    get_all_users,
    get_user_by_id,
    insert_user,
    update_user,
    delete_user,
)


users_bp = Blueprint(
    "users",
    __name__
)


# ==========================
# LISTAR USUARIOS
# GET /users
# ==========================

@users_bp.route("/users")
def list_users():

    users = get_all_users()

    return render_template(
        "users/index.html",
        users=users
    )


# ==========================
# CREAR USUARIO - FORMULARIO
# GET /users/new
# ==========================

@users_bp.route("/users/new")
def create_user_form():

    return render_template(
        "users/create.html"
    )


# ==========================
# CREAR USUARIO
# POST /users
# ==========================

@users_bp.route("/users", methods=["POST"])
def create_user():

    dni = request.form["dni"]
    given_name = request.form["given_name"]
    family_name = request.form["family_name"]
    email = request.form["email"]
    phone_number = request.form["phone_number"]
    address = request.form["address"]


    insert_user(
        dni,
        given_name,
        family_name,
        email,
        phone_number,
        address
    )


    return redirect(
        url_for("users.list_users")
    )



# ==========================
# DETALLE USUARIO
# GET /users/<id>
# ==========================

@users_bp.route("/users/<int:id>")
def user_detail(id):

    user = get_user_by_id(id)


    return render_template(
        "users/detail.html",
        user=user
    )



# ==========================
# FORMULARIO EDITAR
# GET /users/<id>/edit
# ==========================

@users_bp.route("/users/<int:id>/edit")
def edit_user_form(id):

    user = get_user_by_id(id)


    return render_template(
        "users/edit.html",
        user=user
    )



# ==========================
# ACTUALIZAR USUARIO
# POST /users/<id>
# ==========================

@users_bp.route("/users/<int:id>", methods=["POST"])
def edit_user(id):

    dni = request.form["dni"]
    given_name = request.form["given_name"]
    family_name = request.form["family_name"]
    email = request.form["email"]
    phone_number = request.form["phone_number"]
    address = request.form["address"]


    update_user(
        id,
        dni,
        given_name,
        family_name,
        email,
        phone_number,
        address
    )


    return redirect(
        url_for(
            "users.user_detail",
            id=id
        )
    )



# ==========================
# ELIMINAR USUARIO
# POST /users/<id>/delete
# ==========================

@users_bp.route(
    "/users/<int:id>/delete",
    methods=["POST"]
)
def remove_user(id):

    delete_user(id)


    return redirect(
        url_for(
            "users.list_users"
        )
    )

@users_bp.route("/users/api-view")
def api_users_view():

    return render_template(
        "users/api_users.html"
    )