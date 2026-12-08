
import streamlit as st
import json
from pathlib import Path

from frontend.ui import appliquer_theme


# ============================================================
# CONFIGURATION
# ============================================================

appliquer_theme()


BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "centres_interet.json"


print("Chemin JSON :", DATASET_PATH)
print("Existe :", DATASET_PATH.exists())


# ============================================================
# CHARGEMENT
# ============================================================

def charger_centres_interet():

    if not DATASET_PATH.exists():

        st.error(
            "❌ Le fichier centres_interet.json est introuvable."
        )

        st.info(
            f"📁 Chemin recherché : {DATASET_PATH}"
        )

        return None


    try:

        with open(
            DATASET_PATH,
            "r",
            encoding="utf-8"
        ) as fichier:

            return json.load(fichier)


    except json.JSONDecodeError:

        st.error(
            "❌ Le fichier centres_interet.json contient "
            "une erreur de format JSON."
        )

        return None


    except Exception as erreur:

        st.error(
            f"❌ Erreur lors du chargement : {erreur}"
        )

        return None


# ============================================================
# PAGE CENTRES D'INTÉRÊT
# ============================================================

def afficher_interests():

    data_interets = charger_centres_interet()


    if data_interets is None:

        st.stop()


    centres_interet = data_interets.get(
        "centres_interet",
        []
    )


    if not centres_interet:

        st.error(
            "❌ Aucun centre d'intérêt n'a été trouvé."
        )

        st.stop()


    # ========================================================
    # TITRE
    # ========================================================

    st.title(
        "❤️ Centres d'intérêt"
    )

    st.subheader(
        "Découvrez vos centres d'intérêt"
    )


    # ========================================================
    # INTRODUCTION
    # ========================================================

    st.info(
        "Vos centres d'intérêt et vos qualités personnelles "
        "permettent à DGC Smart Orientation de mieux comprendre "
        "votre profil et de vous proposer une filière adaptée."
    )


    # ========================================================
    # PRÉPARATION
    # ========================================================

    interets_noms = []

    interets_descriptions = {}


    for interet in centres_interet:

        nom = interet.get(
            "nom",
            ""
        ).strip()


        if nom:

            interets_noms.append(
                nom
            )

            interets_descriptions[nom] = (
                interet.get(
                    "description",
                    ""
                )
            )


    # ========================================================
    # CENTRES D'INTÉRÊT
    # ========================================================

    st.subheader(
        "💡 Quels sont vos centres d'intérêt ?"
    )


    interets_actuels = st.session_state.get(
        "centres_interet_selectionnes",
        []
    )


    interets_actuels = [

        interet

        for interet in interets_actuels

        if interet in interets_noms

    ]


    centres_selectionnes = st.multiselect(

        "Sélectionnez vos centres d'intérêt",

        options=interets_noms,

        default=interets_actuels,

        placeholder="Sélectionnez un ou plusieurs domaines..."

    )


    # ========================================================
    # NIVEAUX
    # ========================================================

    niveaux = {

        1: "Très faible",

        2: "Faible",

        3: "Moyen",

        4: "Bon",

        5: "Très bon"

    }


    niveaux_options = [
        1,
        2,
        3,
        4,
        5
    ]


    anciens_niveaux = st.session_state.get(
        "interets_niveaux",
        {}
    )


    interets_niveaux = {}


    if centres_selectionnes:

        st.subheader(
            "📊 Évaluez votre intérêt"
        )


        for interet in centres_selectionnes:

            valeur_actuelle = anciens_niveaux.get(
                interet,
                3
            )


            if valeur_actuelle not in niveaux_options:

                valeur_actuelle = 3


            niveau = st.select_slider(

                f"❤️ {interet}",

                options=niveaux_options,

                value=valeur_actuelle,

                format_func=lambda x: (
                    f"{x} - {niveaux[x]}"
                ),

                key=f"niveau_interet_{interet}"

            )


            interets_niveaux[interet] = niveau


            description = interets_descriptions.get(
                interet,
                ""
            )


            if description:

                st.caption(
                    description
                )


    else:

        st.info(
            "💡 Sélectionnez au moins un centre d'intérêt."
        )


    # ========================================================
    # QUALITÉS
    # ========================================================

    st.write("")


    st.subheader(
        "🌟 Vos qualités personnelles"
    )


    QUALITES = {

        "travail_equipe":
            "Travail en équipe",

        "resolution_problemes":
            "Résolution de problèmes",

        "innovation":
            "Innovation",

        "leadership":
            "Leadership",

        "entrepreneuriat":
            "Entrepreneuriat"

    }


    qualites_actuelles = st.session_state.get(
        "qualites_selectionnees",
        []
    )


    qualites_actuelles = [

        q

        for q in qualites_actuelles

        if q in QUALITES

    ]


    qualites_selectionnees = st.multiselect(

        "Quelles sont vos principales qualités ?",

        options=list(
            QUALITES.keys()
        ),

        default=qualites_actuelles,

        format_func=lambda x: QUALITES[x],

        placeholder="Sélectionnez une ou plusieurs qualités..."

    )


    # ========================================================
    # NIVEAUX DES QUALITÉS
    # ========================================================

    anciens_niveaux_qualites = st.session_state.get(
        "qualites_niveaux",
        {}
    )


    qualites_niveaux = {}


    if qualites_selectionnees:

        st.subheader(
            "📊 Évaluez vos qualités"
        )


        for qualite in qualites_selectionnees:

            valeur_actuelle = anciens_niveaux_qualites.get(
                qualite,
                3
            )


            if valeur_actuelle not in niveaux_options:

                valeur_actuelle = 3


            niveau = st.select_slider(

                f"⭐ {QUALITES[qualite]}",

                options=niveaux_options,

                value=valeur_actuelle,

                format_func=lambda x: (
                    f"{x} - {niveaux[x]}"
                ),

                key=f"niveau_qualite_{qualite}"

            )


            qualites_niveaux[qualite] = niveau


    else:

        st.info(
            "💡 Sélectionnez au moins une qualité personnelle."
        )


    # ========================================================
    # SAUVEGARDE
    # ========================================================

    st.session_state[
        "centres_interet_selectionnes"
    ] = centres_selectionnes


    st.session_state[
        "interets_niveaux"
    ] = interets_niveaux


    st.session_state[
        "qualites_selectionnees"
    ] = qualites_selectionnees


    st.session_state[
        "qualites_niveaux"
    ] = qualites_niveaux


    # ========================================================
    # COMPATIBILITÉ RECOMMANDATION
    # ========================================================

    st.session_state[
        "centres_interet"
    ] = centres_selectionnes


    st.session_state[
        "qualites"
    ] = [

        QUALITES[q]

        for q in qualites_selectionnees

    ]

