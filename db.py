# db.py
import sqlite3
from typing import Optional, Dict, Any, List

DB_PATH = "myDB.db"

def _get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_all_users() -> List[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def create_user(data: Dict[str, Any]) -> Dict[str, Any]:
    # data debe contener username y email
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, email, full_name) VALUES (?, ?, ?)",
        (data.get("username"), data.get("email"), data.get("full_name"))
    )
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return get_user_by_id(user_id)

def update_user(user_id: int, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    # actualizamos solo campos posibles
    cur.execute("""
        UPDATE users
        SET username = COALESCE(?, username),
            email = COALESCE(?, email),
            full_name = COALESCE(?, full_name)
        WHERE id = ?
    """, (data.get("username"), data.get("email"), data.get("full_name"), user_id))
    conn.commit()
    changed = cur.rowcount
    conn.close()
    return get_user_by_id(user_id) if changed else None

def delete_user(user_id: int) -> bool:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted
