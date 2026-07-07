def build_behavior_narrative(
    behavioral_trajectory_summary,
    behavioral_drift_summary,
    transition_summary,
    event_prediction_pattern_summary
):
    """
    Builds a natural-language explanation of operator behavior
    using trajectory, drift, transitions, and predictive patterns.
    """

    narrative_parts = []

    total_points = behavioral_trajectory_summary.get(
        "total_points",
        0
    )

    unique_nodes = behavioral_trajectory_summary.get(
        "unique_nodes",
        0
    )

    transitions = behavioral_trajectory_summary.get(
        "transitions",
        0
    )

    drift_distance = behavioral_drift_summary.get(
        "drift_distance",
        0
    )

    dominant_transition = transition_summary.get(
        "most_frequent_transition",
        None
    )

    dominant_pattern = event_prediction_pattern_summary.get(
        "dominant_pattern",
        None
    )

    if total_points > 0:
        narrative_parts.append(
            f"The operator generated {total_points} behavioral samples "
            f"across {unique_nodes} SOM regions."
        )

    if transitions > 0:
        narrative_parts.append(
            f"The system observed {transitions} behavioral transitions "
            f"during the monitored session."
        )

    if drift_distance > 0:
        narrative_parts.append(
            f"Behavioral drift distance was {round(drift_distance, 2)}, "
            f"indicating movement across the SOM behavioral space."
        )

    if dominant_transition:
        narrative_parts.append(
            f"The most frequent transition was {dominant_transition}, "
            f"suggesting a recurring behavioral movement pattern."
        )

    if dominant_pattern:
        narrative_parts.append(
            f"The dominant pre-event pattern was {dominant_pattern}, "
            f"which may indicate a behavioral pathway preceding risk events."
        )

    if not narrative_parts:
        narrative_parts.append(
            "Not enough behavioral data is available to generate a narrative explanation."
        )

    return {
        "available": True,
        "narrative": " ".join(narrative_parts)
    }