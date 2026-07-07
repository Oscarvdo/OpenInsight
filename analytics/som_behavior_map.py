from analytics.som_region_analytics import (
    get_som_region_summary
)


def get_region_code(region_label):
    """
    Convert long behavioral region labels into
    short visual codes for SOM map rendering.
    """

    if region_label == "NORMAL BEHAVIOR REGION":
        return "N"

    if region_label == "DISTRACTION REGION":
        return "D"

    if region_label == "HIGH FATIGUE REGION":
        return "F"

    if region_label == "MICROSLEEP / FATIGUE REGION":
        return "M"

    if region_label == "ELEVATED RISK REGION":
        return "R"

    return "T"


def build_som_behavior_map():
    """
    Build an 8x8 SOM behavioral meaning map.

    Each occupied SOM node receives:
    - region label
    - short code
    - sequence count
    - average risk
    """

    grid_size = 8

    grid = [
        [
            {
                "x": x,
                "y": y,
                "region_label": "EMPTY NODE",
                "region_code": "",
                "sequence_count": 0,
                "avg_risk": 0.0
            }
            for x in range(grid_size)
        ]
        for y in range(grid_size)
    ]

    region_summary = get_som_region_summary()

    for region in region_summary:

        try:

            x = int(region["bmu_x"])
            y = int(region["bmu_y"])

            if (
                0 <= x < grid_size
                and
                0 <= y < grid_size
            ):
                region_label = region.get(
                    "region_label",
                    "TRANSITION REGION"
                )

                grid[y][x] = {
                    "x": x,
                    "y": y,
                    "region_label": region_label,
                    "region_code": get_region_code(
                        region_label
                    ),
                    "sequence_count": region.get(
                        "sequence_count",
                        0
                    ),
                    "avg_risk": region.get(
                        "avg_risk",
                        0.0
                    )
                }

        except (
            KeyError,
            ValueError
        ):
            continue

    return grid