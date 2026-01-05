from fastapi import FastAPI
from churn_service import ChurnModel

app = FastAPI()
model = ChurnModel()

@app.post("/churn/predict")
def churn_predict(payload: dict):
    customer_id = payload["customer_id"]

    # TEMP: feature lookup (replace with real store)
    features = lookup_customer_features(customer_id)

    prob = model.predict(features)

    return {
        "customer_id": customer_id,
        "churn_probability": prob,
        "risk_band": "High" if prob > 0.7 else "Medium",
        "model_version": model.meta.get("model_name", "rf_tuned_v1")
    }
