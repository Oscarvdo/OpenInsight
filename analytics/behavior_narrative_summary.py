from analytics.behavior_narrative_engine import (
    build_behavior_narrative
)


def get_behavior_narrative_summary(
    behavioral_trajectory_summary,
    behavioral_drift_summary,
    transition_summary,
    event_prediction_pattern_summary
):
    """
    Builds the high-level explainable behavioral narrative summary.
    """

    narrative = build_behavior_narrative(
        behavioral_trajectory_summary=behavioral_trajectory_summary,
        behavioral_drift_summary=behavioral_drift_summary,
        transition_summary=transition_summary,
        event_prediction_pattern_summary=event_prediction_pattern_summary
    )

    return narrative