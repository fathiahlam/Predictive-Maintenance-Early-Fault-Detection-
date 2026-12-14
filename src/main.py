
from pathlib import Path
import joblib
import pandas as pd

from preprocessing import prepare_dataset
from anomaly_detection import (
    detect_isolation_forest,
    detect_autoencoder
)
from prediction import predict_cooler_condition
from utils import save_results


# Chemin du projet
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Charger les modèles sauvegardés
models = joblib.load(
    PROJECT_ROOT / "models" / "industrial_ai_models.pkl"
)

# Charger et préparer les données
X, profile = prepare_dataset()

# Détection avec Isolation Forest
if_predictions = detect_isolation_forest(
    X,
    models["isolation_forest"],
    models["scaler_if"]
)

# Détection avec Autoencoder
ae_predictions, ae_errors = detect_autoencoder(
    X,
    models["autoencoder"],
    models["scaler_ae"],
    models["threshold_ae"]
)

# Prédiction avec Random Forest
rf_predictions = predict_cooler_condition(
    X,
    models["random_forest"]
)

# Regrouper les résultats
results = pd.DataFrame({
    "Cycle_ID": range(1, len(X) + 1),
    "IsolationForest_Anomaly": if_predictions,
    "Autoencoder_Anomaly": ae_predictions,
    "Autoencoder_Error": ae_errors,
    "RandomForest_Cooler_Prediction": rf_predictions
})

# Sauvegarder les résultats
save_results(results, "industrial_ai_results.csv")

print("Pipeline exécuté avec succès !")
print("Nombre de cycles traités :", len(results))
