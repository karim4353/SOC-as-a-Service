from fastapi import FastAPI
import joblib, numpy as np
app = FastAPI()
try:
    if_model = joblib.load('ueba/models/if_model.pkl')
except Exception:
    if_model = None

@app.post('/score')
def score(payload: dict):
    features = np.array(payload.get('features',[])).reshape(1,-1)
    score = float(if_model.decision_function(features)[0]) if if_model is not None else 0.0
    return {'anomaly_score': score}

@app.get('/health')
def health():
    return {'status':'ok'}
