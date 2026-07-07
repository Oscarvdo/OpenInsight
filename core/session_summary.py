import sqlite3

DB_NAME = "fatigue_events.db"


def get_engine_event_summary(engine_type):
    """
    Build event summary for a specific inference engine.

    This supports comparative architecture:
    - Threshold Engine
    - Behavioral Inference AI Engine
    """

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM events
        WHERE engine_type = ?
        ORDER BY id DESC
    """, (engine_type,))

    events = [dict(row) for row in cursor.fetchall()]

    conn.close()

    total_events = len(events)

    fatigue_events = sum(
        1 for event in events
        if event["event_type"] == "FATIGUE ALERT"
    )

    distraction_events = sum(
        1 for event in events
        if event["event_type"] == "DISTRACTION ALERT"
    )

    yawn_events = sum(
        1 for event in events
        if event["event_type"] == "YAWN ALERT"
    )

    no_face_events = sum(
        1 for event in events
        if event["event_type"] == "NO FACE ALERT"
    )

    risk_scores = [
        event["risk_score"]
        for event in events
        if event["risk_score"] is not None
    ]

    peak_risk = max(risk_scores) if risk_scores else 0.0

    average_risk = (
        sum(risk_scores) / len(risk_scores)
        if risk_scores else 0.0
    )

    latest_event = events[0] if events else None

    behavior_counts = {
        "FATIGUE ALERT": fatigue_events,
        "DISTRACTION ALERT": distraction_events,
        "YAWN ALERT": yawn_events,
        "NO FACE ALERT": no_face_events
    }

    dominant_behavior = max(
        behavior_counts,
        key=behavior_counts.get
    ) if total_events > 0 else "NONE"

    return {
        "engine_type": engine_type,
        "total_events": total_events,
        "fatigue_events": fatigue_events,
        "distraction_events": distraction_events,
        "yawn_events": yawn_events,
        "no_face_events": no_face_events,
        "peak_risk": peak_risk,
        "average_risk": average_risk,
        "latest_event": latest_event,
        "dominant_behavior": dominant_behavior
    }


def get_dual_engine_summary():
    """
    Build summaries for both experimental engines.

    The AI engine may return empty results until implemented.
    """

    threshold_summary = get_engine_event_summary(
        "THRESHOLD_BASELINE"
    )

    behavioral_ai_summary = get_engine_event_summary(
        "BEHAVIORAL_INFERENCE_AI"
    )

    return {
        "threshold": threshold_summary,
        "behavioral_ai": behavioral_ai_summary
    }