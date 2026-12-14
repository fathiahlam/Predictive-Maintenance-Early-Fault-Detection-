
import numpy as np


def detect_isolation_forest(X, model, scaler):
    """Détecter les anomalies avec Isolation Forest."""

    X_scaled = scaler.transform(X)

    predictions = model.predict(X_scaled)

    # 1 = normal, -1 = anomalie
    anomalies = (predictions == -1).astype(int)

    return anomalies


def detect_autoencoder(X, model, scaler, threshold):
    """Détecter les anomalies avec l'Autoencoder."""

    # Supprimer les features CE
    X_no_ce = X.drop(
        columns=[col for col in X.columns if col.startswith("CE_")]
    )

    # Normaliser les données
    X_scaled = scaler.transform(X_no_ce)

    # Reconstruire les données
    reconstructed = model.predict(X_scaled)

    # Calculer l'erreur de reconstruction
    errors = np.mean(
        (X_scaled - reconstructed) ** 2,
        axis=1
    )

    # Détecter les anomalies
    anomalies = (errors > threshold).astype(int)

    return anomalies, errors
