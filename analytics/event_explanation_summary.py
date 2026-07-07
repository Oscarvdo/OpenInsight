from analytics.event_explanation_engine import (
    explain_event
)

from storage.database import (
    get_filtered_events
)


def get_event_explanation_summary(limit=10):
    """
    Builds explainable AI summaries for recent detected events.
    """

    events = get_filtered_events()

    if not events:
        return {
            "available": False,
            "message": "No events available for explanation.",
            "explanations": []
        }

    recent_events = events[:limit]

    explanations = []

    for event in recent_events:

        explanation = explain_event(
            event
        )

        explanations.append(
            explanation
        )

    return {
        "available": True,
        "total_explained_events": len(
            explanations
        ),
        "explanations": explanations
    }