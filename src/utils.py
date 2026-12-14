
from pathlib import Path
import pandas as pd


# Dossier de sauvegarde des résultats
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = PROJECT_ROOT / "data" / "processed"


def save_results(results, filename):
    """Sauvegarder les résultats dans un fichier CSV."""

    RESULTS_PATH.mkdir(parents=True, exist_ok=True)

    file_path = RESULTS_PATH / filename

    results.to_csv(file_path, index=False)

    print(f"Résultats sauvegardés : {file_path}")
