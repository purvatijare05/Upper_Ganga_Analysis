import geopandas as gpd
import pandas as pd

from DataProcessing import data_preprocessing, feature_engineering
from model2 import scale_features, kmeans_clustering, hierarchical_clustering, dbscan_clustering

def main():
    # Load dataset
    gdf = gpd.read_file(r"data/upper_ganga.shp")  # or "upper_ganga.csv"
    
    # Preprocessing + Feature Engineering
    gdf = data_preprocessing(gdf)
    gdf = feature_engineering(gdf)

    # Select features
    feature_cols = ["Elv_mean", "Slope_mean", "Area_to_Slope", "Volume_Index"]

    # Scale features
    X_scaled, scaler = scale_features(gdf, feature_cols)

    # K-Means clustering
    gdf, best_k = kmeans_clustering(X_scaled, gdf)

    # Hierarchical clustering
    gdf = hierarchical_clustering(X_scaled, gdf, n_clusters=best_k)

    # DBSCAN clustering
    gdf = dbscan_clustering(X_scaled, gdf)

    # Save results
    gdf.to_file("upper_ganga_clustered.shp")
    gdf.to_csv("upper_ganga_clustered.csv", index=False)

    print("✅ Model building and clustering completed. Results saved.")

if __name__ == "__main__":
    main()
