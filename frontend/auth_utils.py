import sqlite3
import hashlib
import secrets
from pathlib import Path
import streamlit as st

# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

AUTH_DIR = BASE_DIR / "auth"

DATABASE = AUTH_DIR / "users.db"


# ============================================================
# CONNEXION À LA BASE DE DONNÉES
# ============================================================

def get_connection():
    """
    Ouvre une connexion à la base SQLite.
    Crée le dossier auth/ s'il n'existe pas encore.
    """

    AUTH_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE
    )

    connection.row_factory = sqlite3.Row

    return connection


# ============================================================
# INITIALISATION DE LA BASE
# ============================================================

def init_database():
    """
    Crée la table des utilisateurs si elle n'existe pas.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nom TEXT NOT NULL,

            prenom TEXT NOT NULL,

            email TEXT NOT NULL UNIQUE,

            password_hash TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """
    )

    connection.commit()

    connection.close()


# ============================================================
# HACHAGE DU MOT DE PASSE
# ============================================================

def hash_password(password):
    """
    Transforme le mot de passe en une valeur hachée.

    Le mot de passe original n'est jamais enregistré.
    """

    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100_000
    )

    return f"{salt}${password_hash.hex()}"


# ============================================================
# VÉRIFICATION DU MOT DE PASSE
# ============================================================

def verify_password(password, stored_password):
    """
    Vérifie si le mot de passe fourni correspond
    au mot de passe enregistré.
    """

    try:

        salt, stored_hash = stored_password.split(
            "$",
            1
        )

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            100_000
        )

        return password_hash.hex() == stored_hash

    except (ValueError, AttributeError):

        return False


# ============================================================
# VÉRIFICATION DE L'EXISTENCE D'UN EMAIL
# ============================================================

def email_exists(email):
    """
    Vérifie si un compte existe déjà avec cet email.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id
        FROM users
        WHERE email = ?
        """,
        (email.strip().lower(),)
    )

    user = cursor.fetchone()

    connection.close()

    return user is not None


# ============================================================
# CRÉATION D'UN UTILISATEUR
# ============================================================

def create_user(nom, prenom, email, password):
    """
    Crée un nouveau compte utilisateur.

    Retourne :
        (True, message)  si la création réussit
        (False, message) si une erreur survient
    """

    nom = nom.strip()
    prenom = prenom.strip()
    email = email.strip().lower()

    if not nom:
        return False, "Le nom est obligatoire."

    if not prenom:
        return False, "Le prénom est obligatoire."

    if not email:
        return False, "L'adresse email est obligatoire."

    if not password:
        return False, "Le mot de passe est obligatoire."

    if email_exists(email):
        return False, "Cette adresse email est déjà utilisée."

    password_hash = hash_password(password)

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users (
                nom,
                prenom,
                email,
                password_hash
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                nom,
                prenom,
                email,
                password_hash
            )
        )

        connection.commit()

        return True, "Compte créé avec succès."

    except sqlite3.IntegrityError:

        return False, "Cette adresse email est déjà utilisée."

    except sqlite3.Error as erreur:

        return (
            False,
            f"Erreur lors de la création du compte : {erreur}"
        )

    finally:

        connection.close()


# ============================================================
# AUTHENTIFICATION
# ============================================================

def authenticate_user(email, password):
    """
    Vérifie les identifiants de connexion.

    Retourne les informations de l'utilisateur
    si les identifiants sont corrects.

    Retourne None sinon.
    """

    email = email.strip().lower()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            nom,
            prenom,
            email,
            password_hash
        FROM users
        WHERE email = ?
        """,
        (email,)
    )

    user = cursor.fetchone()

    connection.close()

    if user is None:
        return None

    if not verify_password(
        password,
        user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "nom": user["nom"],
        "prenom": user["prenom"],
        "email": user["email"]
    }


# ============================================================
# SESSION STREAMLIT
# ============================================================

def init_session():
    """
    Initialise les variables de session liées
    à l'authentification.
    """

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if "user" not in st.session_state:
        st.session_state.user = None


# ============================================================
# CONNEXION
# ============================================================

def login_user(user):
    """
    Enregistre l'utilisateur dans la session Streamlit.
    """

    st.session_state.authenticated = True

    st.session_state.user = user


# ============================================================
# DÉCONNEXION
# ============================================================

def logout_user():
    """
    Déconnecte l'utilisateur.

    Les données d'authentification sont supprimées
    de la session.
    """

    st.session_state.authenticated = False

    st.session_state.user = None


# ============================================================
# VÉRIFIER SI L'UTILISATEUR EST CONNECTÉ
# ============================================================

def is_authenticated():
    """
    Retourne True si un utilisateur est connecté.
    """

    return (
        st.session_state.get(
            "authenticated",
            False
        )
        and st.session_state.get(
            "user"
        ) is not None
    )


# ============================================================
# UTILISATEUR CONNECTÉ
# ============================================================

def get_current_user():
    """
    Retourne l'utilisateur actuellement connecté.
    """

    return st.session_state.get(
        "user"
    )