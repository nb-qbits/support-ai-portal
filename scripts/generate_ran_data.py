import pandas as pd
import numpy as np
from datetime import date, timedelta
import random

# -------------------------
# Inputs
# -------------------------
CHURN_DATA_PATH = "data/telecom_customer_churn.xlsx"
OUTPUT_PATH = "data/ran_kpis.csv"

CELL_IDS = [
    "CELL_101A", "CELL_112B", "CELL_134C",
    "CELL_234A", "CELL_245B", "CELL_301C",
    "CELL_411A", "CELL_502B", "CELL_778C", "CELL_889D"
]

WINDOW_END = date(2024, 12, 7)
WINDOW_START = WINDOW_END - timedelta(days=6)

np.random.seed(42)

# -------------------------
# Load customers
# -------------------------
df = pd.read_excel(CHURN_DATA_PATH)
customer_ids = df["Customer ID"].unique()

rows = []

for cust_id in customer_ids:
    cell_id = random.choice(CELL_IDS)

    # Decide degradation bucket
    degradation_type = random.choices(
        ["healthy", "moderate", "severe"],
        weights=[0.6, 0.25, 0.15],
        k=1
    )[0]

    if degradation_type == "healthy":
        rsrp = np.random.normal(-90, 3)
        sinr = np.random.normal(15, 2)
        ho_fail = np.random.randint(0, 2)
        congestion = np.random.uniform(30, 60)
        pkt_loss = np.random.uniform(0.1, 0.6)

    elif degradation_type == "moderate":
        rsrp = np.random.normal(-100, 4)
        sinr = np.random.normal(8, 2)
        ho_fail = np.random.randint(3, 7)
        congestion = np.random.uniform(70, 85)
        pkt_loss = np.random.uniform(1.5, 3.0)

    else:  # severe
        rsrp = np.random.normal(-108, 3)
        sinr = np.random.normal(4, 1.5)
        ho_fail = np.random.randint(8, 15)
        congestion = np.random.uniform(85, 98)
        pkt_loss = np.random.uniform(3.0, 6.0)

    rows.append({
        "customer_id": cust_id,
        "cell_id": cell_id,
        "window_start": WINDOW_START.isoformat(),
        "window_end": WINDOW_END.isoformat(),
        "rsrp_avg": round(rsrp, 1),
        "sinr_avg": round(sinr, 1),
        "handover_failures": int(ho_fail),
        "congestion_pct": round(congestion, 1),
        "packet_loss_pct": round(pkt_loss, 2),
    })

ran_df = pd.DataFrame(rows)

ran_df.to_csv(OUTPUT_PATH, index=False)

print(f"✅ Generated RAN KPI data: {OUTPUT_PATH}")
print(ran_df.head())
