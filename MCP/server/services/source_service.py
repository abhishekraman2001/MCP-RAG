import json
from server.services.sqlite_service import get_connection


def add_source(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sources (name, type, config_json)
        VALUES (?, ?, ?)
    """, (data["name"], data["type"], json.dumps(data["config"])))

    conn.commit()
    source_id = cursor.lastrowid
    conn.close()

    return source_id


def list_sources():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, type, status, last_tested_at, created_at
        FROM sources
        ORDER BY id
    """)
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def get_source(source_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sources WHERE id=?", (source_id,))
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else None


def update_status(source_id, status, tested_at):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE sources
            SET status = ?, last_tested_at = ?
            WHERE id = ?
            """,
            (status, tested_at, source_id)
        )
        conn.commit()
    finally:
        conn.close()

def get_source_by_id(source_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM sources WHERE id = ?", (source_id,))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()