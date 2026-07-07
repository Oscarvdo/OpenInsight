import sqlite3
from datetime import datetime

DB_NAME = "fatigue_events.db"


def init_risk_history_table():
    """
    Create risk history table.

    Stores temporal behavioral telemetry
    during monitoring sessions.
    """

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS risk_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT NOT NULL,

            session_id TEXT,

            operator_id TEXT,

            engine_type TEXT,

            risk_score REAL,

            risk_level TEXT,

            fatigue_state TEXT,

            distraction_state TEXT,

            yawn_state TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_risk_history(
    session_id,
    operator_id,
    engine_type,
    risk_score,
    risk_level,
    fatigue_state,
    distraction_state,
    yawn_state
):
    """
    Save temporal risk telemetry.
    """

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO risk_history (

            timestamp,

            session_id,

            operator_id,

            engine_type,

            risk_score,

            risk_level,

            fatigue_state,

            distraction_state,

            yawn_state

        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        session_id,

        operator_id,

        engine_type,

        risk_score,

        risk_level,

        fatigue_state,

        distraction_state,

        yawn_state
    ))

    conn.commit()
    conn.close()


def get_risk_history(session_id=None):
    """
    Return temporal risk history ordered by time.

    If session_id is provided, only records
    for that session are returned.
    """

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    query = "SELECT * FROM risk_history WHERE 1=1"
    params = []

    if session_id:
        query += " AND session_id = ?"
        params.append(session_id)

    query += " ORDER BY id ASC"

    cursor.execute(query, params)

    history = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return history