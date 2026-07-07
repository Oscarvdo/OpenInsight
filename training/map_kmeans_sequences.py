import pickle
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR /
    "dataset" /
    "som_feature_vectors.csv"
)

KMEANS_MODEL_PATH = (
    BASE_DIR /
    "models" /
    "kmeans_behavior_model.pkl"
)

OUTPUT_FILE = (
    BASE_DIR /
    "dataset" /
    "kmeans_mapped_sequences.csv"
)


def map_kmeans_sequences():

    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"SOM feature vectors file not found: {INPUT_FILE}"
        )

    if not KMEANS_MODEL_PATH.exists():

        raise FileNotFoundError(
            f"K-Means model not found: {KMEANS_MODEL_PATH}"
        )

    df = pd.read_csv(
        INPUT_FILE
    )

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    if numeric_df.empty:

        raise ValueError(
            "No numeric features found in SOM feature vectors file."
        )

    with open(
        KMEANS_MODEL_PATH,
        "rb"
    ) as file:

        model = pickle.load(file)

    clusters = model.predict(
        numeric_df.values
    )

    mapped_df = df.copy()

    mapped_df["kmeans_cluster"] = clusters

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    mapped_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    return OUTPUT_FILE