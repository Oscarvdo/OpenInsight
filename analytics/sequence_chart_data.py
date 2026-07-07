from analytics.sequence_analytics import load_sequence
from analytics.sequence_features import extract_sequence_features


def build_sequence_chart_data(file_path):
    sequence_payload = load_sequence(file_path)

    if not sequence_payload:
        return None

    samples = sequence_payload["samples"]

    features = extract_sequence_features(samples)

    return {
        "sequence_id": sequence_payload["sequence_id"],
        "label": sequence_payload.get("label", "UNLABELED"),
        "window_seconds": sequence_payload.get("window_seconds"),
        "sample_count": len(samples),

        "perclos": features["perclos"],
        "eye_closure_duration": features["eye_closure_duration"],
        "perclos_risk_level": features["perclos_risk_level"],

        "blink_rate": features["blink_rate"],
        "avg_blink_duration": features["avg_blink_duration"],
        "microsleeps": features["microsleeps"],

        "glance_count": features["glance_count"],
        "off_road_ratio": features["off_road_ratio"],
        "sustained_glance_duration": features["sustained_glance_duration"],
        "glance_frequency": features["glance_frequency"],

        "timestamps": [
            index
            for index, _ in enumerate(samples)
        ],

        "ear": [
            sample.get("ear", 0)
            for sample in samples
        ],

        "mar": [
            sample.get("mar", 0)
            for sample in samples
        ],

        "risk_score": [
            sample.get("risk_score", 0)
            for sample in samples
        ],

        "fatigue_state": [
            sample.get("fatigue_state", "")
            for sample in samples
        ],

        "distraction_state": [
            sample.get("distraction_state", "")
            for sample in samples
        ],

        "yawn_state": [
            sample.get("yawn_state", "")
            for sample in samples
        ]
    }