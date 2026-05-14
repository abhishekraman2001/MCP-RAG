# db.py
import sqlite3
import json

DB_PATH = "config.db"

def get_conn():
    return sqlite3.connect(DB_PATH)

def list_sources():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name, type, config_json, enabled, created_at FROM sources")
    rows = cur.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "name": row[1],
            "type": row[2],
            "config": json.loads(row[3]),
            "enabled": bool(row[4]),
            "created_at": row[5]
        })
    return results

def add_source(name, source_type, config):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO sources (name, type, config_json, enabled) VALUES (?, ?, ?, ?)",
        (name, source_type, json.dumps(config), 1)
    )
    conn.commit()
    conn.close()
    return {"status": "success", "message": f"Source '{name}' added"}

def get_source_by_name(name):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, type, config_json, enabled, created_at FROM sources WHERE name = ?",
        (name,)
    )
    row = cur.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "id": row[0],
        "name": row[1],
        "type": row[2],
        "config": json.loads(row[3]),
        "enabled": bool(row[4]),
        "created_at": row[5]
    }