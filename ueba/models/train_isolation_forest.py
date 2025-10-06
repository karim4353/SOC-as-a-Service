"""Train IsolationForest on synthetic login features."""
import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

X = np.random.randn(500,4)
model = IsolationForest(n_estimators=50,random_state=42).fit(X)
joblib.dump(model,'ueba/models/if_model.pkl')
print('Trained IF model')
