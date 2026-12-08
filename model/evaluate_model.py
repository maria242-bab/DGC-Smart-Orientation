import pandas as pd
import joblib

from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    classification_report
)


# ============================================================
# CHEMINS DU PROJET
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_FILE = BASE_DIR / "dataset" / "students.csv"

MODEL_DIR = BASE_DIR / "model"

MODEL_FILE = MODEL_DIR / "orientation_model.pkl"
ENCODER_FILE = MODEL_DIR / "filiere_encoder.pkl"
ENCODERS_FILE = MODEL_DIR / "encoders.pkl"
FEATURES_FILE = MODEL_DIR / "feature_columns.pkl"


# ============================================================
# CONFIGURATION
# ============================================================

TARGET = "filiere_recommandee"


# ============================================================
# CHARGEMENT DU DATASET
# ============================================================

print("============================================")
print("         ÉVALUATION DU MODÈLE")
print("============================================")

print("\n📂 Chargement du dataset...")


if not DATASET_FILE.exists():

    raise FileNotFoundError(
        f"❌ Dataset introuvable : {DATASET_FILE}"
    )


df = pd.read_csv(
    DATASET_FILE
)


if df.empty:

    raise ValueError(
        "❌ Le dataset est vide."
    )


print(
    f"✅ Dataset chargé : {len(df)} lignes"
)


# ============================================================
# VÉRIFICATION DE LA CIBLE
# ============================================================

if TARGET not in df.columns:

    raise ValueError(
        "❌ La colonne "
        "'filiere_recommandee' "
        "est absente du dataset."
    )


# ============================================================
# CHARGEMENT DU MODÈLE
# ============================================================

print("\n🤖 Chargement du modèle...")


if not MODEL_FILE.exists():

    raise FileNotFoundError(
        f"❌ Modèle introuvable : {MODEL_FILE}\n"
        "Lance d'abord train_model.py."
    )


model = joblib.load(
    MODEL_FILE
)


print(
    "✅ Modèle chargé."
)


# ============================================================
# CHARGEMENT DE L'ENCODEUR DES FILIÈRES
# ============================================================

if not ENCODER_FILE.exists():

    raise FileNotFoundError(
        f"❌ Encodeur des filières introuvable : "
        f"{ENCODER_FILE}\n"
        "Lance d'abord train_model.py."
    )


filiere_encoder = joblib.load(
    ENCODER_FILE
)


# ============================================================
# CHARGEMENT DES ENCODEURS
# ============================================================

if not ENCODERS_FILE.exists():

    raise FileNotFoundError(
        f"❌ Encodeurs introuvables : "
        f"{ENCODERS_FILE}\n"
        "Lance d'abord train_model.py."
    )


encoders = joblib.load(
    ENCODERS_FILE
)


# ============================================================
# CHARGEMENT DES COLONNES
# ============================================================

if not FEATURES_FILE.exists():

    raise FileNotFoundError(
        f"❌ Colonnes du modèle introuvables : "
        f"{FEATURES_FILE}\n"
        "Lance d'abord train_model.py."
    )


feature_columns = joblib.load(
    FEATURES_FILE
)


# ============================================================
# NETTOYAGE
# ============================================================

print("\n🧹 Nettoyage des données...")

df = df.dropna()

if df.empty:

    raise ValueError(
        "❌ Aucune donnée exploitable après nettoyage."
    )


# ============================================================
# SÉPARATION X / Y
# ============================================================

X = df.drop(
    TARGET,
    axis=1
)

y = df[TARGET]


# ============================================================
# VÉRIFICATION DES COLONNES
# ============================================================

print("\n🔎 Vérification des colonnes...")


colonnes_manquantes = [
    colonne
    for colonne in feature_columns
    if colonne not in X.columns
]


if colonnes_manquantes:

    raise ValueError(
        "❌ Des colonnes utilisées par le modèle "
        "sont absentes du dataset : "
        + ", ".join(colonnes_manquantes)
    )


# Supprimer les colonnes supplémentaires éventuelles
# et conserver exactement celles utilisées lors de l'entraînement.

X = X[feature_columns]


# ============================================================
# ENCODAGE DES VARIABLES CATÉGORIELLES
# ============================================================

print("\n🔤 Encodage des variables...")


for colonne, encoder in encoders.items():

    if colonne not in X.columns:

        raise ValueError(
            f"❌ Colonne absente : {colonne}"
        )


    valeurs = X[colonne].astype(str)


    # Vérification des nouvelles catégories
    valeurs_inconnues = set(
        valeurs
    ) - set(
        encoder.classes_
    )


    if valeurs_inconnues:

        raise ValueError(
            f"❌ Nouvelles valeurs inconnues "
            f"dans la colonne '{colonne}' : "
            f"{valeurs_inconnues}"
        )


    X[colonne] = encoder.transform(
        valeurs
    )


# ============================================================
# ENCODAGE DE LA CIBLE
# ============================================================

print("\n🎯 Encodage de la cible...")


valeurs_cibles_inconnues = set(
    y.astype(str)
) - set(
    filiere_encoder.classes_
)


if valeurs_cibles_inconnues:

    raise ValueError(
        "❌ Filière(s) inconnue(s) dans le dataset : "
        + ", ".join(
            sorted(valeurs_cibles_inconnues)
        )
    )


y = filiere_encoder.transform(
    y.astype(str)
)


# ============================================================
# PRÉDICTIONS
# ============================================================

print("\n🔮 Génération des prédictions...")


prediction = model.predict(
    X
)


# ============================================================
# ÉVALUATION
# ============================================================

accuracy = accuracy_score(
    y,
    prediction
)


print("\n============================================")
print("             RÉSULTATS")
print("============================================")


print(
    f"\n🎯 Accuracy : "
    f"{accuracy * 100:.2f}%"
)


print(
    "\n📊 Rapport de classification :\n"
)


print(
    classification_report(
        y,
        prediction,
        target_names=filiere_encoder.classes_,
        zero_division=0
    )
)


# ============================================================
# RÉSUMÉ
# ============================================================

print("============================================")
print("                  RÉSUMÉ")
print("============================================")


print(
    f"👥 Nombre de profils évalués : {len(df)}"
)


print(
    f"📊 Nombre de variables : "
    f"{len(feature_columns)}"
)


print(
    f"🎓 Nombre de filières : "
    f"{len(filiere_encoder.classes_)}"
)


print(
    f"🎯 Accuracy : "
    f"{accuracy * 100:.2f}%"
)


print("============================================")