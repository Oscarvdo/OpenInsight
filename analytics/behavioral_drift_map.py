from analytics.behavioral_trajectory_analytics import (
    build_behavioral_trajectory
)


def build_behavioral_drift_map():
    """
    Build an 8x8 SOM map showing the trajectory path.

    Each node contains:
    - visit count
    - first visit index
    - last visit index
    - whether it belongs to the behavioral trajectory
    """

    grid_size = 8

    grid = [
        [
            {
                "x": x,
                "y": y,
                "visited": False,
                "visit_count": 0,
                "first_index": None,
                "last_index": None
            }
            for x in range(grid_size)
        ]
        for y in range(grid_size)
    ]

    trajectory = build_behavioral_trajectory()

    for index, item in enumerate(trajectory):

        try:

            x = int(item["bmu_x"])
            y = int(item["bmu_y"])

            if (
                0 <= x < grid_size
                and
                0 <= y < grid_size
            ):
                cell = grid[y][x]

                cell["visited"] = True

                cell["visit_count"] += 1

                if cell["first_index"] is None:
                    cell["first_index"] = index + 1

                cell["last_index"] = index + 1

        except (
            KeyError,
            ValueError
        ):
            continue

    return grid