import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

ATTACK_TYPES = ["Normal", "DoS", "Probe", "R2L", "U2R"]
FEATURE_COUNT = 10

_rng = np.random.default_rng(42)


def _generate_training_data():
    n = 1000
    X = _rng.uniform(0, 1, (n, FEATURE_COUNT))
    labels = _rng.choice(ATTACK_TYPES, n, p=[0.5, 0.2, 0.15, 0.1, 0.05])
    # Make anomalous classes have higher feature values
    for i, label in enumerate(labels):
        if label != "Normal":
            X[i] += _rng.uniform(0.3, 0.7, FEATURE_COUNT)
    X = np.clip(X, 0, 1)
    return X, labels


X_train, y_train = _generate_training_data()

isolation_forest = IsolationForest(contamination=0.2, random_state=42)
isolation_forest.fit(X_train)

le = LabelEncoder()
y_encoded = le.fit_transform(y_train)
random_forest = RandomForestClassifier(n_estimators=50, random_state=42)
random_forest.fit(X_train, y_encoded)


def predict(features: list) -> tuple[bool, str]:
    x = np.array(features).reshape(1, -1)
    is_anomaly = isolation_forest.predict(x)[0] == -1
    attack_idx = random_forest.predict(x)[0]
    attack_type = le.inverse_transform([attack_idx])[0]
    return is_anomaly, attack_type
