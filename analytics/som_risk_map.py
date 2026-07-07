import csv
import json
from pathlib import Path

from analytics.sequence_features import (
    extract_sequence_features
)


SOM_MAPPED_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)

SEQUENCE_FOLDER = Path(
    "dataset/sequences"
)


def average(values):
    """
    Safely calculate average value.
    """

    if not values:
        return 0.0

    return sum(values) / len(values)


def load_sequence(sequence_id):
    """
    Load sequence JSON file by sequence_id.
    """

    sequence_file = (
        SEQUENCE_FOLDER /
        f"{sequence_id}.json"
    )

    if not sequence_file.exists():
        return None

    with open(sequence_file, "r") as file:

        return json.load(file)


def build_som_risk_map():
    """
    Build an 8x8 SOM risk map.

    Each SOM node stores:
    - average risk score
    - sequence count
    - normalized risk intensity

    This map is used to visualize behavioral risk
    distribution across the SOM grid.
    """

    grid_size = 8

    risk_values = [
        [[] for _ in range(grid_size)]
        for _ in range(grid_size)
    ]

    if not SOM_MAPPED_FILE.exists():
        return []

    with open(
        SOM_MAPPED_FILE,
        "r"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:

                sequence_id = row["sequence_id"]

                x = int(row["bmu_x"])
                y = int(row["bmu_y"])

                if not (
                    0 <= x < grid_size
                    and
                    0 <= y < grid_size
                ):
                    continue

                sequence_payload = load_sequence(
                    sequence_id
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

                risk_values[y][x].append(
                    features.get("risk_mean", 0.0)
                )

            except (
                KeyError,
                ValueError
            ):
                continue

    max_risk = 0.0

    for row in risk_values:
        for values in row:
            if values:
                max_risk = max(
                    max_risk,
                    average(values)
                )

    risk_map = []

    for y in range(grid_size):

        risk_row = []

        for x in range(grid_size):

            avg_risk = average(
                risk_values[y][x]
            )

            if max_risk > 0:
                intensity = avg_risk / max_risk
            else:
                intensity = 0.0

            risk_row.append({
                "x": x,
                "y": y,
                "avg_risk": avg_risk,
                "sequence_count": len(risk_values[y][x]),
                "intensity": intensity
            })

        risk_map.append(risk_row)

    return risk_map