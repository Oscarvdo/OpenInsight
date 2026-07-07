import csv
from pathlib import Path
from datetime import datetime


SOM_MAPPED_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)


def load_som_mapped_sequences():
    """
    Load SOM mapped behavioral sequences.
    """

    if not SOM_MAPPED_FILE.exists():
        return []

    with open(SOM_MAPPED_FILE, "r") as file:

        reader = csv.DictReader(file)

        return list(reader)


def extract_timestamp_from_sequence_id(sequence_id):
    """
    Extract timestamp embedded in sequence_id.

    Expected format:
    seq_<session_id>_YYYYMMDD_HHMMSS_30s
    """

    parts = sequence_id.split("_")

    if len(parts) < 4:
        return None

    date_part = parts[-3]
    time_part = parts[-2]

    try:

        return datetime.strptime(
            f"{date_part}_{time_part}",
            "%Y%m%d_%H%M%S"
        )

    except ValueError:

        return None


def get_region_code(label):
    """
    Convert sequence label into short trajectory code.
    """

    if label == "FATIGUE":
        return "F"

    if label == "DISTRACTION":
        return "D"

    if label == "YAWN":
        return "Y"

    if label == "HIGH_RISK":
        return "R"

    if label == "NORMAL":
        return "N"

    return "U"


def build_behavioral_trajectory():
    """
    Build behavioral trajectory from SOM mapped sequences.

    The trajectory is ordered by sequence timestamp and
    represented as a temporal path across SOM BMUs.
    """

    rows = load_som_mapped_sequences()

    trajectory = []

    for row in rows:

        sequence_id = row.get(
            "sequence_id"
        )

        timestamp = extract_timestamp_from_sequence_id(
            sequence_id
        )

        if timestamp is None:
            continue

        trajectory.append({
            "sequence_id": sequence_id,
            "timestamp": timestamp,
            "timestamp_text": timestamp.strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "label": row.get(
                "label",
                "UNLABELED"
            ),
            "code": get_region_code(
                row.get("label", "UNLABELED")
            ),
            "bmu_x": int(row.get("bmu_x", 0)),
            "bmu_y": int(row.get("bmu_y", 0)),
            "node": (
                f"{row.get('bmu_x')},"
                f"{row.get('bmu_y')}"
            )
        })

    trajectory.sort(
        key=lambda item: item["timestamp"]
    )

    return trajectory