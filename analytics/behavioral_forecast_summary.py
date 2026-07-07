import pandas as pd

from pathlib import Path
from collections import Counter


BASE_DIR = Path(__file__).resolve().parents[1]

SOM_MAPPED_FILE = (
    BASE_DIR /
    "dataset" /
    "som_mapped_sequences.csv"
)


HIGH_RISK_LABELS = {
    "HIGH_RISK",
    "FATIGUE",
    "NO_FACE"
}


def normalize_label(label):

    if pd.isna(label):
        return "UNKNOWN"

    return str(label).upper().strip()


def get_node(row):

    if "bmu_x" in row and "bmu_y" in row:
        return f"{int(row['bmu_x'])},{int(row['bmu_y'])}"

    if "som_x" in row and "som_y" in row:
        return f"{int(row['som_x'])},{int(row['som_y'])}"

    return "UNKNOWN"


def load_mapped_sequences():

    if not SOM_MAPPED_FILE.exists():
        return None

    df = pd.read_csv(
        SOM_MAPPED_FILE
    )

    if df.empty:
        return None

    return df


def build_transition_counts(df):

    transitions = {}

    rows = df.to_dict(
        "records"
    )

    for index in range(
        len(rows) - 1
    ):

        current_row = rows[index]
        next_row = rows[index + 1]

        current_node = get_node(
            current_row
        )

        next_node = get_node(
            next_row
        )

        if current_node == "UNKNOWN" or next_node == "UNKNOWN":
            continue

        if current_node not in transitions:
            transitions[current_node] = []

        transitions[current_node].append(
            next_node
        )

    return transitions


def get_node_behavior_summary(df):

    summaries = {}

    for _, row in df.iterrows():

        node = get_node(
            row
        )

        if node == "UNKNOWN":
            continue

        label = normalize_label(
            row.get(
                "label",
                "UNKNOWN"
            )
        )

        risk = float(
            row.get(
                "risk_mean",
                row.get(
                    "average_risk",
                    row.get(
                        "risk_score",
                        0.0
                    )
                )
            )
        )

        if node not in summaries:

            summaries[node] = {
                "labels": [],
                "risks": []
            }

        summaries[node]["labels"].append(
            label
        )

        summaries[node]["risks"].append(
            risk
        )

    output = {}

    for node, values in summaries.items():

        label_counts = Counter(
            values["labels"]
        )

        dominant_label = label_counts.most_common(
            1
        )[0][0]

        avg_risk = (
            sum(values["risks"]) /
            len(values["risks"])
            if values["risks"]
            else 0.0
        )

        output[node] = {
            "dominant_label": dominant_label,
            "average_risk": round(
                avg_risk,
                2
            )
        }

    return output


def classify_risk_level(risk):

    if risk >= 70:
        return "Very High"

    if risk >= 45:
        return "High"

    if risk >= 25:
        return "Moderate"

    return "Low"


def get_behavioral_forecast_summary():

    df = load_mapped_sequences()

    if df is None or len(df) < 2:

        return {
            "available": False,
            "message": (
                "Not enough SOM mapped sequences available "
                "to calculate behavioral forecast."
            )
        }

    transitions = build_transition_counts(
        df
    )

    node_summary = get_node_behavior_summary(
        df
    )

    latest_row = df.iloc[-1]

    current_node = get_node(
        latest_row
    )

    current_label = normalize_label(
        latest_row.get(
            "label",
            "UNKNOWN"
        )
    )

    current_risk = float(
        latest_row.get(
            "risk_mean",
            latest_row.get(
                "average_risk",
                latest_row.get(
                    "risk_score",
                    0.0
                )
            )
        )
    )

    possible_next_nodes = transitions.get(
        current_node,
        []
    )

    if not possible_next_nodes:

        return {
            "available": False,
            "message": (
                "No transition history available for the current SOM node."
            ),
            "current_node": current_node,
            "current_label": current_label,
            "current_risk": round(
                current_risk,
                2
            )
        }

    next_counter = Counter(
        possible_next_nodes
    )

    predicted_next_node, predicted_count = (
        next_counter.most_common(
            1
        )[0]
    )

    total_transitions = sum(
        next_counter.values()
    )

    confidence = (
        predicted_count /
        total_transitions
    )

    predicted_summary = node_summary.get(
        predicted_next_node,
        {
            "dominant_label": "UNKNOWN",
            "average_risk": 0.0
        }
    )

    high_risk_moves = 0
    normal_moves = 0
    stable_moves = 0

    for node in possible_next_nodes:

        summary = node_summary.get(
            node,
            {}
        )

        label = summary.get(
            "dominant_label",
            "UNKNOWN"
        )

        if label in HIGH_RISK_LABELS:
            high_risk_moves += 1

        if label == "NORMAL":
            normal_moves += 1

        if node == current_node:
            stable_moves += 1

    risk_escalation_probability = (
        high_risk_moves /
        total_transitions
    )

    normal_recovery_probability = (
        normal_moves /
        total_transitions
    )

    stability_probability = (
        stable_moves /
        total_transitions
    )

    return {
        "available": True,
        "message": (
            "Behavioral forecast calculated successfully."
        ),
        "current_state": {
            "node": current_node,
            "label": current_label,
            "risk": round(
                current_risk,
                2
            ),
            "risk_level": classify_risk_level(
                current_risk
            )
        },
        "predicted_next_state": {
            "node": predicted_next_node,
            "label": predicted_summary[
                "dominant_label"
            ],
            "risk": predicted_summary[
                "average_risk"
            ],
            "risk_level": classify_risk_level(
                predicted_summary[
                    "average_risk"
                ]
            ),
            "confidence": round(
                confidence * 100,
                2
            )
        },
        "forecast": {
            "risk_escalation_probability": round(
                risk_escalation_probability * 100,
                2
            ),
            "normal_recovery_probability": round(
                normal_recovery_probability * 100,
                2
            ),
            "stability_probability": round(
                stability_probability * 100,
                2
            ),
            "transition_samples": int(
                total_transitions
            )
        }
    }