import csv
from pathlib import Path

from analytics.sequence_analytics import (
    load_sequence_index,
    load_sequence
)

from analytics.behavioral_feature_vector import (
    FEATURE_NAMES,
    build_feature_vector_payload
)


OUTPUT_FILE = Path(
    "dataset/som_feature_vectors.csv"
)


def export_som_vectors():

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

        payload = build_feature_vector_payload(
            sequence_payload
        )

        if not payload:
            continue

        output_row = {
            "sequence_id": payload["sequence_id"],
            "label": payload["label"]
        }

        for name, value in zip(
            FEATURE_NAMES,
            payload["feature_vector"]
        ):
            output_row[name] = value

        rows.append(output_row)

    if not rows:
        print("No valid feature vectors generated.")
        return None

    fieldnames = [
        "sequence_id",
        "label",
        *FEATURE_NAMES
    ]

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
        f"SOM feature vectors exported to: {OUTPUT_FILE}"
    )

    return str(OUTPUT_FILE)


if __name__ == "__main__":
    export_som_vectors()