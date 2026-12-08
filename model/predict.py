import joblib
import numpy as np
import pandas as pd

from pathlib import Path
from tensorflow.keras.models import load_model


# ============================================================
# CONFIGURATION
# ============================================================

MODEL_DIR = Path(__file__).resolve().parent

MODEL_PATH = MODEL_DIR / "orientation_model.keras"

SEXE_ENCODER_PATH = MODEL_DIR / "sexe_encoder.pkl"

BAC_ENCODER_PATH = MODEL_DIR / "bac_encoder.pkl"

FILIERE_ENCODER_PATH = MODEL_DIR / "label_encoder.pkl"

SCALER_PATH = MODEL_DIR / "scaler.pkl"

FEATURES_PATH = MODEL_DIR / "feature_columns.pkl"


# ============================================================
# CHARGEMENT DU MODÈLE
# ============================================================

def charger_modele():

    if not MODEL_PATH.exists():

        raise FileNotFoundError(
            f"Modèle introuvable : {MODEL_PATH}"
        )

    return load_model(MODEL_PATH)


# ============================================================
# CHARGEMENT DES DONNÉES
# ============================================================

def charger_donnees():

    fichiers = [
        SEXE_ENCODER_PATH,
        BAC_ENCODER_PATH,
        FILIERE_ENCODER_PATH,
        SCALER_PATH,
        FEATURES_PATH
    ]

    for fichier in fichiers:

        if not fichier.exists():

            raise FileNotFoundError(
                f"Fichier introuvable : {fichier}"
            )

    return (
        joblib.load(SEXE_ENCODER_PATH),
        joblib.load(BAC_ENCODER_PATH),
        joblib.load(FILIERE_ENCODER_PATH),
        joblib.load(SCALER_PATH),
        joblib.load(FEATURES_PATH)
    )


# ============================================================
# GÉNÉRATION DES JUSTIFICATIONS
# ============================================================

def generer_raisons(profil, filiere):

    raisons = []

    bac = str(
        profil.get(
            "bac",
            ""
        )
    )

    math = float(
        profil.get(
            "math",
            0
        )
    )

    programmation = float(
        profil.get(
            "programmation",
            0
        )
    )

    intelligence_artificielle = float(
        profil.get(
            "intelligence_artificielle",
            0
        )
    )

    robotique = float(
        profil.get(
            "robotique",
            0
        )
    )

    electronique = float(
        profil.get(
            "electronique",
            0
        )
    )

    resolution_problemes = float(
        profil.get(
            "resolution_problemes",
            0
        )
    )

    innovation = float(
        profil.get(
            "innovation",
            0
        )
    )

    travail_equipe = float(
        profil.get(
            "travail_equipe",
            0
        )
    )

    # --------------------------------------------------------
    # BAC
    # --------------------------------------------------------

    if bac:

        raisons.append(
            f"Votre BAC ({bac}) a été pris en compte "
            "dans l'analyse de votre profil."
        )

    # --------------------------------------------------------
    # MATHÉMATIQUES
    # --------------------------------------------------------

    if math >= 14:

        raisons.append(
            "Vos résultats en mathématiques sont favorables."
        )

    elif math >= 10:

        raisons.append(
            "Votre niveau en mathématiques est compatible "
            "avec plusieurs parcours."
        )

    # --------------------------------------------------------
    # PROGRAMMATION
    # --------------------------------------------------------

    if programmation >= 4:

        raisons.append(
            "Vous présentez un fort intérêt "
            "pour la programmation."
        )

    # --------------------------------------------------------
    # IA
    # --------------------------------------------------------

    if intelligence_artificielle >= 4:

        raisons.append(
            "Votre intérêt pour l'intelligence artificielle "
            "renforce cette orientation."
        )

    # --------------------------------------------------------
    # ROBOTIQUE
    # --------------------------------------------------------

    if robotique >= 4:

        raisons.append(
            "Votre intérêt pour la robotique "
            "est favorable à une orientation technologique."
        )

    # --------------------------------------------------------
    # ÉLECTRONIQUE
    # --------------------------------------------------------

    if electronique >= 4:

        raisons.append(
            "Votre intérêt pour l'électronique "
            "a été pris en compte."
        )

    # --------------------------------------------------------
    # RÉSOLUTION DE PROBLÈMES
    # --------------------------------------------------------

    if resolution_problemes >= 4:

        raisons.append(
            "Votre capacité en résolution de problèmes "
            "correspond aux exigences de plusieurs "
            "filières techniques."
        )

    # --------------------------------------------------------
    # INNOVATION
    # --------------------------------------------------------

    if innovation >= 4:

        raisons.append(
            "Votre intérêt pour l'innovation "
            "renforce votre profil."
        )

    # --------------------------------------------------------
    # TRAVAIL EN ÉQUIPE
    # --------------------------------------------------------

    if travail_equipe >= 4:

        raisons.append(
            "Votre aptitude au travail en équipe "
            "est un atout pour cette orientation."
        )

    # --------------------------------------------------------
    # MESSAGE PAR DÉFAUT
    # --------------------------------------------------------

    if not raisons:

        raisons.append(
            "La recommandation tient compte de l'ensemble "
            "des informations disponibles dans votre profil."
        )

    return raisons[:5]


