import pandas as pd
import joblib

from pathlib import Path
from sklearn.preprocessing import LabelEncoder, StandardScaler


# ============================================================
# CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_FILE = BASE_DIR / "dataset" / "students.csv"

MODEL_DIR = BASE_DIR / "model"

MODEL_DIR.mkdir(
    parents=True,
    exist_ok=True
)

SCALER_FILE = MODEL_DIR / "scaler.pkl"
SEXE_ENCODER_FILE = MODEL_DIR / "sexe_encoder.pkl"
BAC_ENCODER_FILE = MODEL_DIR / "bac_encoder.pkl"
FILIERE_ENCODER_FILE = MODEL_DIR / "label_encoder.pkl"
FEATURES_FILE = MODEL_DIR / "feature_columns.pkl"


# ============================================================
# VARIABLES UTILISÉES PAR LE MODÈLE
# ============================================================

FEATURE_COLUMNS = [

    # -------------------------
    # Informations personnelles
    # -------------------------

    "age",
    "sexe",
    "bac",

    # -------------------------
    # Résultats scolaires
    # -------------------------

    "math",
    "physique",
    "chimie",
    "francais",
    "anglais",
    "sciences_naturelles",

    # -------------------------
    # Centres d'intérêt
    # -------------------------

    "programmation",
    "intelligence_artificielle",
    "robotique",
    "electronique",
    "maintenance_industrielle",
    "telecommunications",
    "cybersecurite",
    "administration_reseau",

    "construction",
    "architecture",

    "finance",
    "comptabilite",
    "gestion",
    "commerce",
    "marketing_digital",
    "relation_client",

    "logistique",
    "transport",

    # -------------------------
    # Qualités personnelles
    # -------------------------

    "travail_equipe",
    "resolution_problemes",
    "innovation",
    "leadership",
    "entrepreneuriat"
]


# ============================================================
# CIBLE
# ============================================================

TARGET_COLUMN = "filiere_recommandee"


# ============================================================
# CHARGEMENT DU DATASET
# ============================================================

def charger_dataset():

    if not DATASET_FILE.exists():

        raise FileNotFoundError(
            f"❌ Dataset introuvable : {DATASET_FILE}"
        )

    df = pd.read_csv(
        DATASET_FILE,
        encoding="utf-8"
    )

    return df


# ============================================================
# VÉRIFICATION DES COLONNES
# ============================================================

def verifier_colonnes(df):

    colonnes_requises = (
        FEATURE_COLUMNS
        + [TARGET_COLUMN]
    )

    colonnes_manquantes = [
        colonne
        for colonne in colonnes_requises
        if colonne not in df.columns
    ]

    if colonnes_manquantes:

        raise ValueError(
            "❌ Colonnes manquantes dans students.csv :\n"
            + ", ".join(colonnes_manquantes)
        )


# ============================================================
# PRÉPARATION DES DONNÉES
# ============================================================

def preparer_donnees():

    print("============================================")
    print("   PRÉPARATION DES DONNÉES DEEP LEARNING")
    print("============================================")

    # --------------------------------------------------------
    # Chargement
    # --------------------------------------------------------

    df = charger_dataset()

    print(
        f"\n✅ Dataset chargé : {len(df)} profils"
    )

    # --------------------------------------------------------
    # Vérification
    # --------------------------------------------------------

    verifier_colonnes(df)

    # --------------------------------------------------------
    # Suppression des lignes incomplètes
    # --------------------------------------------------------

    df = df.dropna(
        subset=FEATURE_COLUMNS + [TARGET_COLUMN]
    ).copy()

    print(
        f"✅ Profils utilisables : {len(df)}"
    )

    # --------------------------------------------------------
    # Variables d'entrée
    # --------------------------------------------------------

    X = df[FEATURE_COLUMNS].copy()

    y = df[TARGET_COLUMN].astype(str).copy()

    # ========================================================
    # ENCODAGE DU SEXE
    # ========================================================

    sexe_encoder = LabelEncoder()

    X["sexe"] = sexe_encoder.fit_transform(
        X["sexe"].astype(str)
    )

    # ========================================================
    # ENCODAGE DU BAC
    # ========================================================

    bac_encoder = LabelEncoder()

    X["bac"] = bac_encoder.fit_transform(
        X["bac"].astype(str)
    )

    # ========================================================
    # ENCODAGE DE LA FILIÈRE
    # ========================================================

    label_encoder = LabelEncoder()

    y_encoded = label_encoder.fit_transform(
        y
    )

    # ========================================================
    # CONVERSION NUMÉRIQUE
    # ========================================================

    X = X.apply(
        pd.to_numeric,
        errors="coerce"
    )

    if X.isna().any().any():

        colonnes_problematiques = X.columns[
            X.isna().any()
        ].tolist()

        raise ValueError(
            "❌ Certaines variables contiennent "
            "des valeurs non numériques : "
            + ", ".join(colonnes_problematiques)
        )

    # ========================================================
    # NORMALISATION
    # ========================================================

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    # ========================================================
    # SAUVEGARDE
    # ========================================================

    joblib.dump(
        sexe_encoder,
        SEXE_ENCODER_FILE
    )

    joblib.dump(
        bac_encoder,
        BAC_ENCODER_FILE
    )

    joblib.dump(
        label_encoder,
        FILIERE_ENCODER_FILE
    )

    joblib.dump(
        scaler,
        SCALER_FILE
    )

    joblib.dump(
        FEATURE_COLUMNS,
        FEATURES_FILE
    )

    # ========================================================
    # INFORMATIONS
    # ========================================================

    print("\n============================================")
    print("          PRÉPARATION TERMINÉE")
    print("============================================")

    print(
        f"\nNombre de variables : {len(FEATURE_COLUMNS)}"
    )

    print(
        f"Nombre de profils : {len(X_scaled)}"
    )

    print(
        f"Nombre de filières : "
        f"{len(label_encoder.classes_)}"
    )

    print("\nVariables utilisées :")

    for index, colonne in enumerate(
        FEATURE_COLUMNS,
        start=1
    ):

        print(
            f"{index:02d}. {colonne}"
        )

    print("\nFilières :")

    for index, filiere in enumerate(
        label_encoder.classes_
    ):

        print(
            f"{index} → {filiere}"
        )

    return (
        X_scaled,
        y_encoded,
        label_encoder
    )


# ============================================================
# EXÉCUTION DIRECTE
# ============================================================

if __name__ == "__main__":

    preparer_donnees()