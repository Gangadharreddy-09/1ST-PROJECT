from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection


def register_user(name, email, password):
    connection = get_db_connection()

    try:
        password_hash = generate_password_hash(password)

        connection.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (name, email.lower(), password_hash)
        )

        connection.commit()
        return True, "Registration successful."

    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            return False, "This email is already registered."
        raise

    finally:
        connection.close()


def verify_user(email, password):
    connection = get_db_connection()

    try:
        user = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (email.lower(),)
        ).fetchone()

        if user and check_password_hash(
            user["password_hash"], password
        ):
            return user

        return None

    finally:
        connection.close()