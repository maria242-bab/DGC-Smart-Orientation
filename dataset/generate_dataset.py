import csv
import random
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_FILE = BASE_DIR / "students.csv"

NOMBRE_PROFILS = 1000

# Permet de reproduire exactement le même dataset
SEED = 42

random.seed(SEED)


# ============================================================
# VALEURS POSSIBLES
# ============================================================

SEXES = [
    "Masculin",
    "Féminin"
]


BAC_SERIES = [
    "A",
    "C",
    "D",
    "E",
    "F2",
    "F3",
    "G1",
    "G2"
]


FILIERES = [
    "Génie Logiciel",
    "Informatique et Automatisme Industriel",
    "Réseaux et Télécommunications",
    "Génie Industriel et Maintenance",
    "Génie Civil",
    "Comptabilité",
    "Banque et Finance",
    "Logistique et Transport",
    "Négociation et Digitalisation de la Relation Client"
]


# ============================================================
# COLONNES DU DATASET
# ============================================================

COLONNES = [

    # --------------------------------------------------------
    # Informations personnelles
    # --------------------------------------------------------

    "age",
    "sexe",
    "bac",

    # --------------------------------------------------------
    # Matières
    # --------------------------------------------------------

    "math",
    "physique",
    "chimie",
    "francais",
    "anglais",
    "sciences_naturelles",

    # --------------------------------------------------------
    # Centres d'intérêt
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # Qualités personnelles
    # --------------------------------------------------------

    "travail_equipe",
    "resolution_problemes",
    "innovation",
    "leadership",
    "entrepreneuriat",

    # --------------------------------------------------------
    # Variable cible
    # --------------------------------------------------------

    "filiere_recommandee"
]


# ============================================================
# PROFILS DES FILIÈRES
# ============================================================

