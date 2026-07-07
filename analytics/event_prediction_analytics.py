from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)


RISK_LABELS = [
    "HIGH_RISK",
    "FATIGUE",
    "DISTRACTION",
    "YAWN"
]


def is_risk_event(label):
    """
    Determine whether a trajectory label represents
    a risk-related behavioral event.
    """

    return label in RISK_LABELS


def build_event_prediction_windows(window_size=3):
    """
    Build pre-event behavioral windows.

    For each risk event in the trajectory, this function
    extracts the previous N states leading up to the event.

    This is the first step toward event prediction.
    """

    trajectory = build_behavioral_trajectory()

    if len(trajectory) <= window_size:
        return []

    windows = []

    for index, item in enumerate(trajectory):

        label = item.get(
            "label",
            "UNLABELED"
        )

        if not is_risk_event(label):
            continue

        start_index = max(
            0,
            index - window_size
        )

        previous_states = trajectory[
            start_index:index
        ]

        if not previous_states:
            continue

        windows.append({
            "event_timestamp": item["timestamp_text"],
            "event_label": label,
            "event_node": item["node"],
            "previous_path": " → ".join(
                state["node"]
                for state in previous_states
            ),
            "previous_labels": " → ".join(
                state["label"]
                for state in previous_states
            ),
            "previous_codes": " → ".join(
                state["code"]
                for state in previous_states
            ),
            "window_size": len(previous_states)
        })

    return windows


def get_event_prediction_summary():
    """
    Summarize potential predictive behavioral patterns.
    """

    windows = build_event_prediction_windows()

    if not windows:
        return {
            "prediction_windows": 0,
            "most_recent_event": "N/A",
            "most_recent_path": "N/A"
        }

    most_recent = windows[-1]

    return {
        "prediction_windows": len(windows),
        "most_recent_event": most_recent["event_label"],
        "most_recent_path": most_recent["previous_codes"]
    }