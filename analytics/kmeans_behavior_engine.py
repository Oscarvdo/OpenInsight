import pandas as pd

from pathlib import Path

from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)


BASE_DIR = Path(__file__).resolve().parents[1]

SOM_VECTORS_PATH = (
    BASE_DIR /
    "dataset" /
    "som_feature_vectors.csv"
)


def load_vectors():

    if not SOM_VECTORS_PATH.exists():
        return None

    df = pd.read_csv(SOM_VECTORS_PATH)

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    if numeric_df.empty:
        return None

    return numeric_df.values


def get_kmeans_behavior_summary(
    n_clusters=8
):

    data = load_vectors()

    if data is None:

        return {
            "available": False,
            "message": (
                "SOM feature vectors not available."
            ),
            "n_clusters": n_clusters,
            "samples": 0,
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None
        }

    sample_count = len(data)

    if sample_count < n_clusters:

        return {
            "available": False,
            "message": (
                "Not enough SOM vectors to train K-Means."
            ),
            "n_clusters": n_clusters,
            "samples": sample_count,
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None
        }

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(
        data
    )

    cluster_count = len(
        set(labels)
    )

    if cluster_count < 2:

        return {
            "available": False,
            "message": (
                "K-Means produced fewer than two clusters."
            ),
            "n_clusters": n_clusters,
            "samples": sample_count,
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None
        }

    if cluster_count >= sample_count:

        return {
            "available": False,
            "message": (
                "Cluster quality metrics require fewer clusters "
                "than samples."
            ),
            "n_clusters": n_clusters,
            "samples": sample_count,
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None
        }

    return {
        "available": True,
        "message": (
            "K-Means validation metrics calculated successfully."
        ),
        "n_clusters": n_clusters,
        "samples": sample_count,
        "silhouette_score": round(
            silhouette_score(
                data,
                labels
            ),
            4
        ),
        "davies_bouldin_index": round(
            davies_bouldin_score(
                data,
                labels
            ),
            4
        ),
        "calinski_harabasz_index": round(
            calinski_harabasz_score(
                data,
                labels
            ),
            4
        )
    }