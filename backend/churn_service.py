from pathlib import Path
import joblib
import json
import os

MODEL_DIR = "artifacts/commscom_rf_tuned"

class ChurnModel:
    def __init__(self):
        self.model = joblib.load(os.path.join(MODEL_DIR, "model.joblib"))
        with open(os.path.join(MODEL_DIR, "meta.json")) as f:
            self.meta = json.load(f)

    def predict(self, features: dict):
        # NOTE: features must match training schema
        X = [features[f] for f in self.meta["feature_columns"]]
        prob = self.model.predict_proba([X])[0][1]
        return prob
