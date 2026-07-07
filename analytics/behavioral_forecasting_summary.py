import csv
from pathlib import Path

from analytics.behavioral_forecasting import (
    BehavioralForecastingEngine
)


BASE_DIR = Path(__file__).resolve().parents[1]

SOM_MAPPED_SEQUENCES_FILE = (
    BASE_DIR /
    "dataset" /
    "som_mapped_sequences.csv"
)


def load_mapped_sequences():

    if not SOM_MAPPED_SEQUENCES_FILE.exists():
        return []

    sequences = []

    with open(
        SOM_MAPPED_SEQUENCES_FILE,
        "r",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            som_x = row.get(
                "som_x",
                row.get(
                    "bmu_x",
                    0
                )
            )

            som_y = row.get(
                "som_y",
                row.get(
                    "bmu_y",
                    0
                )
            )

            risk_score = row.get(
                "risk_score",
                row.get(
                    "average_risk",
                    0
                )
            )

            event_type = row.get(
                "event_type",
                row.get(
                    "label",
                    "UNKNOWN"
                )
            )

            try:

                sequences.append(
                    {
                        "timestamp": row.get(
                            "timestamp",
                            ""
                        ),

                        "som_x": int(
                            float(som_x)
                        ),

                        "som_y": int(
                            float(som_y)
                        ),

                        "risk_score": float(
                            risk_score
                        ),

                        "event_type": event_type
                    }
                )

            except Exception:
                continue

    return sequences


def get_behavioral_forecasting_summary():

    mapped_sequences = (
        load_mapped_sequences()
    )

    if len(mapped_sequences) < 2:

        return {
            "available": False,
            "message": (
                "Not enough SOM mapped sequences "
                "for forecasting."
            )
        }

    latest_sequence = (
        mapped_sequences[-1]
    )

    current_x = (
        latest_sequence["som_x"]
    )

    current_y = (
        latest_sequence["som_y"]
    )

    high_risk_nodes = []

    for sequence in mapped_sequences:

        node = (
            f'{sequence["som_x"]},'
            f'{sequence["som_y"]}'
        )

        if sequence["risk_score"] >= 70:

            high_risk_nodes.append(
                node
            )

    high_risk_nodes = list(
        set(high_risk_nodes)
    )

    engine = (
        BehavioralForecastingEngine(
            mapped_sequences=mapped_sequences
        )
    )

    next_prediction = (
        engine.predict_next_node(
            current_x=current_x,
            current_y=current_y
        )
    )

    path_prediction = (
        engine.predict_likely_path(
            start_x=current_x,
            start_y=current_y,
            steps=3
        )
    )

    risk_prediction = (
        engine.estimate_risk_escalation(
            current_x=current_x,
            current_y=current_y,
            high_risk_nodes=high_risk_nodes,
            steps=3
        )
    )

    return {
        "available": True,

        "current_node": (
            f"{current_x},{current_y}"
        ),

        "next_prediction": (
            next_prediction
        ),

        "path_prediction": (
            path_prediction
        ),

        "risk_prediction": (
            risk_prediction
        ),

        "high_risk_nodes": (
            high_risk_nodes
        ),

        "total_sequences": int(
            len(mapped_sequences)
        ),

        "total_high_risk_nodes": int(
            len(high_risk_nodes)
        )
    }