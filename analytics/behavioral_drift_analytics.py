import math

from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)


def calculate_node_distance(start_node, end_node):
    """
    Calculate Euclidean distance between two SOM nodes.
    """

    dx = end_node["bmu_x"] - start_node["bmu_x"]
    dy = end_node["bmu_y"] - start_node["bmu_y"]

    return math.sqrt(
        dx ** 2 + dy ** 2
    )


def classify_drift(distance, transitions):
    """
    Classify behavioral drift severity.
    """

    if distance >= 6 or transitions >= 8:
        return "HIGH BEHAVIORAL DRIFT"

    if distance >= 3 or transitions >= 4:
        return "MODERATE BEHAVIORAL DRIFT"

    if distance > 0:
        return "LOW BEHAVIORAL DRIFT"

    return "NO BEHAVIORAL DRIFT"


def get_behavioral_drift_summary():
    """
    Summarize behavioral drift across the SOM trajectory.

    Drift measures how far the behavioral trajectory moved
    from its initial SOM node to its final SOM node.
    """

    trajectory = build_behavioral_trajectory()

    if not trajectory:
        return {
            "start_node": "N/A",
            "end_node": "N/A",
            "distance": 0.0,
            "transitions": 0,
            "drift_level": "N/A"
        }

    start = trajectory[0]
    end = trajectory[-1]

    distance = calculate_node_distance(
        start,
        end
    )

    transitions = 0
    previous_node = None

    for item in trajectory:

        current_node = item["node"]

        if (
            previous_node is not None
            and
            current_node != previous_node
        ):
            transitions += 1

        previous_node = current_node

    drift_level = classify_drift(
        distance,
        transitions
    )

    return {
        "start_node": start["node"],
        "end_node": end["node"],
        "distance": distance,
        "transitions": transitions,
        "drift_level": drift_level
    }