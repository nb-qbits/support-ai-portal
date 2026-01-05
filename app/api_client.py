import requests

def predict_churn(endpoint: str, record: dict):
    payload = {"records": [record]}
    resp = requests.post(endpoint, json=payload, timeout=15)

    if resp.status_code != 200:
        raise Exception(f"{resp.status_code} | {resp.text}")

    return resp.json()

def explain_churn(endpoint: str, record: dict):
    payload = {"records": [record]}
    resp = requests.post(endpoint, json=payload, timeout=15)
    resp.raise_for_status()
    return resp.json()

def summarize_churn(endpoint: str, payload: dict):
    resp = requests.post(endpoint, json=payload, timeout=20)
    resp.raise_for_status()
    return resp.json()
####ADDED####
def recommend_actions(endpoint: str, payload: dict):
    resp = requests.post(endpoint, json=payload, timeout=15)
    resp.raise_for_status()
    return resp.json()
def correlate_ran(endpoint: str, payload: dict):
    resp = requests.post(endpoint, json=payload, timeout=15)
    resp.raise_for_status()
    return resp.json()


def explain_churn_ran(endpoint: str, payload: dict):
    resp = requests.post(endpoint, json=payload, timeout=15)
    resp.raise_for_status()
    return resp.json()

def execute_mcp_action(endpoint: str, payload: dict):
    resp = requests.post(endpoint, json=payload, timeout=10)
    resp.raise_for_status()
    return resp.json()

def list_mcp_actions(endpoint: str):
    resp = requests.get(endpoint, timeout=10)
    resp.raise_for_status()
    return resp.json()
