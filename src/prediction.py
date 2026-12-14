
def predict_cooler_condition(X, model):
    """Prédire l'état du Cooler avec Random Forest."""

    # Supprimer les features CE
    X_no_ce = X.drop(
        columns=[col for col in X.columns if col.startswith("CE_")]
    )

    # Effectuer la prédiction
    predictions = model.predict(X_no_ce)

    return predictions
