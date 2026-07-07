def calculate_blink_rate(
    sequence,
    ear_threshold=0.21
):
    """
    Blinks per sequence.
    """

    if not sequence:
        return 0

    blink_count = 0

    eyes_closed = False

    for sample in sequence:

        ear = sample.get(
            "ear",
            0.0
        )

        if ear < ear_threshold:

            if not eyes_closed:

                blink_count += 1

                eyes_closed = True

        else:

            eyes_closed = False

    return blink_count


def calculate_average_blink_duration(
    sequence,
    ear_threshold=0.21
):
    """
    Average blink duration.
    """

    if not sequence:
        return 0.0

    durations = []

    current_duration = 0

    for sample in sequence:

        ear = sample.get(
            "ear",
            0.0
        )

        if ear < ear_threshold:

            current_duration += 1

        else:

            if current_duration > 0:

                durations.append(
                    current_duration
                )

                current_duration = 0

    if not durations:
        return 0.0

    return sum(durations) / len(durations)


def detect_microsleeps(
    sequence,
    ear_threshold=0.21,
    microsleep_threshold=3
):
    """
    Count microsleeps.
    """

    microsleeps = 0

    current_duration = 0

    for sample in sequence:

        ear = sample.get(
            "ear",
            0.0
        )

        if ear < ear_threshold:

            current_duration += 1

        else:

            if current_duration >= microsleep_threshold:

                microsleeps += 1

            current_duration = 0

    return microsleeps