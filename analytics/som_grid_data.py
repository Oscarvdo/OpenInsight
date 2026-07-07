import csv
from pathlib import Path


SOM_MAPPING_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)


def build_som_grid_data():
    """
    Build visual SOM grid data for dashboard rendering.

    This creates an 8x8 grid where each cell contains:
    - x coordinate
    - y coordinate
    - sequence count
    - normalized intensity

    The normalized intensity is used by the HTML/CSS layer
    to visually represent node occupancy.
    """

    grid_size = 8

    counts = [
        [0 for _ in range(grid_size)]
        for _ in range(grid_size)
    ]

    if SOM_MAPPING_FILE.exists():

        with open(
            SOM_MAPPING_FILE,
            "r"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:

                    x = int(row["bmu_x"])
                    y = int(row["bmu_y"])

                    if (
                        0 <= x < grid_size
                        and
                        0 <= y < grid_size
                    ):
                        counts[y][x] += 1

                except (
                    KeyError,
                    ValueError
                ):
                    continue

    max_count = max(
        max(row)
        for row in counts
    )

    grid = []

    for y in range(grid_size):

        grid_row = []

        for x in range(grid_size):

            count = counts[y][x]

            if max_count > 0:
                intensity = count / max_count
            else:
                intensity = 0.0

            grid_row.append({
                "x": x,
                "y": y,
                "count": count,
                "intensity": intensity
            })

        grid.append(grid_row)

    return grid