import sqlite3
import bcrypt
import uuid

DB = "users.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Create base users table if not exists
    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE,
        password BLOB
    )
    """)

    # ---- AUTO MIGRATION FOR TOKEN COLUMN ----
    c.execute("PRAGMA table_info(users)")
    columns = [column[1] for column in c.fetchall()]

    if "token" not in columns:
        c.execute("ALTER TABLE users ADD COLUMN token TEXT")

    conn.commit()
    conn.close()


def register_user(email, password):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        c.execute(
            "INSERT INTO users(email,password) VALUES (?,?)",
            (email, hashed)
        )
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()


def login_user(email, password):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("SELECT password FROM users WHERE email=?", (email,))
    data = c.fetchone()

    if data and bcrypt.checkpw(password.encode(), data[0]):
        token = str(uuid.uuid4())
        c.execute(
            "UPDATE users SET token=? WHERE email=?",
            (token, email)
        )
        conn.commit()
        conn.close()
        return token

    conn.close()
    return None


def verify_token(token):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("SELECT email FROM users WHERE token=?", (token,))
    data = c.fetchone()
    conn.close()

    if data:
        return data[0]
    return None


def logout_user(email):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("UPDATE users SET token=NULL WHERE email=?", (email,))
    conn.commit()
    conn.close()