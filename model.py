import pandas as pd
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


class VolumePredictionModel:
    def __init__(self, model_path='volume_model.pkl'):
        self.model_path = model_path
        self.model = None

    def train_model(self, df):
        # Ensure relevant columns are numeric
        df['Reserve'] = pd.to_numeric(df['Reserve'], errors='coerce')
        df['Elv_mean'] = pd.to_numeric(df['Elv_mean'], errors='coerce')
        df['Slope_mean'] = pd.to_numeric(df['Slope_mean'], errors='coerce')
        df['Latitude'] = pd.to_numeric(df['Latitude'], errors='coerce')
        df['Longitude'] = pd.to_numeric(df['Longitude'], errors='coerce')

        # Drop rows with missing data
        df = df.dropna(subset=['Reserve', 'Elv_mean', 'Slope_mean', 'Latitude', 'Longitude'])

        # Features and target
        X = df[['Elv_mean', 'Slope_mean', 'Latitude', 'Longitude']]
        y = df['Reserve']

        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Train model
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)

        # Evaluate
        y_pred = self.model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        print(f"✅ Model trained successfully. MSE on test set: {mse:.2f}")

        # Save model
        joblib.dump(self.model, self.model_path)
        print(f"📦 Model saved as '{self.model_path}'")

    def load_model(self):
        if os.path.exists(self.model_path):
            self.model = joblib.load(self.model_path)
            print(f"📂 Loaded model from '{self.model_path}'")
        else:
            raise FileNotFoundError(f"Model file '{self.model_path}' not found. Please train it first.")

    def predict_volume(self, elv_mean, slope_mean, lat, lon):
        if self.model is None:
            self.load_model()
        input_df = pd.DataFrame([[elv_mean, slope_mean, lat, lon]],
                                columns=['Elv_mean', 'Slope_mean', 'Latitude', 'Longitude'])
        return self.model.predict(input_df)[0]
