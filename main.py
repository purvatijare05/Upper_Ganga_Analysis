import os
import pandas as pd
from gen_csv import CreateCSV
from DataProcessing import data_preprocessing, feature_engineering
from analysis import DataAnalysis
from HypothesisTesting import HypothesisTester
from model import VolumePredictionModel

# === Step 1: Check if CSV exists ===
csv_path = "UpperGangaBasinData.csv"

if not os.path.exists(csv_path):
    print("CSV not found. Creating it from shapefile...")
    CreateCSV()
else:
    print("CSV already exists. Loading...")

# === Step 2: Load Data ===
df = pd.read_csv(csv_path)

# === Step 3: Preprocess and Feature Engineer ===
df = data_preprocessing(df)
df = feature_engineering(df, add_binning=False)  # Set True if you want Elevation_Class

# === Optional: Run Analysis ===
# analyser = DataAnalysis(df)
# analyser.univariate()                        # analyser.univariate("Elv_mean") for single column
# analyser.multivariate.heatmap()
# analyser.multivariate.pairplot()
# analyser.multivariate.slope_vs_volume()

# === Optional: Run Hypothesis Tests ===
# tester = HypothesisTester(df)
# tester.test_elevation_vs_volume()
# tester.test_lowElev_highSlope_vs_volume()

# === Step 4: Model Training or Loading ===
model = VolumePredictionModel()

model_path = "volume_model.pkl"
if not os.path.exists(model_path):
    print("Model not found. Training and saving new model...")
    model.train_model(df)
else:
    print("Pre-trained model found. Loading...")
    model.load_model()

# === Step 5: Predict Volume for a Hypothetical Lake ===
# Example input: elevation=5300, slope=4.5, lat=30.2, lon=78.3
volume = model.predict_volume(5013, 21, 30.249, 79.763)
print(f"\nPredicted Volume: {volume:.2f}")
