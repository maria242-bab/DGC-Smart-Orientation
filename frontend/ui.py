import streamlit as st
import base64
from pathlib import Path


# ============================================================
# CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "logo_dgc.jpg.PNG"

BACKGROUND_PATH = ASSETS_DIR / "background.jpg.jpeg"

STYLE_PATH = ASSETS_DIR / "style.css"


# ============================================================
# IMAGE BASE64
# ============================================================

@st.cache_data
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
# LECTURE CSS
# ============================================================

@st.cache_data
def lire_css():

    if not STYLE_PATH.exists():
        return ""

    try:

        with open(
            STYLE_PATH,
            "r",
            encoding="utf-8"
        ) as fichier:

            return fichier.read()

    except Exception:

        return ""


# ============================================================
# CHARGEMENT CSS
# ============================================================

def charger_css():

    css = lire_css()

    if css:

        st.markdown(
            f"""
            <style>
            {css}
            </style>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# THÈME
# ============================================================

def appliquer_theme():

    charger_css()


# ============================================================
# BACKGROUND ACCUEIL
# ============================================================

def appliquer_background_accueil():

    background_base64 = get_image_base64(
        BACKGROUND_PATH
    )

    if not background_base64:
        return

    st.markdown(
        f"""
        <style>

        .stApp {{

            background-image:
                linear-gradient(
                    rgba(7, 26, 51, 0.48),
                    rgba(7, 26, 51, 0.78)
                ),
                url(
                    "data:image/jpeg;base64,{background_base64}"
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
# HERO ACCUEIL
# ============================================================

def afficher_hero_accueil():

    logo_base64 = get_image_base64(
        LOGO_PATH
    )

    if logo_base64:

        logo_html = f"""
        <img
            src="data:image/png;base64,{logo_base64}"
            class="home-logo"
        >
        """

    else:

        logo_html = ""

    st.markdown(
        f"""
        <div class="dgc-home-card">

            {logo_html}

            <div class="dgc-home-title">
                DGC Smart Orientation
            </div>

            <div class="dgc-home-subtitle">
                Votre avenir commence ici
            </div>

            <div class="dgc-home-description">

                Découvrez la filière qui correspond
                le mieux à votre profil académique,
                vos centres d'intérêt et vos ambitions.

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CÉLÉBRATION
# ============================================================

def confettis_et_son():

    st.balloons()


# ============================================================
# VÉRIFICATION DES ASSETS
# ============================================================

def verifier_assets():

    print("==============================================")

    print("DGC SMART ORIENTATION")

    print("==============================================")

    print(
        f"Logo : {LOGO_PATH}"
    )

    print(
        f"Logo existe : {LOGO_PATH.exists()}"
    )

    print(
        f"Background : {BACKGROUND_PATH}"
    )

    print(
        f"Background existe : {BACKGROUND_PATH.exists()}"
    )

    print(
        f"CSS : {STYLE_PATH}"
    )

    print(
        f"CSS existe : {STYLE_PATH.exists()}"
    )

    print("==============================================")