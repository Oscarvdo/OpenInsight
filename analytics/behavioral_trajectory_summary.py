from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)


def get_behavioral_trajectory_summary():
    """
    Generate summary statistics for the current
    behavioral trajectory.

    This summarizes:
    - total trajectory points
    - unique SOM nodes visited
    - first behavioral state
    - last behavioral state
    - number of transitions
    """

    trajectory = build_behavioral_trajectory()

    if not trajectory:
        return {
            "total_points": 0,
            "unique_nodes": 0,
            "first_state": "N/A",
            "last_state": "N/A",
            "transitions": 0
        }

    nodes = [
        item["node"]
        for item in trajectory
    ]

    transitions = 0

    previous_node = None

    for node in nodes:

        if previous_node is not None and node != previous_node:
            transitions += 1

        previous_node = node

    return {
        "total_points": len(trajectory),
        "unique_nodes": len(set(nodes)),
        "first_state": trajectory[0]["label"],
        "last_state": trajectory[-1]["label"],
        "transitions": transitions
    }