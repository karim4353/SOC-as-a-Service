# Placeholder autoencoder training using sklearn PCA as simple anomaly mapper
import numpy as np
from sklearn.decomposition import PCA
import joblib
X = np.random.randn(500,10)
model = PCA(n_components=5).fit(X)
joblib.dump(model,'ueba/models/ae_model.pkl')
print('Trained AE (PCA) model')
