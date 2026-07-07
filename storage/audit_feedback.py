import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path("fatigue_events.db")


def init_audit_feedback_table():
    """
    Creates the human audit feedback table if it does not exist.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS event_reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            review_status TEXT NOT NULL,
            comments TEXT,
            reviewed_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


def save_event_review(
    event_id,
    review_status,
    comments=""
):
    """
    Saves or updates human review feedback for an event.
    """

    init_audit_feedback_table()

    reviewed_at = datetime.now().isoformat(
        timespec="seconds"
    )

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO event_reviews (
            event_id,
            review_status,
            comments,
            reviewed_at
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            event_id,
            review_status,
            comments,
            reviewed_at
        )
    )

    conn.commit()
    conn.close()

    return {
        "event_id": event_id,
        "review_status": review_status,
        "comments": comments,
        "reviewed_at": reviewed_at
    }


def get_event_reviews():
    """
    Returns all human event reviews.
    """

    init_audit_feedback_table()

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            event_id,
            review_status,
            comments,
            reviewed_at
        FROM event_reviews
        ORDER BY reviewed_at DESC
        """
    )

    rows = cursor.fetchall()
    conn.close()

    return [
        dict(row)
        for row in rows
    ]


def get_review_for_event(event_id):
    """
    Returns the most recent review for one event.
    """

    init_audit_feedback_table()

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            event_id,
            review_status,
            comments,
            reviewed_at
        FROM event_reviews
        WHERE event_id = ?
        ORDER BY reviewed_at DESC
        LIMIT 1
        """,
        (
            event_id,
        )
    )

    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    return dict(row)