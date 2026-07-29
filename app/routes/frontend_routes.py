from flask import Blueprint, render_template

from app.repositories.user_repository import get_all_users


frontend_bp = Blueprint(
    "frontend",
    __name__
)


@frontend_bp.route("/users/table")
def users_table():

    users = get_all_users()

    return render_template(
        "users/table.html",
        users=users
    )