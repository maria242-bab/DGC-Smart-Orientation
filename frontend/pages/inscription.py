
import streamlit as st
import base64
from pathlib import Path


# ============================================================
# CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

ASSETS_DIR = BASE_DIR / "assets"

BACKGROUND_PATH = ASSETS_DIR / "background.jpg.jpeg"


# ============================================================
# IMAGE → BASE64
# ============================================================

def get_image_base64(image_path):

    if not image_path.exists():
        return None

    try:

        with open(
            image_path,
            "rb"
        ) as fichier:

            contenu = fichier.read()

        return base64.b64encode(
            contenu
        ).decode("utf-8")

    except Exception:

        return None


# ============================================================
# ARRIÈRE-PLAN
# ============================================================

def appliquer_background_inscription():

    background_img = get_image_base64(
        BACKGROUND_PATH
    )

    if not background_img:
        return

    st.markdown(
        f"""
        <style>

        .stApp {{

            background-image:
                linear-gradient(
                    rgba(7, 26, 51, 0.60),
                    rgba(7, 26, 51, 0.84)
                ),
                url(
                    "data:image/jpeg;base64,{background_img}"
                );

            background-size: cover;
            background-position: center;
            background-attachment: fixed;

        }}

        </style>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CÉLÉBRATION
# ============================================================

def afficher_celebration():

    st.balloons()

    # ========================================================
    # RÉCUPÉRATION DES INFORMATIONS DE L'UTILISATEUR
    # ========================================================

    user_info = st.session_state.get(
        "user_info",
        {}
    )

    nom = user_info.get(
        "nom",
        ""
    )

    prenom = user_info.get(
        "prenom",
        ""
    )

    genre = user_info.get(
        "genre",
        ""
    )


    # ========================================================
    # CHOIX CHAMPION / CHAMPIONNE
    # ========================================================

    if genre == "Une jeune fille":

        titre = "Félicitations championne !"

    else:

        titre = "Félicitations champion !"


    # ========================================================
    # MESSAGE DE FÉLICITATION
    # ========================================================

    st.success(
        f"""
        🎉 {titre}

        {prenom} {nom}

        pour votre admission au baccalauréat !

        Votre parcours d'orientation académique
        peut maintenant commencer.
        """
    )


    st.info(
        "➡️ Cliquez sur « Suivant » pour continuer."
    )


# ============================================================
# PAGE D'INSCRIPTION
# ============================================================

def afficher_inscription():

    appliquer_background_inscription()

    # ========================================================
    # TITRE
    # ========================================================

    st.title("Inscription")

    st.write(
        "Commencez votre parcours d'orientation académique."
    )

    st.divider()


    # ========================================================
    # SI INSCRIPTION TERMINÉE
    # ========================================================

    if st.session_state.get(
        "inscription_terminee",
        False
    ):

        afficher_celebration()

        return


    # ========================================================
    # INFORMATIONS
    # ========================================================

    st.subheader("👤 Vos informations")

    st.write(
        "Veuillez renseigner vos informations "
        "afin que nous puissions faire connaissance."
    )


    # ========================================================
    # FORMULAIRE
    # ========================================================

    with st.form(
        "formulaire_inscription"
    ):

        nom = st.text_input(
            "Nom *",
            placeholder="Votre nom"
        )

        prenom = st.text_input(
            "Prénom *",
            placeholder="Votre prénom"
        )

        genre = st.radio(
            "Vous êtes *",
            options=[
                "Une jeune fille",
                "Un jeune homme"
            ],
            horizontal=True
        )


        # ====================================================
        # INFORMATIONS COMPLÉMENTAIRES
        # ====================================================

        st.markdown(
            """
            <div class="form-section-title">
                Informations complémentaires
                <span>(facultatif)</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        telephone = st.text_input(
            "Téléphone",
            placeholder="+242 06 503 49 25"
        )

        email = st.text_input(
            "Email",
            placeholder="dgc@email.com"
        )


        # ====================================================
        # BOUTON
        # ====================================================

        submit = st.form_submit_button(
            "Commencer mon orientation ➡️",
            use_container_width=True
        )


    # ========================================================
    # VALIDATION
    # ========================================================

    if submit:

        nom_propre = nom.strip()

        prenom_propre = prenom.strip()

        telephone_propre = telephone.strip()

        email_propre = email.strip()


        # ====================================================
        # VALIDATION NOM
        # ====================================================

        if not nom_propre:

            st.error(
                "⚠️ Le nom est obligatoire."
            )

            return


        # ====================================================
        # VALIDATION PRÉNOM
        # ====================================================

        if not prenom_propre:

            st.error(
                "⚠️ Le prénom est obligatoire."
            )

            return


        # ====================================================
        # SAUVEGARDE
        # ====================================================

        st.session_state["user_info"] = {

            "nom": nom_propre,

            "prenom": prenom_propre,

            "genre": genre,

            "telephone": telephone_propre,

            "email": email_propre

        }


        # ====================================================
        # INSCRIPTION TERMINÉE
        # ====================================================

        st.session_state[
            "inscription_terminee"
        ] = True

        st.session_state[
            "orientation_started"
        ] = True


        st.rerun()

