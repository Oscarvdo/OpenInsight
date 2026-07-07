import csv
from pathlib import Path


SOM_MAPPING_FILE = Path(
    "dataset/som_mapped_sequences.csv"
)


def build_som_heatmap():

    grid_size = 8

    heatmap = [
        [0 for _ in range(grid_size)]
        for _ in range(grid_size)
    ]

    if not SOM_MAPPING_FILE.exists():
        return heatmap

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
                    heatmap[y][x] += 1

            except (
                KeyError,
                ValueError
            ):
                continue

    return heatmap