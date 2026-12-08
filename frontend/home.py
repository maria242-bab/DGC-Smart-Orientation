import streamlit as st

from frontend.ui import (
    appliquer_theme,
    appliquer_background_accueil,
    get_image_base64,
    LOGO_PATH
)


# ============================================================
# PAGE D'ACCUEIL
# ============================================================

def afficher_home():

    # ========================================================
    # THÈME
    # ========================================================

    appliquer_theme()

    # ========================================================
    # ARRIÈRE-PLAN
    # ========================================================

    appliquer_background_accueil()

    # ========================================================
    # LOGO DGC
    # ========================================================

    logo_base64 = get_image_base64(LOGO_PATH)

    if logo_base64:
        st.image(
            f"data:image/png;base64,{logo_base64}",
            width=130
        )
    else:
        st.warning("Logo DGC introuvable.")

    # ========================================================
    # TITRE PRINCIPAL
    # ========================================================

    st.title("DGC Smart Orientation")

    st.subheader("Votre avenir commence ici")

    st.write(
        "Découvrez la filière qui correspond le mieux à "
        "votre profil académique, vos centres d'intérêt "
        "et vos ambitions."
    )

    st.divider()

    # ========================================================
    # MESSAGE DE BIENVENUE
    # ========================================================

    st.header("Bienvenue sur DGC Smart Orientation")

    st.write(
        "Une plateforme intelligente pour vous accompagner "
        "dans le choix de votre orientation académique."
    )

    st.write(
        "Grâce à votre parcours scolaire, vos résultats et "
        "vos centres d'intérêt, notre système vous proposera "
        "les filières les plus adaptées à votre profil."
    )

    st.divider()

    # ========================================================
    # LES 3 ÉTAPES
    # ========================================================

    st.subheader("Votre parcours d'orientation")

    col1, col2, col3 = st.columns(3)

    # --------------------------------------------------------
    # PARCOURS ACADÉMIQUE
    # --------------------------------------------------------

    with col1:

        st.subheader("📚 Votre parcours")

        st.write(
            "Renseignez votre parcours académique afin de "
            "permettre une analyse personnalisée."
        )

    # --------------------------------------------------------
    # CENTRES D'INTÉRÊT
    # --------------------------------------------------------

    with col2:

        st.subheader("❤️ Vos intérêts")

        st.write(
            "Indiquez les domaines qui vous passionnent "
            "et correspondent à vos aspirations."
        )

    # --------------------------------------------------------
    # INTELLIGENCE ARTIFICIELLE
    # --------------------------------------------------------

    with col3:

        st.subheader("🤖 Intelligence artificielle")

        st.write(
            "Notre système analyse votre profil pour vous "
            "proposer une orientation adaptée."
        )

    st.divider()

    # ========================================================
    # MESSAGE FINAL
    # ========================================================

    st.success(
        "🚀 Votre avenir commence ici !\n\n"
        "Prenez quelques minutes pour compléter votre profil "
        "et découvrez les filières qui correspondent le mieux "
        "à votre potentiel."
    )