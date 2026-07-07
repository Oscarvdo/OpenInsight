import statistics

from analytics.perclos_engine import (
    calculate_perclos,
    calculate_eye_closure_duration,
    classify_perclos_risk
)

from analytics.blink_engine import (
    calculate_blink_rate,
    calculate_average_blink_duration,
    detect_microsleeps
)

from analytics.glance_engine import (
    calculate_glance_count,
    calculate_off_road_ratio,
    calculate_sustained_glance_duration,
    calculate_glance_frequency
)


def extract_sequence_features(sequence):

    if not sequence:
        return None

    ear_values = [
        sample.get("ear", 0.0)
        for sample in sequence
    ]

    mar_values = [
        sample.get("mar", 0.0)
        for sample in sequence
    ]

    risk_values = [
        sample.get("risk_score", 0.0)
        for sample in sequence
    ]

    fatigue_frames = sum(
        1 for sample in sequence
        if sample.get("fatigue_state")
        == "FATIGUE ALERT"
    )

    distraction_frames = sum(
        1 for sample in sequence
        if sample.get("distraction_state")
        == "DISTRACTION ALERT"
    )

    yawn_frames = sum(
        1 for sample in sequence
        if sample.get("yawn_state")
        == "YAWN ALERT"
    )

    no_face_frames = sum(
        1 for sample in sequence
        if sample.get("no_face_state")
        == "NO FACE ALERT"
    )

    perclos = calculate_perclos(sequence)

    eye_closure_duration = (
        calculate_eye_closure_duration(sequence)
    )

    perclos_risk_level = (
        classify_perclos_risk(perclos)
    )

    blink_rate = calculate_blink_rate(
        sequence
    )

    avg_blink_duration = (
        calculate_average_blink_duration(sequence)
    )

    microsleeps = detect_microsleeps(
        sequence
    )

    glance_count = calculate_glance_count(
        sequence
    )

    off_road_ratio = calculate_off_road_ratio(
        sequence
    )

    sustained_glance_duration = (
        calculate_sustained_glance_duration(sequence)
    )

    glance_frequency = calculate_glance_frequency(
        sequence
    )

    return {

        "ear_mean":
            statistics.mean(ear_values),

        "ear_std":
            statistics.stdev(ear_values)
            if len(ear_values) > 1
            else 0.0,

        "ear_min":
            min(ear_values),

        "ear_max":
            max(ear_values),

        "mar_mean":
            statistics.mean(mar_values),

        "mar_std":
            statistics.stdev(mar_values)
            if len(mar_values) > 1
            else 0.0,

        "mar_min":
            min(mar_values),

        "mar_max":
            max(mar_values),

        "risk_mean":
            statistics.mean(risk_values),

        "risk_std":
            statistics.stdev(risk_values)
            if len(risk_values) > 1
            else 0.0,

        "risk_min":
            min(risk_values),

        "risk_peak":
            max(risk_values),

        "fatigue_frames":
            fatigue_frames,

        "distraction_frames":
            distraction_frames,

        "yawn_frames":
            yawn_frames,

        "no_face_frames":
            no_face_frames,

        "perclos":
            perclos,

        "eye_closure_duration":
            eye_closure_duration,

        "perclos_risk_level":
            perclos_risk_level,

        "blink_rate":
            blink_rate,

        "avg_blink_duration":
            avg_blink_duration,

        "microsleeps":
            microsleeps,

        "glance_count":
            glance_count,

        "off_road_ratio":
            off_road_ratio,

        "sustained_glance_duration":
            sustained_glance_duration,

        "glance_frequency":
            glance_frequency,

        "sample_count":
            len(sequence)
    }