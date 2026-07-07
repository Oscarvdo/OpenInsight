import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

KMEANS_MAPPED_FILE = (
    BASE_DIR /
    "dataset" /
    "kmeans_mapped_sequences.csv"
)


def get_numeric_value(
    row,
    possible_columns
):

    for column in possible_columns:

        if column in row:

            value = row[column]

            if pd.notna(value):
                return float(value)

    return 0.0


def get_kmeans_region_validation_summary():

    if not KMEANS_MAPPED_FILE.exists():

        return {
            "available": False,
            "message": (
                "K-Means mapped sequences file not available."
            ),
            "clusters": [],
            "total_clusters": 0
        }

    df = pd.read_csv(
        KMEANS_MAPPED_FILE
    )

    if df.empty:

        return {
            "available": False,
            "message": (
                "K-Means mapped sequences file is empty."
            ),
            "clusters": [],
            "total_clusters": 0
        }

    if "kmeans_cluster" not in df.columns:

        return {
            "available": False,
            "message": (
                "K-Means mapped sequences must contain "
                "kmeans_cluster column."
            ),
            "clusters": [],
            "total_clusters": 0
        }

    clusters = []

    grouped = df.groupby(
        "kmeans_cluster"
    )

    for cluster_id, group in grouped:

        risk_values = []
        perclos_values = []
        microsleep_values = []
        blink_values = []
        off_road_values = []

        for _, row in group.iterrows():

            risk_values.append(
                get_numeric_value(
                    row,
                    [
                        "risk_score",
                        "avg_risk",
                        "average_risk",
                        "risk_mean",
                        "risk_peak"
                    ]
                )
            )

            perclos_values.append(
                get_numeric_value(
                    row,
                    [
                        "perclos",
                        "PERCLOS",
                        "perclos_ratio"
                    ]
                )
            )

            microsleep_values.append(
                get_numeric_value(
                    row,
                    [
                        "microsleeps",
                        "microsleep_count",
                        "microsleep_events"
                    ]
                )
            )

            blink_values.append(
                get_numeric_value(
                    row,
                    [
                        "blink_count",
                        "blinks",
                        "blink_rate"
                    ]
                )
            )

            off_road_values.append(
                get_numeric_value(
                    row,
                    [
                        "off_road_ratio",
                        "offroad_ratio",
                        "look_away_ratio",
                        "distraction_ratio"
                    ]
                )
            )

        avg_risk = (
            sum(risk_values) / len(risk_values)
            if risk_values
            else 0.0
        )

        avg_perclos = (
            sum(perclos_values) / len(perclos_values)
            if perclos_values
            else 0.0
        )

        avg_microsleeps = (
            sum(microsleep_values) / len(microsleep_values)
            if microsleep_values
            else 0.0
        )

        avg_blinks = (
            sum(blink_values) / len(blink_values)
            if blink_values
            else 0.0
        )

        avg_off_road = (
            sum(off_road_values) / len(off_road_values)
            if off_road_values
            else 0.0
        )

        if avg_risk >= 70:
            risk_level = "Very High"

        elif avg_risk >= 45:
            risk_level = "High"

        elif avg_risk >= 25:
            risk_level = "Moderate"

        else:
            risk_level = "Low"

        clusters.append(
            {
                "cluster_id": int(cluster_id),
                "samples": int(len(group)),
                "average_risk": round(
                    avg_risk,
                    2
                ),
                "average_perclos": round(
                    avg_perclos,
                    4
                ),
                "average_microsleeps": round(
                    avg_microsleeps,
                    2
                ),
                "average_blinks": round(
                    avg_blinks,
                    2
                ),
                "average_off_road_ratio": round(
                    avg_off_road,
                    4
                ),
                "risk_level": risk_level
            }
        )

    clusters = sorted(
        clusters,
        key=lambda item: item["average_risk"],
        reverse=True
    )

    return {
        "available": True,
        "message": (
            "K-Means behavioral cluster validation calculated successfully."
        ),
        "clusters": clusters,
        "total_clusters": len(clusters)
    }