import streamlit as st


# ============================================================
# INFORMATIONS PERSONNELLES
# ============================================================

def afficher_personnal_info():

    st.title("👤 Informations personnelles")

    st.markdown(
        """
        <h2 style="color:#D4AF37;">
            Commençons par faire connaissance
        </h2>

        <p style="color:white;font-size:18px;">
            Ces informations permettent de mieux comprendre votre profil
            et de préparer votre orientation académique.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # ========================================================
    # INITIALISATION DES DONNÉES
    # ========================================================

    if "nom" not in st.session_state:
        st.session_state["nom"] = ""

    if "prenom" not in st.session_state:
        st.session_state["prenom"] = ""

    if "age" not in st.session_state:
        st.session_state["age"] = 18

    if "sexe" not in st.session_state:
        st.session_state["sexe"] = "Féminin"

    if "ville" not in st.session_state:
        st.session_state["ville"] = ""

    # ========================================================
    # FORMULAIRE
    # ========================================================

    col1, col2 = st.columns(2)

    with col1:

        nom = st.text_input(
            "Nom",
            value=st.session_state["nom"],
            placeholder="Votre nom"
        )

        prenom = st.text_input(
            "Prénom",
            value=st.session_state["prenom"],
            placeholder="Votre prénom"
        )

        age = st.number_input(
            "Âge",
            min_value=16,
            max_value=30,
            value=st.session_state["age"],
            step=1
        )

    with col2:

        sexe = st.selectbox(
            "Sexe",
            ["Féminin", "Masculin"],
            index=(
                0
                if st.session_state["sexe"] == "Féminin"
                else 1
            )
        )

        ville = st.text_input(
            "Ville de résidence",
            value=st.session_state["ville"],
            placeholder="Exemple : Pointe-Noire"
        )

    # ========================================================
    # SAUVEGARDE DANS LA SESSION
    # ========================================================

    st.session_state["nom"] = nom
    st.session_state["prenom"] = prenom
    st.session_state["age"] = age
    st.session_state["sexe"] = sexe
    st.session_state["ville"] = ville

    # ========================================================
    # RÉSUMÉ
    # ========================================================

    if nom or prenom:

        st.divider()

        st.markdown(
            """
            <h3 style="color:#D4AF37;">
                📋 Résumé de votre profil
            </h3>
            """,
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**Nom :** {nom}")
            st.write(f"**Prénom :** {prenom}")
            st.write(f"**Âge :** {age} ans")

        with col2:
            st.write(f"**Sexe :** {sexe}")
            st.write(f"**Ville :** {ville}")