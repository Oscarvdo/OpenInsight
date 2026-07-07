def calculate_glance_count(sequence):
    """
    Count transitions into looking-away states.
    """

    if not sequence:
        return 0

    glance_count = 0
    previously_looking_away = False

    for sample in sequence:
        state = sample.get("distraction_state", "")

        looking_away = state in [
            "LOOKING AWAY",
            "DISTRACTION ALERT"
        ]

        if looking_away and not previously_looking_away:
            glance_count += 1

        previously_looking_away = looking_away

    return glance_count


def calculate_off_road_ratio(sequence):
    """
    Percentage of sequence spent looking away.
    """

    if not sequence:
        return 0.0

    off_road_samples = 0

    for sample in sequence:
        state = sample.get("distraction_state", "")

        if state in ["LOOKING AWAY", "DISTRACTION ALERT"]:
            off_road_samples += 1

    return off_road_samples / len(sequence)


def calculate_sustained_glance_duration(sequence):
    """
    Longest continuous looking-away duration.
    Assumes 1 sample ~= 1 second.
    """

    longest_duration = 0
    current_duration = 0

    for sample in sequence:
        state = sample.get("distraction_state", "")

        if state in ["LOOKING AWAY", "DISTRACTION ALERT"]:
            current_duration += 1
            longest_duration = max(
                longest_duration,
                current_duration
            )
        else:
            current_duration = 0

    return float(longest_duration)


def calculate_glance_frequency(sequence):
    """
    Glances per minute based on sequence length.
    """

    if not sequence:
        return 0.0

    glance_count = calculate_glance_count(sequence)
    minutes = len(sequence) / 60.0

    if minutes == 0:
        return 0.0

    return glance_count / minutes