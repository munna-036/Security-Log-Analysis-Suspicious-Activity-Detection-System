import sqlite3

DB_NAME = "security_alert.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alert_id TEXT UNIQUE,
            timestamp TEXT,
            rule TEXT,
            username TEXT,
            source_ip TEXT,
            severity TEXT,
            evidence TEXT,
            status TEXT DEFAULT 'New',
            analyst_note TEXT DEFAULT ''
        )
    """)

    conn.commit()
    conn.close()


def add_incident(
    alert_id,
    timestamp,
    rule,
    username,
    source_ip,
    severity,
    evidence
):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO incidents
        (
            alert_id,
            timestamp,
            rule,
            username,
            source_ip,
            severity,
            evidence
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        alert_id,
        timestamp,
        rule,
        username,
        source_ip,
        severity,
        evidence
    ))

    conn.commit()
    conn.close()


def get_incidents():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM incidents
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def update_incident(alert_id, status, analyst_note):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE incidents
        SET status = ?, analyst_note = ?
        WHERE alert_id = ?
    """, (
        status,
        analyst_note,
        alert_id
    ))

    conn.commit()
    conn.close()
