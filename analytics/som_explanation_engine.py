def explain_som_region(region):
    """
    Generates an explainable interpretation for a SOM behavioral region.

    Expected region input:
    {
        "node": "5,7",
        "avg_risk": 58.8,
        "avg_perclos": 80,
        "avg_microsleeps": 3,
        "avg_off_road_ratio": 45,
        "dominant_event": "FATIGUE"
    }
    """

    explanations = []

    avg_risk = region.get("avg_risk", 0)
    avg_perclos = region.get("avg_perclos", 0)
    avg_microsleeps = region.get("avg_microsleeps", 0)
    avg_off_road_ratio = region.get("avg_off_road_ratio", 0)
    dominant_event = region.get("dominant_event", "UNKNOWN")

    if avg_perclos >= 70:
        explanations.append(
            "High PERCLOS indicates prolonged eye closure behavior."
        )

    if avg_microsleeps >= 2:
        explanations.append(
            "Multiple microsleep indicators were observed in this region."
        )

    if avg_off_road_ratio >= 40:
        explanations.append(
            "High off-road gaze ratio suggests sustained distraction behavior."
        )

    if avg_risk >= 70:
        explanations.append(
            "Average risk score is elevated for this behavioral region."
        )

    if not explanations:
        explanations.append(
            "This region does not show strong fatigue or distraction indicators."
        )

    return {
        "node": region.get("node", "UNKNOWN"),
        "dominant_event": dominant_event,
        "avg_risk": avg_risk,
        "explanations": explanations,
        "summary": (
            f"Node {region.get('node', 'UNKNOWN')} is mainly associated "
            f"with {dominant_event} behavior because of "
            f"{', '.join(explanations)}"
        )
    }