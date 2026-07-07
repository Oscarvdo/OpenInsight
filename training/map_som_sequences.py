import csv
from pathlib import Path

from engines.som_behavior_engine import SOMBehaviorEngine

from analytics.sequence_analytics import (
    load_sequence_index,
    load_sequence
)

from analytics.behavioral_feature_vector import (
    FEATURE_NAMES,
    build_feature_vector_payload
)


SOM_MODEL_FILE = Path(
    "models/som_behavior_model.pkl"
)

OUTPUT_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)


def map_som_sequences():

    if not SOM_MODEL_FILE.exists():

        print("SOM model not found.")
        return None

    index_rows = load_sequence_index()

    if not index_rows:

        print("No sequences found.")
        return None

    som = SOMBehaviorEngine.load(
        SOM_MODEL_FILE
    )

    rows = []

    for row in index_rows:

        sequence_payload = load_sequence(
            row["file_path"]
        )

        if not sequence_payload:
            continue

        vector_payload = build_feature_vector_payload(
            sequence_payload
        )

        if not vector_payload:
            continue

        try:

            mapping = som.map_vector(
                vector_payload["feature_vector"]
            )

            output_row = {
                "sequence_id": vector_payload[
                    "sequence_id"
                ],
                "label": vector_payload[
                    "label"
                ],
                "bmu_x": mapping["bmu_x"],
                "bmu_y": mapping["bmu_y"]
            }

            for name, value in zip(
                FEATURE_NAMES,
                vector_payload["feature_vector"]
            ):

                output_row[name] = value

            rows.append(output_row)

        except Exception as error:

            print(
                f"Could not map sequence "
                f"{vector_payload['sequence_id']}: {error}"
            )

            continue

    if not rows:

        print("No SOM mappings generated.")
        return None

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = [
        "sequence_id",
        "label",
        "bmu_x",
        "bmu_y",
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
        f"SOM sequence mappings exported to: {OUTPUT_FILE}"
    )

    return str(OUTPUT_FILE)


if __name__ == "__main__":

    map_som_sequences()