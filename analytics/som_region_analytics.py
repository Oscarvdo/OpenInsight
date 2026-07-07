import csv
import json
from pathlib import Path

from analytics.sequence_features import (
    extract_sequence_features
)

from analytics.som_region_classifier import (
    classify_som_region
)


SOM_MAPPED_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)

SEQUENCE_FOLDER = Path(
    "dataset/sequences"
)


def load_som_mappings():
    """
    Load mapped behavioral sequences with
    their assigned SOM Best Matching Unit.
    """

    if not SOM_MAPPED_FILE.exists():
        return []

    with open(SOM_MAPPED_FILE, "r") as file:

        reader = csv.DictReader(file)

        return list(reader)


def load_sequence_by_id(sequence_id):
    """
    Load a behavioral sequence JSON file
    using its sequence_id.
    """

    sequence_file = (
        SEQUENCE_FOLDER /
        f"{sequence_id}.json"
    )

    if not sequence_file.exists():
        return None

    with open(sequence_file, "r") as file:

        return json.load(file)


def average(values):
    """
    Safely calculate average value.
    """

    if not values:
        return 0.0

    return sum(values) / len(values)


def get_som_region_summary():
    """
    Characterize each occupied SOM node.

    Each node is summarized using behavioral
    metrics extracted from the sequences assigned
    to that node.

    Returns:
        List of node summaries.
    """

    mappings = load_som_mappings()

    if not mappings:
        return []

    node_data = {}

    for mapping in mappings:

        sequence_id = mapping.get(
            "sequence_id"
        )

        bmu_x = mapping.get(
            "bmu_x"
        )

        bmu_y = mapping.get(
            "bmu_y"
        )

        node_key = f"{bmu_x},{bmu_y}"

        sequence_payload = load_sequence_by_id(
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

        if node_key not in node_data:

            node_data[node_key] = {
                "bmu_x": bmu_x,
                "bmu_y": bmu_y,
                "sequence_count": 0,
                "risk_values": [],
                "perclos_values": [],
                "blink_values": [],
                "microsleep_values": [],
                "glance_values": [],
                "off_road_values": []
            }

        node_data[node_key]["sequence_count"] += 1

        node_data[node_key]["risk_values"].append(
            features.get("risk_mean", 0.0)
        )

        node_data[node_key]["perclos_values"].append(
            features.get("perclos", 0.0)
        )

        node_data[node_key]["blink_values"].append(
            features.get("blink_rate", 0.0)
        )

        node_data[node_key]["microsleep_values"].append(
            features.get("microsleeps", 0.0)
        )

        node_data[node_key]["glance_values"].append(
            features.get("glance_count", 0.0)
        )

        node_data[node_key]["off_road_values"].append(
            features.get("off_road_ratio", 0.0)
        )

    summaries = []

    for node_key, node in node_data.items():

        avg_risk = average(
            node["risk_values"]
        )

        avg_perclos = average(
            node["perclos_values"]
        )

        avg_blinks = average(
            node["blink_values"]
        )

        avg_microsleeps = average(
            node["microsleep_values"]
        )

        avg_glances = average(
            node["glance_values"]
        )

        avg_off_road = average(
            node["off_road_values"]
        )

        region_label = classify_som_region(
            avg_risk=avg_risk,
            avg_perclos=avg_perclos,
            avg_microsleeps=avg_microsleeps,
            avg_glances=avg_glances,
            avg_off_road=avg_off_road
        )

        summaries.append({
            "node": node_key,
            "bmu_x": node["bmu_x"],
            "bmu_y": node["bmu_y"],
            "sequence_count": node["sequence_count"],
            "avg_risk": avg_risk,
            "avg_perclos": avg_perclos,
            "avg_blinks": avg_blinks,
            "avg_microsleeps": avg_microsleeps,
            "avg_glances": avg_glances,
            "avg_off_road": avg_off_road,
            "region_label": region_label
        })

    summaries.sort(
        key=lambda item: item["sequence_count"],
        reverse=True
    )

    return summaries