PROFILS = {

    # ========================================================
    # GÉNIE LOGICIEL
    # ========================================================

    "Génie Logiciel": {

        "bacs": [
            "C",
            "D",
            "F2",
            "F3"
        ],

        "matieres": {
            "math": (3, 5),
            "physique": (2, 4),
            "chimie": (1, 3),
            "sciences_naturelles": (1, 3),
            "francais": (2, 4),
            "anglais": (3, 5)
        },

        "interets": {
            "programmation": (4, 5),
            "intelligence_artificielle": (3, 5),
            "cybersecurite": (3, 5),
            "robotique": (1, 3),
            "electronique": (1, 3),
            "telecommunications": (1, 3)
        },

        "qualites": {
            "resolution_problemes": (4, 5),
            "innovation": (4, 5),
            "travail_equipe": (3, 5),
            "entrepreneuriat": (2, 4)
        }
    },


    # ========================================================
    # INFORMATIQUE ET AUTOMATISME INDUSTRIEL
    # ========================================================

    "Informatique et Automatisme Industriel": {

        "bacs": [
            "C",
            "D",
            "E",
            "F2",
            "F3"
        ],

        "matieres": {
            "math": (4, 5),
            "physique": (4, 5),
            "chimie": (2, 4),
            "sciences_naturelles": (1, 3),
            "francais": (2, 4),
            "anglais": (2, 4)
        },

        "interets": {
            "programmation": (3, 5),
            "robotique": (4, 5),
            "electronique": (4, 5),
            "maintenance_industrielle": (3, 5),
            "telecommunications": (2, 4)
        },

        "qualites": {
            "resolution_problemes": (4, 5),
            "innovation": (3, 5),
            "travail_equipe": (3, 5)
        }
    },


    # ========================================================
    # RÉSEAUX ET TÉLÉCOMMUNICATIONS
    # ========================================================

    "Réseaux et Télécommunications": {

        "bacs": [
            "C",
            "D",
            "E",
            "F2",
            "F3"
        ],

        "matieres": {
            "math": (3, 5),
            "physique": (3, 5),
            "chimie": (1, 3),
            "sciences_naturelles": (1, 3),
            "francais": (2, 4),
            "anglais": (4, 5)
        },

        "interets": {
            "telecommunications": (4, 5),
            "cybersecurite": (4, 5),
            "administration_reseau": (4, 5),
            "electronique": (2, 4),
            "programmation": (2, 4)
        },

        "qualites": {
            "resolution_problemes": (4, 5),
            "travail_equipe": (3, 5),
            "innovation": (3, 5)
        }
    },


    # ========================================================
    # GÉNIE INDUSTRIEL ET MAINTENANCE
    # ========================================================

    "Génie Industriel et Maintenance": {

        "bacs": [
            "C",
            "D",
            "E",
            "F2",
            "F3"
        ],

        "matieres": {
            "math": (3, 5),
            "physique": (4, 5),
            "chimie": (2, 4),
            "sciences_naturelles": (1, 3),
            "francais": (2, 4),
            "anglais": (2, 4)
        },

        "interets": {
            "maintenance_industrielle": (4, 5),
            "robotique": (3, 5),
            "electronique": (3, 5),
            "construction": (1, 3)
        },

        "qualites": {
            "resolution_problemes": (4, 5),
            "travail_equipe": (3, 5),
            "innovation": (3, 5)
        }
    },


    # ========================================================
    # GÉNIE CIVIL
    # ========================================================

    "Génie Civil": {

        "bacs": [
            "C",
            "D",
            "E"
        ],

        "matieres": {
            "math": (4, 5),
            "physique": (4, 5),
            "chimie": (2, 4),
            "sciences_naturelles": (2, 4),
            "francais": (2, 4),
            "anglais": (2, 4)
        },

        "interets": {
            "construction": (4, 5),
            "architecture": (4, 5),
            "electronique": (1, 2)
        },

        "qualites": {
            "resolution_problemes": (4, 5),
            "innovation": (3, 5),
            "travail_equipe": (4, 5)
        }
    },


    # ========================================================
    # COMPTABILITÉ
    # ========================================================

    "Comptabilité": {

        "bacs": [
            "A",
            "G1",
            "G2"
        ],

        "matieres": {
            "math": (3, 5),
            "physique": (0, 2),
            "chimie": (0, 2),
            "sciences_naturelles": (0, 2),
            "francais": (4, 5),
            "anglais": (3, 5)
        },

        "interets": {
            "comptabilite": (4, 5),
            "finance": (3, 5),
            "gestion": (4, 5)
        },

        "qualites": {
            "travail_equipe": (3, 5),
            "leadership": (3, 5),
            "resolution_problemes": (3, 5)
        }
    },


    # ========================================================
    # BANQUE ET FINANCE
    # ========================================================

    "Banque et Finance": {

        "bacs": [
            "A",
            "D",
            "G2"
        ],

        "matieres": {
            "math": (4, 5),
            "physique": (0, 2),
            "chimie": (0, 2),
            "sciences_naturelles": (0, 2),
            "francais": (3, 5),
            "anglais": (3, 5)
        },

        "interets": {
            "finance": (4, 5),
            "gestion": (4, 5),
            "commerce": (2, 4)
        },

        "qualites": {
            "travail_equipe": (4, 5),
            "leadership": (3, 5),
            "entrepreneuriat": (3, 5),
            "innovation": (3, 5)
        }
    },


    # ========================================================
    # LOGISTIQUE ET TRANSPORT
    # ========================================================

    "Logistique et Transport": {

        "bacs": [
            "A",
            "D",
            "G1",
            "G2"
        ],

        "matieres": {
            "math": (2, 4),
            "physique": (1, 3),
            "chimie": (0, 2),
            "sciences_naturelles": (0, 2),
            "francais": (3, 5),
            "anglais": (3, 5)
        },

        "interets": {
            "logistique": (4, 5),
            "transport": (4, 5),
            "gestion": (3, 5)
        },

        "qualites": {
            "travail_equipe": (4, 5),
            "leadership": (3, 5),
            "resolution_problemes": (3, 5),
            "entrepreneuriat": (2, 4)
        }
    },


    # ========================================================
    # NÉGOCIATION ET DIGITALISATION DE LA RELATION CLIENT
    # ========================================================

    "Négociation et Digitalisation de la Relation Client": {

        "bacs": [
            "A",
            "G1",
            "G2"
        ],

        "matieres": {
            "math": (1, 3),
            "physique": (0, 2),
            "chimie": (0, 2),
            "sciences_naturelles": (0, 2),
            "francais": (4, 5),
            "anglais": (4, 5)
        },

        "interets": {
            "commerce": (4, 5),
            "marketing_digital": (4, 5),
            "relation_client": (4, 5),
            "gestion": (3, 5)
        },

        "qualites": {
            "travail_equipe": (4, 5),
            "leadership": (3, 5),
            "entrepreneuriat": (3, 5),
            "innovation": (3, 5)
        }
    }
}


