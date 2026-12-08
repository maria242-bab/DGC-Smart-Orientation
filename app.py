import streamlit as st
from pathlib import Path

from frontend.ui import (
    appliquer_theme,
    get_image_base64
)

from frontend.home import afficher_home
from frontend.pages.inscription import afficher_inscription
from frontend.pages.personal_info import afficher_personnal_info
from frontend.pages.academic_info import afficher_academic_info
from frontend.pages.interest import afficher_interests
from frontend.pages.recommendation import afficher_recommandation


# ============================================================
# CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="DGC Smart Orientation",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "logo_dgc.jpg.PNG"


# ============================================================
# INITIALISATION SESSION
# ============================================================

if "current_step" not in st.session_state:
    st.session_state["current_step"] = 0

if "orientation_started" not in st.session_state:
    st.session_state["orientation_started"] = False

if "inscription_terminee" not in st.session_state:
    st.session_state["inscription_terminee"] = False

if "user_info" not in st.session_state:
    st.session_state["user_info"] = {}


# ============================================================
# THÈME GLOBAL
# ============================================================

appliquer_theme()


# ============================================================
# ÉTAPES DE L'APPLICATION
# ============================================================

steps = [
    {
        "name": "Inscription",
        "icon": "📝"
    },
    {
        "name": "Accueil",
        "icon": "🏠"
    },
    {
        "name": "Informations personnelles",
        "icon": "👤"
    },
    {
        "name": "Profil académique",
        "icon": "📚"
    },
    {
        "name": "Centres d'intérêt",
        "icon": "❤️"
    },
    {
        "name": "Recommandation Deep Learning",
        "icon": "🤖"
    }
]


# ============================================================
# NAVIGATION
# ============================================================

def aller_etape_suivante():

    if st.session_state["current_step"] < len(steps) - 1:

        st.session_state["current_step"] += 1


def aller_etape_precedente():

    if st.session_state["current_step"] > 0:

        st.session_state["current_step"] -= 1


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    # --------------------------------------------------------
    # LOGO OFFICIEL DGC
    # --------------------------------------------------------

    if LOGO_PATH.exists():

        st.image(
            str(LOGO_PATH),
            width=95
        )

    else:

        st.warning(
            "Logo DGC introuvable."
        )

    # --------------------------------------------------------
    # NOM APPLICATION
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="sidebar-app-title">
            DGC Smart Orientation
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="sidebar-subtitle">
            Votre avenir commence ici
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # --------------------------------------------------------
    # PARCOURS
    # --------------------------------------------------------

    st.markdown(
        "### 🧭 Votre parcours"
    )

    st.markdown(
        """
        <div class="sidebar-description">
            Complétez progressivement votre profil afin
            d'obtenir une recommandation de filière
            adaptée à votre parcours.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # --------------------------------------------------------
    # PROGRESSION
    # --------------------------------------------------------

    current_step = st.session_state["current_step"]

    st.markdown(
        f"### Étape {current_step + 1} / {len(steps)}"
    )

    progression = (
        (current_step + 1)
        / len(steps)
    )

    st.progress(
        progression
    )

    # --------------------------------------------------------
    # LISTE DES ÉTAPES
    # --------------------------------------------------------

    st.markdown(
        "### 📋 Étapes"
    )

    for index, step in enumerate(steps):

        if index == current_step:

            st.markdown(
                f"""
                <div class="sidebar-step sidebar-step-active">
                    <span class="step-icon">
                        {step["icon"]}
                    </span>
                    <span>
                        {step["name"]}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        elif index < current_step:

            st.markdown(
                f"""
                <div class="sidebar-step sidebar-step-completed">
                    <span class="step-icon">
                        ✓
                    </span>
                    <span>
                        {step["name"]}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"""
                <div class="sidebar-step sidebar-step-disabled">
                    <span class="step-icon">
                        ○
                    </span>
                    <span>
                        {step["name"]}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )


# ============================================================
# AFFICHAGE DE LA PAGE COURANTE
# ============================================================

current_step = st.session_state["current_step"]


if current_step == 0:

    afficher_inscription()


elif current_step == 1:

    afficher_home()


elif current_step == 2:

    afficher_personnal_info()


elif current_step == 3:

    afficher_academic_info()


elif current_step == 4:

    afficher_interests()


elif current_step == 5:

    afficher_recommandation()


# ============================================================
# NAVIGATION BAS DE PAGE
# ============================================================

st.divider()

col1, col2, col3 = st.columns(
    [1, 2, 1]
)


# ============================================================
# BOUTON PRÉCÉDENT
# ============================================================

with col1:

    if current_step > 0:

        if st.button(
            "⬅️ Précédent",
            use_container_width=True,
            key="navigation_precedent"
        ):

            aller_etape_precedente()

            st.rerun()


# ============================================================
# INDICATEUR
# ============================================================

with col2:

    st.markdown(
        f"""
        <div class="bottom-step-indicator">
            Étape <strong>{current_step + 1}</strong>
            sur <strong>{len(steps)}</strong>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# BOUTON SUIVANT
# ============================================================

with col3:

    peut_continuer = True

    # L'inscription doit être terminée
    # avant de passer à l'étape suivante.

    if current_step == 0:

        peut_continuer = st.session_state.get(
            "inscription_terminee",
            False
        )

    if current_step < len(steps) - 1:

        if st.button(
            "Suivant ➡️",
            use_container_width=True,
            type="primary",
            disabled=not peut_continuer,
            key="navigation_suivant"
        ):

            aller_etape_suivante()

            st.rerun()