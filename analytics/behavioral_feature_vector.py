from analytics.sequence_features import extract_sequence_features


FEATURE_NAMES = [
    "ear_mean",
    "ear_std",
    "ear_min",
    "mar_mean",
    "mar_std",
    "risk_mean",
    "risk_std",
    "risk_peak",
    "perclos",
    "eye_closure_duration",
    "blink_rate",
    "avg_blink_duration",
    "microsleeps",
    "glance_count",
    "off_road_ratio",
    "sustained_glance_duration",
    "glance_frequency"
]


def build_behavioral_feature_vector(sequence):
    """
    Convert a behavioral sequence into a numeric vector
    suitable for SOM / clustering / ML models.
    """

    features = extract_sequence_features(sequence)

    if not features:
        return None

    return [
        float(features.get(name, 0.0))
        for name in FEATURE_NAMES
    ]


def build_feature_vector_payload(sequence_payload):
    """
    Build a full payload with metadata + numeric vector.
    """

    sequence = sequence_payload.get("samples", [])

    vector = build_behavioral_feature_vector(sequence)

    if vector is None:
        return None

    return {
        "sequence_id": sequence_payload.get("sequence_id"),
        "label": sequence_payload.get("label", "UNLABELED"),
        "feature_names": FEATURE_NAMES,
        "feature_vector": vector
    }