import streamlit as st

from frontend.ui import appliquer_theme
from model.predict import predire


# ============================================================
# PAGE RECOMMANDATION
# ============================================================

def afficher_recommandation():

    appliquer_theme()

    # ========================================================
    # TITRE
    # ========================================================

    st.title("🤖 Recommandation Deep Learning")

    st.subheader(
        "Analyse intelligente de votre profil"
    )

    st.write(
        "Analyse globale de votre parcours académique, "
        "de vos centres d'intérêt et de vos qualités."
    )

    st.divider()

    # ========================================================
    # RÉCUPÉRATION DES INFORMATIONS
    # ========================================================

    age = st.session_state.get("age")
    sexe = st.session_state.get("sexe")
    bac = st.session_state.get("bac")

    math = st.session_state.get("math")
    physique = st.session_state.get("physique")
    chimie = st.session_state.get("chimie")
    francais = st.session_state.get("francais")
    anglais = st.session_state.get("anglais")
    sciences_naturelles = st.session_state.get(
        "sciences_naturelles"
    )

    centres_interet = st.session_state.get(
        "centres_interet_selectionnes",
        []
    )

    interets_niveaux = st.session_state.get(
        "interets_niveaux",
        {}
    )

    qualites_niveaux = st.session_state.get(
        "qualites_niveaux",
        {}
    )

    matieres_a_l_aise = st.session_state.get(
        "matieres_a_l_aise",
        []
    )

    # ========================================================
    # CONSTRUCTION DU PROFIL
    # ========================================================

    profil = {

        "age": age if age is not None else 18,

        "sexe": sexe if sexe else "Féminin",

        "bac": bac if bac else "D",

        "math": math if math is not None else 0,

        "physique": physique if physique is not None else 0,

        "chimie": chimie if chimie is not None else 0,

        "francais": francais if francais is not None else 0,

        "anglais": anglais if anglais is not None else 0,

        "sciences_naturelles":
            sciences_naturelles
            if sciences_naturelles is not None
            else 0,

        # ====================================================
        # CENTRES D'INTÉRÊT
        # ====================================================

        "programmation":
            interets_niveaux.get(
                "Programmation",
                0
            ),

        "intelligence_artificielle":
            interets_niveaux.get(
                "Intelligence artificielle",
                0
            ),

        "robotique":
            interets_niveaux.get(
                "Robotique",
                0
            ),

        "electronique":
            interets_niveaux.get(
                "Électronique",
                0
            ),

        "maintenance_industrielle":
            interets_niveaux.get(
                "Maintenance industrielle",
                0
            ),

        "telecommunications":
            interets_niveaux.get(
                "Télécommunications",
                0
            ),

        "cybersecurite":
            interets_niveaux.get(
                "Cybersécurité",
                0
            ),

        "administration_reseau":
            interets_niveaux.get(
                "Administration réseau",
                0
            ),

        "construction":
            interets_niveaux.get(
                "Construction",
                0
            ),

        "architecture":
            interets_niveaux.get(
                "Architecture",
                0
            ),

        "finance":
            interets_niveaux.get(
                "Finance",
                0
            ),

        "comptabilite":
            interets_niveaux.get(
                "Comptabilité",
                0
            ),

        "gestion":
            interets_niveaux.get(
                "Gestion",
                0
            ),

        "commerce":
            interets_niveaux.get(
                "Commerce",
                0
            ),

        "marketing_digital":
            interets_niveaux.get(
                "Marketing digital",
                0
            ),

        "relation_client":
            interets_niveaux.get(
                "Relation client",
                0
            ),

        "logistique":
            interets_niveaux.get(
                "Logistique",
                0
            ),

        "transport":
            interets_niveaux.get(
                "Transport",
                0
            ),

        # ====================================================
        # QUALITÉS
        # ====================================================

        "travail_equipe":
            qualites_niveaux.get(
                "travail_equipe",
                0
            ),

        "resolution_problemes":
            qualites_niveaux.get(
                "resolution_problemes",
                0
            ),

        "innovation":
            qualites_niveaux.get(
                "innovation",
                0
            ),

        "leadership":
            qualites_niveaux.get(
                "leadership",
                0
            ),

        "entrepreneuriat":
            qualites_niveaux.get(
                "entrepreneuriat",
                0
            )
    }

    # ========================================================
    # PRÉDICTION
    # ========================================================

    if not st.session_state.get(
        "prediction_effectuee",
        False
    ):

        with st.spinner(
            "🤖 Analyse de votre profil..."
        ):

            try:

                resultat = predire(profil)

                st.session_state[
                    "resultat_recommandation"
                ] = resultat

                st.session_state[
                    "prediction_effectuee"
                ] = True

            except Exception as erreur:

                st.error(
                    "Une erreur est survenue lors de "
                    "l'analyse du profil."
                )

                st.error(str(erreur))

                return

    # ========================================================
    # RÉSULTAT
    # ========================================================

    resultat = st.session_state.get(
        "resultat_recommandation"
    )

    if not resultat:
        return

    filiere = resultat.get(
        "filiere",
        "Filière non déterminée"
    )

    confiance = resultat.get(
        "confiance",
        0
    )

    recommandations = resultat.get(
        "recommandations",
        []
    )

    # ========================================================
    # NOM DE L'ÉTUDIANT
    # ========================================================

    prenom = st.session_state.get(
        "prenom",
        ""
    )

    if prenom:

        st.success(
            f"🤖 Analyse terminée, {prenom} !"
        )

    else:

        st.success(
            "🤖 Analyse de votre profil terminée !"
        )

    # ========================================================
    # FILIÈRE RECOMMANDÉE
    # ========================================================

    st.header(
        "🎓 Filière recommandée"
    )

    st.subheader(
        filiere
    )

    st.metric(
        "🎯 Adéquation avec votre profil",
        f"{float(confiance):.2f}%"
    )

    st.progress(
        min(
            max(float(confiance) / 100, 0),
            1
        )
    )

    # ========================================================
    # POURQUOI CETTE RECOMMANDATION ?
    # ========================================================

    st.divider()

    st.subheader(
        "💡 Pourquoi cette recommandation ?"
    )

    raisons = []

    # BAC
    filieres_autorisees = st.session_state.get(
        "filieres_autorisees",
        []
    )

    if filiere in filieres_autorisees:

        raisons.append(
            "Votre BAC est compatible avec cette filière."
        )

    # MATHÉMATIQUES
    if math is not None and math >= 12:

        raisons.append(
            "Vos résultats en mathématiques sont favorables."
        )

    # PHYSIQUE
    if physique is not None and physique >= 12:

        raisons.append(
            "Vos résultats en physique sont favorables."
        )

    # CHIMIE
    if chimie is not None and chimie >= 12:

        raisons.append(
            "Vos résultats en chimie sont favorables."
        )

    # PROGRAMMATION
    programmation = interets_niveaux.get(
        "Programmation",
        0
    )

    if programmation >= 4:

        raisons.append(
            "Vous présentez un fort intérêt pour la programmation."
        )

    # IA
    intelligence_artificielle = interets_niveaux.get(
        "Intelligence artificielle",
        0
    )

    if intelligence_artificielle >= 4:

        raisons.append(
            "Votre intérêt pour l'intelligence artificielle "
            "renforce cette orientation."
        )

    # ROBOTIQUE
    robotique = interets_niveaux.get(
        "Robotique",
        0
    )

    if robotique >= 4:

        raisons.append(
            "Votre intérêt pour la robotique est favorable "
            "à cette orientation."
        )

    # RÉSOLUTION DE PROBLÈMES
    resolution = qualites_niveaux.get(
        "resolution_problemes",
        0
    )

    if resolution >= 4:

        raisons.append(
            "Votre capacité en résolution de problèmes "
            "correspond aux exigences de cette filière."
        )

    # TRAVAIL EN ÉQUIPE
    travail_equipe = qualites_niveaux.get(
        "travail_equipe",
        0
    )

    if travail_equipe >= 4:

        raisons.append(
            "Votre capacité à travailler en équipe "
            "est un atout pour cette orientation."
        )

    # INNOVATION
    innovation = qualites_niveaux.get(
        "innovation",
        0
    )

    if innovation >= 4:

        raisons.append(
            "Votre profil montre une bonne capacité "
            "d'innovation."
        )

    # ========================================================
    # AFFICHAGE DES RAISONS
    # ========================================================

    if raisons:

        for raison in raisons:

            st.write(
                f"✓ {raison}"
            )

    else:

        st.write(
            "✓ La recommandation est basée sur l'ensemble "
            "des informations fournies dans votre profil."
        )

    # ========================================================
    # TOP 3
    # ========================================================

    st.divider()

    st.subheader(
        "🏆 Top 3 des filières recommandées"
    )

    medailles = [
        "🥇",
        "🥈",
        "🥉"
    ]

    for position, recommandation in enumerate(
        recommandations[:3]
    ):

        nom_filiere = recommandation.get(
            "filiere",
            "Filière inconnue"
        )

        score = recommandation.get(
            "confiance",
            0
        )

        st.write(
            f"{medailles[position]} "
            f"**{nom_filiere}** — "
            f"{float(score):.2f}%"
        )

    # ========================================================
    # SAUVEGARDE
    # ========================================================

    st.session_state[
        "filiere_recommandee"
    ] = filiere

    st.session_state[
        "recommandation_terminee"
    ] = True