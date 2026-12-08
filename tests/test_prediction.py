import sys
from pathlib import Path

# Ajouter le dossier racine du projet au chemin Python
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from model.predict import predire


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

    "programmation": 18,
    "intelligence_artificielle": 17,
    "robotique": 16,
    "electronique": 12,
    "maintenance_industrielle": 10,
    "telecommunications": 13,
    "cybersecurite": 16,
    "administration_reseau": 14,

    "construction": 8,
    "architecture": 9,

    "finance": 10,
    "comptabilite": 9,
    "gestion": 12,
    "commerce": 11,
    "marketing_digital": 15,
    "relation_client": 13,

    "logistique": 9,
    "transport": 8,

    "travail_equipe": 16,
    "resolution_problemes": 18,
    "innovation": 17,
    "leadership": 14,
    "entrepreneuriat": 15
}


print("============================================")
print("       TEST DE PRÉDICTION")
print("============================================")

resultat = predire(profil_test)

print(
    f"\nFilière recommandée : "
    f"{resultat['filiere']}"
)

print(
    f"Confiance : "
    f"{resultat['confiance']}%"
)

print("\nTop 3 recommandations :")

for i, recommandation in enumerate(
    resultat["recommandations"],
    start=1
):

    print(
        f"{i}. "
        f"{recommandation['filiere']} "
        f"({recommandation['confiance']}%)"
    )