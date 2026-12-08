
import joblib
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "orientation_model.pkl"


# ============================================================
# CHARGEMENT DU MODÈLE
# ============================================================

def charger_modele():

    if not MODEL_PATH.exists():

        raise FileNotFoundError(
            f"❌ Modèle introuvable : {MODEL_PATH}"
        )

    try:

        model = joblib.load(
            MODEL_PATH
        )

        return model

    except Exception as erreur:

        raise RuntimeError(
            f"❌ Impossible de charger le modèle : {erreur}"
        )


# ============================================================
# TEST DU MODULE
# ============================================================

if __name__ == "__main__":

    try:

        modele = charger_modele()

        print(
            "✅ Modèle d'orientation chargé avec succès."
        )

        print(
            f"📁 Modèle : {MODEL_PATH}"
        )

        print(
            f"🧠 Type du modèle : {type(modele).__name__}"
        )

    except Exception as erreur:

        print(erreur)

