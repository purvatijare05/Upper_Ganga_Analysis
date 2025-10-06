import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.metrics import silhouette_score, davies_bouldin_score
import numpy as np

def scale_features(df, feature_cols):
    """Standardize the selected features for clustering."""
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[feature_cols])
    return X_scaled, scaler

def kmeans_clustering(X_scaled, df, max_k=10):
    """Perform K-Means, select best k by silhouette score."""
    inertias, sils = [], []
    K = range(2, max_k+1)

    for k in K:
        km = KMeans(n_clusters=k, n_init=20, random_state=42)
        labels = km.fit_predict(X_scaled)
        inertias.append(km.inertia_)
        sils.append(silhouette_score(X_scaled, labels))

    # Elbow + Silhouette plots
    plt.plot(K, inertias, marker="o")
    plt.title("Elbow Method (KMeans)")
    plt.show()

    plt.plot(K, sils, marker="o")
    plt.title("Silhouette Score (KMeans)")
    plt.show()

    best_k = K[np.argmax(sils)]
    print("Best k chosen:", best_k)

    final_kmeans = KMeans(n_clusters=best_k, n_init=50, random_state=42)
    df["cluster_kmeans"] = final_kmeans.fit_predict(X_scaled)

    return df, best_k

def hierarchical_clustering(X_scaled, df, n_clusters):
    """Agglomerative clustering."""
    agg = AgglomerativeClustering(n_clusters=n_clusters, linkage="ward")
    df["cluster_hier"] = agg.fit_predict(X_scaled)
    return df

def dbscan_clustering(X_scaled, df, eps=None, min_samples=None):
    """DBSCAN clustering with automatic eps if not provided."""
    if min_samples is None:
        min_samples = max(5, X_scaled.shape[1] + 1)

    if eps is None:
        from sklearn.neighbors import NearestNeighbors
        nbrs = NearestNeighbors(n_neighbors=min_samples).fit(X_scaled)
        distances, _ = nbrs.kneighbors(X_scaled)
        distances = np.sort(distances[:, -1])
        plt.plot(distances)
        plt.title("k-distance graph for DBSCAN")
        plt.show()
        eps = np.percentile(distances, 95)
        print("Using eps:", eps)

    db = DBSCAN(eps=eps, min_samples=min_samples)
    df["cluster_dbscan"] = db.fit_predict(X_scaled)

    return df
