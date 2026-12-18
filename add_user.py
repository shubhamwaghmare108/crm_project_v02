# add_user.py

from werkzeug.security import generate_password_hash
from db import get_db
import getpass

def add_user():
    # ---- Take Input ----
    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ").strip()
    role = input("Enter role: ").strip()

    # ---- Hash Password ----
    hashed_password = generate_password_hash(password)

    # ---- Connect DB ----
    db = get_db()
    cursor = db.cursor()

    try:
        # ---- Insert User ----
        cursor.execute("""
            INSERT INTO users (username, password,role)
            VALUES (%s, %s, %s)
        """, (username, hashed_password,role))

        db.commit()
        print("✅ User added successfully!")

    except Exception as e:
        db.rollback()
        print("❌ Error:", e)

    finally:
        db.close()

if __name__ == "__main__":
    add_user()