# ============================================================
# PRÉDICTION
# ============================================================

def predire(profil):

    modele = charger_modele()

    (
        sexe_encoder,
        bac_encoder,
        filiere_encoder,
        scaler,
        feature_columns
    ) = charger_donnees()

    # ========================================================
    # DATAFRAME
    # ========================================================

    df = pd.DataFrame([profil])

    # ========================================================
    # AJOUT DES VARIABLES ABSENTES
    # ========================================================

    for colonne in feature_columns:

        if colonne not in df.columns:

            df[colonne] = 0

    # ========================================================
    # ORDRE EXACT DES VARIABLES
    # ========================================================

    df = df[feature_columns].copy()

    # ========================================================
    # ENCODAGE SEXE
    # ========================================================

    df["sexe"] = sexe_encoder.transform(
        df["sexe"].astype(str)
    )

    # ========================================================
    # ENCODAGE BAC
    # ========================================================

    df["bac"] = bac_encoder.transform(
        df["bac"].astype(str)
    )

    # ========================================================
    # NUMÉRIQUE
    # ========================================================

    df = df.apply(
        pd.to_numeric,
        errors="coerce"
    )

    df = df.fillna(0)

    # ========================================================
    # NORMALISATION
    # ========================================================

    X_scaled = scaler.transform(df)

    # ========================================================
    # PRÉDICTION
    # ========================================================

    probabilites = modele.predict(
        X_scaled,
        verbose=0
    )[0]

    # ========================================================
    # FILIÈRE PRINCIPALE
    # ========================================================

    classe_predite = int(
        np.argmax(probabilites)
    )

    filiere = filiere_encoder.inverse_transform(
        [classe_predite]
    )[0]

    confiance = float(
        probabilites[classe_predite] * 100
    )

    # ========================================================
    # TOP 3
    # ========================================================

    indices = np.argsort(
        probabilites
    )[::-1]

    recommandations = []

    for index in indices[:3]:

        nom_filiere = filiere_encoder.inverse_transform(
            [int(index)]
        )[0]

        score = float(
            probabilites[index] * 100
        )

        recommandations.append(
            {
                "filiere": nom_filiere,
                "confiance": round(
                    score,
                    2
                )
            }
        )

    # ========================================================
    # JUSTIFICATIONS
    # ========================================================

    raisons = generer_raisons(
        profil,
        filiere
    )

    # ========================================================
    # RÉSULTAT
    # ========================================================

    return {

        "filiere": filiere,

        "confiance": round(
            confiance,
            2
        ),

        "recommandations":
            recommandations,

        "raisons":
            raisons
    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    profil_test = {

        "age": 20,
        "sexe": "Féminin",
        "bac": "D",

        "math": 15,
        "physique": 14,
        "chimie": 13,
        "francais": 14,
        "anglais": 15,
        "sciences_naturelles": 14,

        "programmation": 5,
        "intelligence_artificielle": 5,
        "robotique": 4,
        "electronique": 3,

        "maintenance_industrielle": 2,
        "telecommunications": 3,
        "cybersecurite": 4,
        "administration_reseau": 3,

        "construction": 1,
        "architecture": 1,

        "finance": 2,
        "comptabilite": 2,
        "gestion": 3,
        "commerce": 3,
        "marketing_digital": 4,
        "relation_client": 3,

        "logistique": 2,
        "transport": 1,

        "travail_equipe": 5,
        "resolution_problemes": 5,
        "innovation": 5,
        "leadership": 4,
        "entrepreneuriat": 4
    }

    resultat = predire(profil_test)

    print(
        "\nFilière :",
        resultat["filiere"]
    )

    print(
        "Confiance :",
        resultat["confiance"]
    )

    print("\nPourquoi :")

    for raison in resultat["raisons"]:

        print(
            "✓",
            raison
        )

    print("\nTop 3 :")

    for recommandation in resultat[
        "recommandations"
    ]:

        print(
            recommandation["filiere"],
            "→",
            recommandation["confiance"],
            "%"
        )