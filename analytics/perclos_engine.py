def calculate_perclos(sequence, ear_threshold=0.21):
    """
    Calculate PERCLOS.

    PERCLOS = percentage of time eyes are considered closed
    within a temporal sequence.
    """

    if not sequence:
        return 0.0

    closed_samples = 0

    for sample in sequence:
        ear = sample.get("ear", 0.0)

        if ear < ear_threshold:
            closed_samples += 1

    perclos = closed_samples / len(sequence)

    return perclos


def calculate_eye_closure_duration(sequence, ear_threshold=0.21):
    """
    Estimate total eye closure duration in seconds.

    Assumes each sample represents approximately 1 second.
    """

    if not sequence:
        return 0.0

    closed_duration = 0.0

    for sample in sequence:
        ear = sample.get("ear", 0.0)

        if ear < ear_threshold:
            closed_duration += 1.0

    return closed_duration


def classify_perclos_risk(perclos):
    """
    Classify fatigue risk based on PERCLOS level.
    """

    if perclos >= 0.30:
        return "HIGH_PERCLOS_RISK"

    if perclos >= 0.15:
        return "MODERATE_PERCLOS_RISK"

    if perclos >= 0.05:
        return "LOW_PERCLOS_RISK"

    return "NORMAL_PERCLOS"