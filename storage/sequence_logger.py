import json
import csv
from datetime import datetime
from pathlib import Path


SEQUENCE_FOLDER = Path("dataset/sequences")
SEQUENCE_INDEX_FILE = SEQUENCE_FOLDER / "sequence_index.csv"


def init_sequence_logger():
    SEQUENCE_FOLDER.mkdir(parents=True, exist_ok=True)

    if not SEQUENCE_INDEX_FILE.exists():
        with open(SEQUENCE_INDEX_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "sequence_id",
                "timestamp",
                "session_id",
                "operator_id",
                "engine_type",
                "window_seconds",
                "sample_count",
                "label",
                "file_path"
            ])


def save_sequence(
    sequence,
    session_context,
    engine_type,
    window_seconds,
    label="UNLABELED"
):
    if not sequence:
        return None

    init_sequence_logger()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    sequence_id = f"seq_{session_context['session_id']}_{timestamp}_{window_seconds}s"

    file_path = SEQUENCE_FOLDER / f"{sequence_id}.json"

    sequence_payload = {
        "sequence_id": sequence_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "session_id": session_context["session_id"],
        "operator_id": session_context["operator_id"],
        "engine_type": engine_type,
        "window_seconds": window_seconds,
        "label": label,
        "samples": sequence
    }

    with open(file_path, "w") as file:
        json.dump(sequence_payload, file, indent=4)

    with open(SEQUENCE_INDEX_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            sequence_id,
            sequence_payload["timestamp"],
            session_context["session_id"],
            session_context["operator_id"],
            engine_type,
            window_seconds,
            len(sequence),
            label,
            str(file_path)
        ])

    return str(file_path)