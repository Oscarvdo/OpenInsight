import csv
from pathlib import Path

import numpy as np

from engines.som_behavior_engine import SOMBehaviorEngine
from analytics.behavioral_feature_vector import FEATURE_NAMES


INPUT_FILE = Path("dataset/som_feature_vectors.csv")
OUTPUT_MODEL = Path("models/som_behavior_model.pkl")


def load_som_training_data():
    if not INPUT_FILE.exists():
        print("SOM feature vector file not found.")
        return None

    data = []

    with open(INPUT_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            vector = [
                float(row[feature_name])
                for feature_name in FEATURE_NAMES
            ]

            data.append(vector)

    if not data:
        print("No SOM vectors found.")
        return None

    return np.array(data)


def train_som_model():
    data = load_som_training_data()

    if data is None:
        return None

    OUTPUT_MODEL.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    input_dim = len(FEATURE_NAMES)

    som = SOMBehaviorEngine(
        map_width=8,
        map_height=8,
        input_dim=input_dim,
        learning_rate=0.4,
        sigma=1.5
    )

    som.train(
        data=data,
        epochs=100
    )

    som.save(OUTPUT_MODEL)

    print(
        f"SOM model saved to: {OUTPUT_MODEL}"
    )

    return str(OUTPUT_MODEL)


if __name__ == "__main__":
    train_som_model()