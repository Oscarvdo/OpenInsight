import sqlite3
from datetime import datetime

DB_NAME = "fatigue_events.db"


def init_db():
    """
    Create events table if it does not exist.
    """

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT NOT NULL,

            session_id TEXT,

            operator_id TEXT,

            operator_name TEXT,

            machine_id TEXT,

            engine_type TEXT,

            event_type TEXT NOT NULL,

            start_time REAL,

            end_time REAL,

            duration REAL,

            ear REAL,

            closed_duration REAL,

            risk_score REAL,

            risk_level TEXT,

            peak_risk_score REAL,

            video_file TEXT,

            snapshot_file TEXT,

            explanation TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_event(
    session_id,
    operator_id,
    operator_name,
    machine_id,
    engine_type,
    event_type,
    ear,
    closed_duration,
    risk_score,
    risk_level,
    video_file=None,
    snapshot_file=None,
    start_time=None,
    end_time=None,
    duration=None,
    peak_risk_score=None,
    explanation=None
):
    """
    Save monitoring event into SQLite database.
    """

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO events (

            timestamp,

            session_id,

            operator_id,

            operator_name,

            machine_id,

            engine_type,

            event_type,

            start_time,

            end_time,

            duration,

            ear,

            closed_duration,

            risk_score,

            risk_level,

            peak_risk_score,

            video_file,

            snapshot_file,

            explanation

        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        session_id,

        operator_id,

        operator_name,

        machine_id,

        engine_type,

        event_type,

        start_time,

        end_time,

        duration,

        ear,

        closed_duration,

        risk_score,

        risk_level,

        peak_risk_score,

        video_file,

        snapshot_file,

        explanation
    ))

    conn.commit()
    conn.close()


def get_events():
    """
    Return all saved events ordered by newest first.
    """

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM events
        ORDER BY id DESC
    """)

    events = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return events


def get_filtered_events(event_type=None, start_date=None, end_date=None):
    """
    Return filtered events ordered by newest first.
    """

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    query = "SELECT * FROM events WHERE 1=1"
    params = []

    if event_type:
        query += " AND event_type = ?"
        params.append(event_type)

    if start_date:
        query += " AND DATE(timestamp) >= DATE(?)"
        params.append(start_date)

    if end_date:
        query += " AND DATE(timestamp) <= DATE(?)"
        params.append(end_date)

    query += " ORDER BY id DESC"

    cursor.execute(query, params)

    events = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return events