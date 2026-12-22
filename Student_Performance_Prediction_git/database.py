
import sqlite3
import hashlib
import os

# Always use the database in this project folder
DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "registration.db"
)


def connect_database():
    return sqlite3.connect(DB_PATH)


def create_table():
    connection = connect_database()
    cursor = connection.cursor()

    # Existing registration table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    # New prediction history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            study_hours REAL NOT NULL,
            attendance REAL NOT NULL,
            extracurricular_hours REAL NOT NULL,
            attempts_taken INTEGER NOT NULL,
            result TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES customers(id)
        )
    """)

    connection.commit()
    connection.close()
    print("Database tables are ready!")


def register_customer(full_name, email, phone, password):
    connection = connect_database()
    cursor = connection.cursor()

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    try:
        cursor.execute("""
            INSERT INTO customers
            (full_name, email, phone, password_hash)
            VALUES (?, ?, ?, ?)
        """, (full_name, email, phone, password_hash))

        connection.commit()
        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "This email is already registered!"

    finally:
        connection.close()


def get_registered_students():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, full_name, email
        FROM customers
        ORDER BY full_name
    """)

    students = cursor.fetchall()
    connection.close()

    return students


def save_prediction(
    student_id,
    study_hours,
    attendance,
    extracurricular_hours,
    attempts_taken,
    result,
    confidence
):
    connection = connect_database()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO predictions (
                student_id,
                study_hours,
                attendance,
                extracurricular_hours,
                attempts_taken,
                result,
                confidence
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            study_hours,
            attendance,
            extracurricular_hours,
            attempts_taken,
            result,
            confidence
        ))

        connection.commit()
        return True

    except sqlite3.Error as error:
        print("Could not save prediction:", error)
        return False

    finally:
        connection.close()


if __name__ == "__main__":
    create_table()
