import sqlite3
import time

def connect():
    conn = sqlite3.connect("app.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_user(conn, user_id):
    cur = conn.cursor()
    cur.execute("SELECT id, username, password FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()


def create_user(conn, username, password):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
    # BUG: missing commit
    return cur.lastrowid


def delete_user(conn, user_id):
    conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    # BUG: missing commit again


def update_user_password(conn, user_id, new_password):
    conn.execute(
        "UPDATE users SET password = ? WHERE id = ?",
        (new_password, user_id)
    )


def log_db_event(event):
    # duplicated logging pattern (useful for AI detection)
    print("[DB EVENT]", event)
    print("[DB EVENT]", event)


def slow_query_simulation():
    time.sleep(0.1)
    return "done"