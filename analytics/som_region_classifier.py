def classify_som_region(
    avg_risk,
    avg_perclos,
    avg_microsleeps,
    avg_glances,
    avg_off_road
):
    """
    Classify the behavioral meaning of a SOM node.

    This converts numeric SOM node statistics into
    interpretable behavioral region labels.
    """

    if (
        avg_risk >= 70
        and
        avg_perclos >= 0.25
    ):
        return "HIGH FATIGUE REGION"

    if (
        avg_perclos >= 0.30
        or
        avg_microsleeps >= 2
    ):
        return "MICROSLEEP / FATIGUE REGION"

    if (
        avg_off_road >= 0.30
        or
        avg_glances >= 6
    ):
        return "DISTRACTION REGION"

    if (
        avg_risk >= 50
        and
        avg_perclos >= 0.10
    ):
        return "ELEVATED RISK REGION"

    if avg_risk < 25:
        return "NORMAL BEHAVIOR REGION"

    return "TRANSITION REGION"