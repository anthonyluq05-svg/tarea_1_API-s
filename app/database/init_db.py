from app.database.connection import get_db


def init_database():

    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            dni TEXT NOT NULL,

            given_name TEXT NOT NULL,

            family_name TEXT NOT NULL,

            email TEXT NOT NULL,

            phone_number TEXT NOT NULL,

            address TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    connection.commit()

    connection.close()


if __name__ == "__main__":
    init_database()