from collections import Counter

from analytics.event_prediction_analytics import (
    build_event_prediction_windows
)


def get_most_common_pattern_for_event(
    event_label
):
    """
    Find the most common pre-event behavioral code path
    for a specific event label.
    """

    windows = build_event_prediction_windows()

    event_windows = [
        window
        for window in windows
        if window["event_label"] == event_label
    ]

    if not event_windows:
        return {
            "event_label": event_label,
            "count": 0,
            "pattern": "N/A"
        }

    patterns = [
        window["previous_codes"]
        for window in event_windows
    ]

    counter = Counter(
        patterns
    )

    pattern, count = counter.most_common(1)[0]

    return {
        "event_label": event_label,
        "count": count,
        "pattern": pattern
    }


def get_event_prediction_patterns():
    """
    Summarize most common pre-event behavior patterns
    for each risk-related event type.
    """

    event_labels = [
        "FATIGUE",
        "HIGH_RISK",
        "DISTRACTION",
        "YAWN"
    ]

    patterns = []

    for label in event_labels:

        patterns.append(
            get_most_common_pattern_for_event(
                label
            )
        )

    return patterns


def get_event_prediction_pattern_summary():
    """
    High-level summary across all predictive windows.
    """

    windows = build_event_prediction_windows()

    if not windows:
        return {
            "total_windows": 0,
            "unique_patterns": 0,
            "dominant_pattern": "N/A",
            "dominant_count": 0
        }

    patterns = [
        window["previous_codes"]
        for window in windows
    ]

    counter = Counter(
        patterns
    )

    dominant_pattern, dominant_count = (
        counter.most_common(1)[0]
    )

    return {
        "total_windows": len(windows),
        "unique_patterns": len(counter),
        "dominant_pattern": dominant_pattern,
        "dominant_count": dominant_count
    }