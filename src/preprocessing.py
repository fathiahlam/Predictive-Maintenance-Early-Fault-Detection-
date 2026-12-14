
from pathlib import Path
import pandas as pd


# Chemin principal du projet
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dossier contenant les données brutes
DATA_PATH = PROJECT_ROOT / "data" / "raw"


# Les 17 capteurs du dataset
SENSORS = [
    "PS1", "PS2", "PS3", "PS4", "PS5", "PS6",
    "EPS1", "FS1", "FS2",
    "TS1", "TS2", "TS3", "TS4", "VS1",
    "CE", "CP", "SE"
]


def load_profile():
    """Charger les informations sur l'état des composants."""

    profile = pd.read_csv(
        DATA_PATH / "profile.txt",
        sep="\t",
        header=None
    )

    profile.columns = [
        "Cooler_Condition",
        "Valve_Condition",
        "Pump_Leakage",
        "Accumulator_Pressure",
        "Stable_Flag"
    ]

    return profile


def extract_features():
    """Extraire les caractéristiques statistiques des capteurs."""

    features = {}

    for sensor in SENSORS:
        data = pd.read_csv(
            DATA_PATH / f"{sensor}.txt",
            sep="\t",
            header=None
        )

        features[f"{sensor}_mean"] = data.mean(axis=1)
        features[f"{sensor}_std"] = data.std(axis=1)
        features[f"{sensor}_min"] = data.min(axis=1)
        features[f"{sensor}_max"] = data.max(axis=1)
        features[f"{sensor}_median"] = data.median(axis=1)

    return pd.DataFrame(features)


def prepare_dataset():
    """Préparer les données et retourner les features et le profile."""

    X = extract_features()
    profile = load_profile()

    return X, profile
