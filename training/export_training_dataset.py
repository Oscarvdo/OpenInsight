import csv
from pathlib import Path

from analytics.sequence_analytics import (
    load_sequence_index,
    load_sequence
)

from analytics.sequence_features import (
    extract_sequence_features
)


OUTPUT_FILE = Path("dataset/training_dataset.csv")


def export_training_dataset():

    index_rows = load_sequence_index()

    if not index_rows:
        print("No sequences found.")
        return None

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    rows = []

    for row in index_rows:

        sequence_payload = load_sequence(
            row["file_path"]
        )

        if not sequence_payload:
            continue

        samples = sequence_payload.get(
            "samples",
            []
        )

        features = extract_sequence_features(
            samples
        )

        if not features:
            continue

        output_row = {
            "sequence_id": sequence_payload.get(
                "sequence_id"
            ),

            "label": sequence_payload.get(
                "label",
                "UNLABELED"
            ),

            **features
        }

        rows.append(output_row)

    if not rows:
        print("No valid sequences to export.")
        return None

    fieldnames = list(rows[0].keys())

    with open(
        OUTPUT_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(rows)

    print(
        f"Training dataset exported to: {OUTPUT_FILE}"
    )

    return str(OUTPUT_FILE)


if __name__ == "__main__":
    export_training_dataset()