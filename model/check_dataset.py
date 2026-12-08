import pandas as pd
from pathlib import Path
import json


# ============================================================
# CHEMINS DU PROJET
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_FILE = BASE_DIR / "dataset" / "students.csv"

RULES_FILE = BASE_DIR / "dataset" / "rules.json"


# ============================================================
# CHARGEMENT DATASET
# ============================================================

def charger_dataset():

    if not DATASET_FILE.exists():

        raise FileNotFoundError(
            f"❌ Le fichier students.csv est introuvable : "
            f"{DATASET_FILE}"
        )


    try:

        return pd.read_csv(
            DATASET_FILE
        )


    except Exception as erreur:

        raise RuntimeError(
            f"❌ Impossible de lire students.csv : {erreur}"
        )


# ============================================================
# CHARGEMENT RULES
# ============================================================

def charger_regles():

    if not RULES_FILE.exists():

        print(
            "⚠️ Le fichier rules.json est introuvable."
        )

        return None


    try:

        with open(
            RULES_FILE,
            "r",
            encoding="utf-8"
        ) as fichier:

            return json.load(fichier)


    except json.JSONDecodeError:

        print(
            "❌ Le fichier rules.json contient "
            "une erreur de format JSON."
        )

        return None


    except Exception as erreur:

        print(
            f"❌ Erreur lors du chargement de rules.json : {erreur}"
        )

        return None


# ============================================================
# VÉRIFICATION
# ============================================================

def verifier_dataset():

    print("============================================")
    print("       VÉRIFICATION DU DATASET")
    print("============================================")


    # ========================================================
    # CHARGEMENT
    # ========================================================

    df = charger_dataset()


    print(
        f"\n📁 Fichier : {DATASET_FILE}"
    )


    print(
        f"👥 Nombre de candidats : {len(df)}"
    )


    # ========================================================
    # DATASET VIDE
    # ========================================================

    if df.empty:

        print(
            "\n❌ ERREUR : le dataset est vide."
        )

        return False


    # ========================================================
    # APERÇU
    # ========================================================

    print("\n📋 Aperçu des données :")

    print(
        df.head(10).to_string(
            index=False
        )
    )


    # ========================================================
    # COLONNES
    # ========================================================

    print("\n📌 Colonnes du dataset :")

    for colonne in df.columns:

        print(
            f"  • {colonne}"
        )


    # ========================================================
    # COLONNES OBLIGATOIRES
    # ========================================================

    colonnes_obligatoires = [
        "age",
        "filiere_recommandee"
    ]


    print(
        "\n🔎 Vérification des colonnes obligatoires :"
    )


    colonnes_manquantes = []


    for colonne in colonnes_obligatoires:

        if colonne in df.columns:

            print(
                f"  ✅ {colonne}"
            )

        else:

            print(
                f"  ❌ {colonne} absente"
            )

            colonnes_manquantes.append(
                colonne
            )


    if colonnes_manquantes:

        print(
            "\n❌ Le dataset ne possède pas toutes "
            "les colonnes obligatoires."
        )

        return False


    # ========================================================
    # VALEURS MANQUANTES
    # ========================================================

    print("\n🔍 Valeurs manquantes :")


    valeurs_manquantes = df.isnull().sum()


    for colonne, nombre in valeurs_manquantes.items():

        if nombre > 0:

            print(
                f"  ⚠️ {colonne} : {nombre}"
            )

        else:

            print(
                f"  ✅ {colonne} : aucune"
            )


    # ========================================================
    # ÂGE
    # ========================================================

    print("\n🔎 Vérification des âges :")


    ages = pd.to_numeric(
        df["age"],
        errors="coerce"
    )


    ages_non_numeriques = ages.isna().sum()


    if ages_non_numeriques > 0:

        print(
            f"  ⚠️ {ages_non_numeriques} "
            "âge(s) non numérique(s)."
        )

    else:

        print(
            "  ✅ Tous les âges sont numériques."
        )


    ages_invalides = df[
        ages.notna()
        & (
            (ages < 16)
            | (ages > 30)
        )
    ]


    if len(ages_invalides) > 0:

        print(
            f"  ⚠️ {len(ages_invalides)} "
            "âge(s) hors limites 16-30."
        )

    else:

        print(
            "  ✅ Tous les âges numériques sont valides."
        )


    # ========================================================
    # FILIÈRES
    # ========================================================

    cible = "filiere_recommandee"


    print("\n🎓 Répartition des filières :")


    repartition = (
        df[cible]
        .dropna()
        .value_counts()
    )


    if repartition.empty:

        print(
            "  ❌ Aucune filière trouvée."
        )

        return False


    for filiere, nombre in repartition.items():

        print(
            f"  • {filiere} : {nombre} candidat(s)"
        )


    # ========================================================
    # RULES.JSON
    # ========================================================

    regles = charger_regles()


    if regles is not None:

        filieres_rules = set(
            regles.get(
                "filieres",
                {}
            ).keys()
        )


        filieres_dataset = set(
            repartition.index
        )


        filieres_inconnues = (
            filieres_dataset
            - filieres_rules
        )


        if filieres_inconnues:

            print(
                "\n⚠️ Filières présentes dans "
                "students.csv mais absentes de rules.json :"
            )


            for filiere in filieres_inconnues:

                print(
                    f"  • {filiere}"
                )


        else:

            print(
                "\n✅ Toutes les filières du dataset "
                "existent dans rules.json."
            )


    # ========================================================
    # DOUBLONS
    # ========================================================

    doublons = df.duplicated().sum()


    print("\n♻️ Doublons :")


    if doublons > 0:

        print(
            f"  ⚠️ {doublons} doublon(s) détecté(s)."
        )

    else:

        print(
            "  ✅ Aucun doublon."
        )


    # ========================================================
    # RÉSUMÉ
    # ========================================================

    print("\n============================================")
    print("                 RÉSUMÉ")
    print("============================================")


    print(
        f"👥 Candidats : {len(df)}"
    )


    print(
        f"📊 Variables : {len(df.columns)}"
    )


    print(
        f"🎓 Filières : {len(repartition)}"
    )


    print(
        f"♻️ Doublons : {doublons}"
    )


    print("============================================")


    return True


# ============================================================
# EXÉCUTION
# ============================================================

if __name__ == "__main__":

    try:

        resultat = verifier_dataset()


        if resultat:

            print(
                "\n✅ Dataset vérifié avec succès."
            )

        else:

            print(
                "\n❌ Le dataset nécessite des corrections."
            )


    except Exception as erreur:

        print(
            f"\n❌ Erreur : {erreur}"
        )