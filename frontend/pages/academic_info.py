
import streamlit as st
import json
from pathlib import Path

from frontend.ui import appliquer_theme


def afficher_academic_info():

    # ============================================================
    # CHEMINS DU PROJET
    # ============================================================

    BASE_DIR = Path(__file__).resolve().parents[2]

    DATASET_DIR = BASE_DIR / "dataset"

    BAC_FILE = DATASET_DIR / "bac_series.json"


    # ============================================================
    # CHARGEMENT DU FICHIER
    # ============================================================

    def charger_series_bac():

        if not BAC_FILE.exists():

            st.error(
                "❌ Le fichier bac_series.json est introuvable."
            )

            st.info(
                f"📁 Chemin recherché : {BAC_FILE}"
            )

            return None

        try:

            with open(
                BAC_FILE,
                "r",
                encoding="utf-8"
            ) as fichier:

                return json.load(fichier)

        except json.JSONDecodeError:

            st.error(
                "❌ Le fichier bac_series.json contient "
                "une erreur de format JSON."
            )

            return None

        except Exception as erreur:

            st.error(
                f"❌ Une erreur est survenue : {erreur}"
            )

            return None


    data_bac = charger_series_bac()


    if data_bac is None:
        st.stop()


    series = data_bac.get(
        "series_bac",
        {}
    )


    if not series:

        st.error(
            "❌ Aucune série du baccalauréat n'a été trouvée."
        )

        st.stop()


    # ============================================================
    # THÈME
    # ============================================================

    appliquer_theme()


    # ============================================================
    # TITRE
    # ============================================================

    st.title("🎓 Profil académique")

    st.subheader(
        "Parlons de votre parcours scolaire"
    )

    st.write(
        "Ces informations permettront à DGC Smart Orientation "
        "d'analyser votre parcours académique et de déterminer "
        "les filières qui correspondent le mieux à votre profil."
    )


    # ============================================================
    # SÉRIE DU BAC
    # ============================================================

    st.subheader("🎓 Votre baccalauréat")

    series_options = ["Sélectionner"]

    for code, profil in series.items():

        if code in ["A", "C", "D", "E"]:

            nom_affiche = f"Série {code}"

        else:

            nom_affiche = code

        if nom_affiche not in series_options:

            series_options.append(
                nom_affiche
            )


    serie_actuelle = st.session_state.get(
        "serie_bac",
        "Sélectionner"
    )


    if serie_actuelle not in series_options:

        serie_actuelle = "Sélectionner"


    serie_bac = st.selectbox(
        "Série du baccalauréat",
        options=series_options,
        index=series_options.index(
            serie_actuelle
        )
    )


    if serie_bac == "Sélectionner":

        st.info(
            "💡 Sélectionnez votre série du baccalauréat "
            "pour afficher les matières correspondantes."
        )

        return


    # ============================================================
    # CODE DE LA SÉRIE
    # ============================================================

    serie_code = serie_bac.replace(
        "Série ",
        ""
    ).strip()


    if serie_code not in series:

        st.error(
            f"❌ La série « {serie_bac} » n'est pas configurée "
            "dans bac_series.json."
        )

        return


    profil = series[serie_code]


    # ============================================================
    # PRÉSENTATION DE LA SÉRIE
    # ============================================================

    st.subheader(
        f"🎓 {serie_bac}"
    )

    st.markdown(
        f"**{profil.get('nom', '')}**"
    )

    st.write(
        profil.get(
            "description",
            ""
        )
    )


    # ============================================================
    # MATIÈRES FORTES
    # ============================================================

    st.subheader(
        "📖 Vos matières fortes"
    )

    st.write(
        "Sélectionnez les matières dans lesquelles vous vous "
        "sentez le plus à l'aise ou que vous appréciez "
        "particulièrement."
    )


    matieres = profil.get(
        "matieres",
        []
    )


    if not matieres:

        st.warning(
            "⚠️ Aucune matière n'est configurée pour cette série."
        )

        return


    matieres_actuelles = st.session_state.get(
        "matieres_a_l_aise",
        []
    )


    matieres_actuelles = [

        matiere

        for matiere in matieres_actuelles

        if matiere in matieres

    ]


    matieres_a_l_aise = st.multiselect(

        "Choisissez vos matières fortes",

        options=matieres,

        default=matieres_actuelles,

        placeholder="Sélectionnez une ou plusieurs matières..."

    )


    # ============================================================
    # APERÇU
    # ============================================================

    if matieres_a_l_aise:

        st.success(
            f"✅ Vous avez sélectionné "
            f"{len(matieres_a_l_aise)} matière(s)."
        )

        st.markdown(
            "### Vos matières sélectionnées"
        )

        for matiere in matieres_a_l_aise:

            st.write(
                f"✓ {matiere}"
            )

    else:

        st.info(
            "💡 Sélectionnez au moins une matière."
        )


    # ============================================================
    # FILIÈRES COMPATIBLES
    # ============================================================

    filieres_autorisees = profil.get(
        "filieres_autorisees",
        []
    )


    if filieres_autorisees:

        st.write("")

        st.subheader(
            "🎓 Filières compatibles avec votre série"
        )

        st.write(
            "Ces filières sont compatibles avec votre série du "
            "baccalauréat. L'IA prendra également en compte vos "
            "matières fortes et vos centres d'intérêt avant de "
            "formuler sa recommandation."
        )


        colonnes = st.columns(2)


        for index, filiere in enumerate(
            filieres_autorisees
        ):

            with colonnes[index % 2]:

                st.info(
                    f"🎓 {filiere}"
                )


    # ============================================================
    # SAUVEGARDE
    # ============================================================

    st.write("")


    if st.button(
        "Continuer ➡️",
        use_container_width=True
    ):

        if not matieres_a_l_aise:

            st.warning(
                "⚠️ Veuillez sélectionner au moins une matière."
            )

        else:

            st.session_state["serie_bac"] = serie_bac

            st.session_state["serie_code"] = serie_code
            st.session_state["bac"] = serie_code

            st.session_state["profil_bac"] = profil.get(
                "nom",
                ""
            )

            st.session_state["description_bac"] = profil.get(
                "description",
                ""
            )

            st.session_state["matieres_bac"] = matieres

            st.session_state["matieres_a_l_aise"] = (
                matieres_a_l_aise
            )

            st.session_state["filieres_autorisees"] = (
                filieres_autorisees
            )

            st.success(
                "✅ Votre profil académique a été enregistré "
                "avec succès."
            )

            # ====================================================
            # PASSAGE À L'ÉTAPE CENTRES D'INTÉRÊT
            # ====================================================

            st.session_state["current_step"] = 4

            st.rerun()

