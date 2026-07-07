import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

MAPPED_SEQUENCES_PATH = (
    BASE_DIR /
    "dataset" /
    "som_mapped_sequences.csv"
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


def resolve_som_columns(df):

    if "som_x" in df.columns and "som_y" in df.columns:
        return "som_x", "som_y"

    if "bmu_x" in df.columns and "bmu_y" in df.columns:
        return "bmu_x", "bmu_y"

    return None, None


def get_som_region_validation_summary():

    if not MAPPED_SEQUENCES_PATH.exists():

        return {
            "available": False,
            "message": (
                "Mapped SOM sequences file not available."
            ),
            "regions": []
        }

    df = pd.read_csv(
        MAPPED_SEQUENCES_PATH
    )

    if df.empty:

        return {
            "available": False,
            "message": (
                "Mapped SOM sequences file is empty."
            ),
            "regions": []
        }

    som_x_column, som_y_column = resolve_som_columns(
        df
    )

    if som_x_column is None or som_y_column is None:

        return {
            "available": False,
            "message": (
                "Mapped SOM sequences must contain "
                "either som_x/som_y or bmu_x/bmu_y columns."
            ),
            "regions": []
        }

    regions = []

    grouped = df.groupby(
        [
            som_x_column,
            som_y_column
        ]
    )

    for (som_x, som_y), group in grouped:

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

        regions.append(
            {
                "som_x": int(som_x),
                "som_y": int(som_y),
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

    regions = sorted(
        regions,
        key=lambda item: item["average_risk"],
        reverse=True
    )

    return {
        "available": True,
        "message": (
            "SOM region behavioral coherence calculated successfully."
        ),
        "regions": regions,
        "total_regions": len(regions)
    }