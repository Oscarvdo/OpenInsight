import csv
from pathlib import Path


SOM_MAPPED_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)


def load_som_mappings():
    """
    Load SOM sequence mappings generated after
    behavioral sequence projection into the
    trained Self-Organizing Map.

    Returns:
        List[dict]
    """

    if not SOM_MAPPED_FILE.exists():
        return []

    with open(SOM_MAPPED_FILE, "r") as file:

        reader = csv.DictReader(file)

        return list(reader)


def get_som_mapping_summary():
    """
    Generate summary statistics for SOM mappings.

    Returns:
        total_mapped:
            Total number of mapped sequences

        occupied_nodes:
            Number of active SOM nodes

        label_counts:
            Distribution of behavioral labels

        node_counts:
            Sequence count per SOM node
    """

    mappings = load_som_mappings()

    if not mappings:
        return {
            "total_mapped": 0,
            "occupied_nodes": 0,
            "label_counts": {},
            "node_counts": {}
        }

    label_counts = {}

    node_counts = {}

    for row in mappings:

        label = row.get(
            "label",
            "UNLABELED"
        )

        label_counts[label] = (
            label_counts.get(label, 0) + 1
        )

        node_key = (
            f"{row.get('bmu_x')},"
            f"{row.get('bmu_y')}"
        )

        node_counts[node_key] = (
            node_counts.get(node_key, 0) + 1
        )

    return {
        "total_mapped": len(mappings),
        "occupied_nodes": len(node_counts),
        "label_counts": label_counts,
        "node_counts": node_counts
    }