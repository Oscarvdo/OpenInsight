import pickle
import pandas as pd
from pathlib import Path

from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)


BASE_DIR = Path(__file__).resolve().parents[1]

SOM_MODEL_PATH = (
    BASE_DIR /
    "models" /
    "som_behavior_model.pkl"
)

SOM_VECTORS_PATH = (
    BASE_DIR /
    "dataset" /
    "som_feature_vectors.csv"
)


def load_som_model():
    if not SOM_MODEL_PATH.exists():
        return None

    with open(SOM_MODEL_PATH, "rb") as file:
        return pickle.load(file)


def load_som_vectors():
    if not SOM_VECTORS_PATH.exists():
        return None

    df = pd.read_csv(SOM_VECTORS_PATH)

    numeric_df = df.select_dtypes(
        include=["number"]
    )

    if numeric_df.empty:
        return None

    return numeric_df.values


def get_bmu(som, vector):

    if hasattr(som, "winner"):
        return som.winner(vector)

    if hasattr(som, "map_vector"):
        mapping = som.map_vector(vector)

        return (
            mapping.get("bmu_x"),
            mapping.get("bmu_y")
        )

    raise AttributeError(
        "SOM model does not expose winner() or map_vector()."
    )


def get_som_cluster_labels(som, data):
    labels = []
    label_map = {}
    next_label = 0

    for vector in data:

        node = get_bmu(
            som,
            vector
        )

        if node not in label_map:
            label_map[node] = next_label
            next_label += 1

        labels.append(
            label_map[node]
        )

    return labels


def get_cluster_quality_summary():
    som = load_som_model()
    data = load_som_vectors()

    if som is None or data is None or len(data) < 3:
        return {
            "available": False,
            "message": "Not enough data to calculate cluster quality metrics.",
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None,
            "clusters": 0,
            "samples": 0
        }

    labels = get_som_cluster_labels(
        som=som,
        data=data
    )

    unique_labels = set(labels)

    cluster_count = len(
        unique_labels
    )

    sample_count = len(
        data
    )

    if cluster_count < 2:
        return {
            "available": False,
            "message": "At least two clusters are required.",
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None,
            "clusters": cluster_count,
            "samples": sample_count
        }

    if cluster_count >= sample_count:
        return {
            "available": False,
            "message": (
                "Cluster quality metrics require fewer clusters "
                "than samples."
            ),
            "silhouette_score": None,
            "davies_bouldin_index": None,
            "calinski_harabasz_index": None,
            "clusters": cluster_count,
            "samples": sample_count
        }

    return {
        "available": True,
        "message": "Cluster quality metrics calculated successfully.",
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
        ),
        "clusters": int(cluster_count),
        "samples": int(sample_count)
    }