# ============================================================
# FONCTION DE GÉNÉRATION D'UNE VALEUR
# ============================================================

def valeur_aleatoire(intervalle, defaut=(0, 2)):
    """
    Génère une valeur entière dans l'intervalle fourni.
    """

    minimum, maximum = intervalle

    return random.randint(
        minimum,
        maximum
    )


# ============================================================
# GÉNÉRATION D'UN PROFIL
# ============================================================

def generer_profil(filiere):

    profil = PROFILS[filiere]

    ligne = {}

    # --------------------------------------------------------
    # Informations personnelles
    # --------------------------------------------------------

    ligne["age"] = random.randint(
        16,
        25
    )

    ligne["sexe"] = random.choice(
        SEXES
    )

    ligne["bac"] = random.choice(
        profil["bacs"]
    )

    # --------------------------------------------------------
    # Matières
    # --------------------------------------------------------

    matieres = [
        "math",
        "physique",
        "chimie",
        "francais",
        "anglais",
        "sciences_naturelles"
    ]

    for matiere in matieres:

        intervalle = profil.get(
            "matieres",
            {}
        ).get(
            matiere,
            (0, 2)
        )

        ligne[matiere] = valeur_aleatoire(
            intervalle
        )

    # --------------------------------------------------------
    # Centres d'intérêt
    # --------------------------------------------------------

    interets = [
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
        "transport"
    ]

    for interet in interets:

        intervalle = profil.get(
            "interets",
            {}
        ).get(
            interet,
            (0, 2)
        )

        ligne[interet] = valeur_aleatoire(
            intervalle
        )

    # --------------------------------------------------------
    # Qualités personnelles
    # --------------------------------------------------------

    qualites = [
        "travail_equipe",
        "resolution_problemes",
        "innovation",
        "leadership",
        "entrepreneuriat"
    ]

    for qualite in qualites:

        intervalle = profil.get(
            "qualites",
            {}
        ).get(
            qualite,
            (1, 3)
        )

        ligne[qualite] = valeur_aleatoire(
            intervalle
        )

    # --------------------------------------------------------
    # Filière cible
    # --------------------------------------------------------

    ligne["filiere_recommandee"] = filiere

    return ligne


# ============================================================
# GÉNÉRATION DU DATASET
# ============================================================

def generer_dataset():

    print("=" * 60)
    print("GÉNÉRATION DU DATASET DGC SMART ORIENTATION")
    print("=" * 60)

    lignes = []

    # --------------------------------------------------------
    # Distribution équilibrée des profils
    # --------------------------------------------------------

    nombre_filieres = len(FILIERES)

    base = NOMBRE_PROFILS // nombre_filieres

    reste = NOMBRE_PROFILS % nombre_filieres

    for index, filiere in enumerate(FILIERES):

        nombre = base

        if index < reste:
            nombre += 1

        print(
            f"Création de {nombre} profils : {filiere}"
        )

        for _ in range(nombre):

            ligne = generer_profil(
                filiere
            )

            lignes.append(
                ligne
            )

    # --------------------------------------------------------
    # Mélange des profils
    # --------------------------------------------------------

    random.shuffle(
        lignes
    )

    # --------------------------------------------------------
    # Écriture du CSV
    # --------------------------------------------------------

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=COLONNES
        )

        writer.writeheader()

        writer.writerows(
            lignes
        )

    # --------------------------------------------------------
    # Statistiques
    # --------------------------------------------------------

    repartition = {}

    for ligne in lignes:

        filiere = ligne[
            "filiere_recommandee"
        ]

        repartition[filiere] = (
            repartition.get(
                filiere,
                0
            ) + 1
        )

    print()
    print("=" * 60)
    print("DATASET GÉNÉRÉ AVEC SUCCÈS")
    print("=" * 60)

    print(
        f"📁 Fichier : {OUTPUT_FILE}"
    )

    print(
        f"👥 Nombre de profils : {len(lignes)}"
    )

    print()
    print("Répartition des filières :")

    for filiere, nombre in repartition.items():

        print(
            f"  - {filiere} : {nombre}"
        )

    print()
    print("=" * 60)


# ============================================================
# EXÉCUTION
# ============================================================

if __name__ == "__main__":

    generer_dataset()