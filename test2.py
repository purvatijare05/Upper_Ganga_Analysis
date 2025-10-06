import pandas as pd
from model2 import scale_features, kmeans_clustering

def test_kmeans():
    # Create dummy data
    data = {
        "Elv_mean": [4500, 4700, 5100, 6000],
        "Slope_mean": [10, 15, 20, 30],
        "Area_to_Slope": [2.5, 3.1, 1.8, 0.9],
        "Volume_Index": [100, 200, 150, 400]
    }
    df = pd.DataFrame(data)

    # Scale
    X_scaled, _ = scale_features(df, df.columns)

    # Run KMeans
    df, best_k = kmeans_clustering(X_scaled, df, max_k=3)
    print(df)

if __name__ == "__main__":
    test_kmeans()
