import json
import csv

from pathlib import Path

from analytics.sequence_features import extract_sequence_features


SEQUENCE_INDEX_FILE = Path(
    "dataset/sequences/sequence_index.csv"
)


def load_sequence_index():

    if not SEQUENCE_INDEX_FILE.exists():
        return []

    with open(SEQUENCE_INDEX_FILE, "r") as file:

        reader = csv.DictReader(file)

        return list(reader)


def load_sequence(file_path):

    path = Path(file_path)

    if not path.exists():
        return None

    with open(path, "r") as file:

        return json.load(file)


def summarize_sequence(sequence_payload):

    samples = sequence_payload.get(
        "samples",
        []
    )

    if not samples:
        return None

    features = extract_sequence_features(
        samples
    )

    return {
        "sequence_id": sequence_payload.get("sequence_id"),
        "timestamp": sequence_payload.get("timestamp"),
        "label": sequence_payload.get("label"),
        "window_seconds": sequence_payload.get("window_seconds"),
        "sample_count": len(samples),

        "avg_risk": features["risk_mean"],
        "peak_risk": features["risk_peak"],
        "risk_std": features["risk_std"],

        "fatigue_count": features["fatigue_frames"],
        "distraction_count": features["distraction_frames"],
        "yawn_count": features["yawn_frames"],
        "no_face_count": features["no_face_frames"],

        "ear_mean": features["ear_mean"],
        "ear_std": features["ear_std"],
        "ear_min": features["ear_min"],

        "mar_mean": features["mar_mean"],
        "mar_std": features["mar_std"],

        "perclos": features["perclos"],
        "eye_closure_duration": features["eye_closure_duration"],
        "perclos_risk_level": features["perclos_risk_level"],

        "blink_rate": features["blink_rate"],
        "avg_blink_duration": features["avg_blink_duration"],
        "microsleeps": features["microsleeps"],

        "glance_count": features["glance_count"],
        "off_road_ratio": features["off_road_ratio"],
        "sustained_glance_duration": features["sustained_glance_duration"],
        "glance_frequency": features["glance_frequency"]
    }


def get_sequence_summaries():

    index_rows = load_sequence_index()

    summaries = []

    for row in index_rows:

        sequence_payload = load_sequence(
            row["file_path"]
        )

        if sequence_payload:

            summary = summarize_sequence(
                sequence_payload
            )

            if summary:
                summaries.append(summary)

    return summaries