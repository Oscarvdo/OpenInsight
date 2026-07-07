from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)


def build_behavioral_transitions():
    """
    Build behavioral transition counts from
    the ordered SOM trajectory.

    Example:
        NORMAL -> DISTRACTION
        DISTRACTION -> FATIGUE
    """

    trajectory = build_behavioral_trajectory()

    if len(trajectory) < 2:
        return []

    transition_counts = {}

    for index in range(1, len(trajectory)):

        previous_state = trajectory[index - 1]["label"]

        current_state = trajectory[index]["label"]

        transition_key = (
            previous_state,
            current_state
        )

        transition_counts[transition_key] = (
            transition_counts.get(
                transition_key,
                0
            ) + 1
        )

    transitions = []

    for (from_state, to_state), count in transition_counts.items():

        transitions.append({
            "from_state": from_state,
            "to_state": to_state,
            "transition": f"{from_state} → {to_state}",
            "count": count
        })

    transitions.sort(
        key=lambda item: item["count"],
        reverse=True
    )

    return transitions


def get_transition_summary():
    """
    Summarize transition behavior.
    """

    transitions = build_behavioral_transitions()

    total_transitions = sum(
        item["count"]
        for item in transitions
    )

    if not transitions:
        return {
            "total_transitions": 0,
            "dominant_transition": "N/A",
            "dominant_count": 0
        }

    dominant = transitions[0]

    return {
        "total_transitions": total_transitions,
        "dominant_transition": dominant["transition"],
        "dominant_count": dominant["count"]
    }