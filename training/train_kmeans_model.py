import pickle
import pandas as pd

from pathlib import Path

from sklearn.cluster import KMeans


BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR /
    "dataset" /
    "som_feature_vectors.csv"
)

OUTPUT_MODEL = (
    BASE_DIR /
    "models" /
    "kmeans_behavior_model.pkl"
)


def train_kmeans_model(
    n_clusters=8
):

    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"SOM feature vectors file not found: {INPUT_FILE}"
        )

    df = pd.read_csv(
        INPUT_FILE
    )

    if df.empty:

        raise ValueError(
            f"SOM feature vectors file is empty: {INPUT_FILE}"
        )

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    if numeric_df.empty:

        raise ValueError(
            "No numeric features found in SOM feature vectors file."
        )

    sample_count = len(
        numeric_df
    )

    if sample_count < n_clusters:

        raise ValueError(
            f"Not enough samples for K-Means. "
            f"Samples: {sample_count}, "
            f"required clusters: {n_clusters}."
        )

    OUTPUT_MODEL.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    model.fit(
        numeric_df.values
    )

    with open(
        OUTPUT_MODEL,
        "wb"
    ) as file:

        pickle.dump(
            model,
            file
        )

    return OUTPUT_MODEL