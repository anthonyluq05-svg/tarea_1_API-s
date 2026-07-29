from app.database.connection import get_db
def get_all_users():
    connection = get_db()

    users = connection.execute(
        "SELECT * FROM users"
    ).fetchall()

    connection.close()

    return users

def get_user_by_id(user_id):
    connection = get_db()

    user = connection.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()

    connection.close()

    return user

def search_users_by_given_name(given_name):
    connection = get_db()

    users = connection.execute(
        """
        SELECT *
        FROM users
        WHERE given_name LIKE ?
        """,
        (f"%{given_name}%",),
    ).fetchall()

    connection.close()

    return users

def insert_user(
    dni,
    given_name,
    family_name,
    email,
    phone_number,
    address,
):
    connection = get_db()

    connection.execute(
        """
        INSERT INTO users
        (
            dni,
            given_name,
            family_name,
            email,
            phone_number,
            address
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
        """,
        (
            dni,
            given_name,
            family_name,
            email,
            phone_number,
            address,
        ),
    )

    connection.commit()

    connection.close()

def update_user(
    user_id,
    dni,
    given_name,
    family_name,
    email,
    phone_number,
    address,
):
    connection = get_db()

    connection.execute(
        """
        UPDATE users
        SET
            dni = ?,
            given_name = ?,
            family_name = ?,
            email = ?,
            phone_number = ?,
            address = ?
        WHERE id = ?
        """,
        (
            dni,
            given_name,
            family_name,
            email,
            phone_number,
            address,
            user_id,
        ),
    )

    connection.commit()

    connection.close()

def delete_user(user_id):
    connection = get_db()

    connection.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,),
    )

    connection.commit()

    connection.close()
    