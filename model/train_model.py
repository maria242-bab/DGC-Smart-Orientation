import sys
from pathlib import Path

import numpy as np
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

import joblib


# ============================================================
# CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "model"

MODEL_FILE = MODEL_DIR / "orientation_model.keras"

sys.path.insert(
    0,
    str(MODEL_DIR)
)

from prepare_data import preparer_donnees


# ============================================================
# CONFIGURATION
# ============================================================

RANDOM_STATE = 42

TEST_SIZE = 0.20

EPOCHS = 100

BATCH_SIZE = 32


# ============================================================
# REPRODUCTIBILITÉ
# ============================================================

np.random.seed(RANDOM_STATE)

tf.random.set_seed(
    RANDOM_STATE
)


# ============================================================
# DÉBUT
# ============================================================

print("============================================")
print("       DEEP LEARNING - ORIENTATION")
print("============================================")


# ============================================================
# PRÉPARATION
# ============================================================

X, y, label_encoder = preparer_donnees()


print(
    f"\nNombre d'échantillons : {len(X)}"
)

print(
    f"Nombre de variables : {X.shape[1]}"
)

print(
    f"Nombre de filières : "
    f"{len(label_encoder.classes_)}"
)


# ============================================================
# SÉPARATION
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=TEST_SIZE,

    random_state=RANDOM_STATE,

    stratify=y
)


print(
    f"\nEntraînement : {len(X_train)}"
)

print(
    f"Test : {len(X_test)}"
)


# ============================================================
# RÉSEAU DE NEURONES
# ============================================================

print(
    "\n🧠 Création du réseau neuronal..."
)


model = tf.keras.Sequential([

    tf.keras.layers.Input(
        shape=(X_train.shape[1],)
    ),

    tf.keras.layers.Dense(
        128,
        activation="relu"
    ),

    tf.keras.layers.Dropout(
        0.30
    ),

    tf.keras.layers.Dense(
        64,
        activation="relu"
    ),

    tf.keras.layers.Dropout(
        0.20
    ),

    tf.keras.layers.Dense(
        32,
        activation="relu"
    ),

    tf.keras.layers.Dense(
        len(label_encoder.classes_),
        activation="softmax"
    )
])


# ============================================================
# COMPILATION
# ============================================================

model.compile(

    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.001
    ),

    loss="sparse_categorical_crossentropy",

    metrics=[
        "accuracy"
    ]
)


# ============================================================
# RÉSUMÉ
# ============================================================

model.summary()


# ============================================================
# EARLY STOPPING
# ============================================================

early_stopping = tf.keras.callbacks.EarlyStopping(

    monitor="val_loss",

    patience=10,

    restore_best_weights=True
)


# ============================================================
# ENTRAÎNEMENT
# ============================================================

print(
    "\n🚀 Entraînement du réseau neuronal..."
)


history = model.fit(

    X_train,

    y_train,

    validation_split=0.20,

    epochs=EPOCHS,

    batch_size=BATCH_SIZE,

    callbacks=[
        early_stopping
    ],

    verbose=1
)


# ============================================================
# ÉVALUATION
# ============================================================

print(
    "\n============================================"
)

print(
    "             ÉVALUATION"
)

print(
    "============================================"
)


loss, accuracy = model.evaluate(

    X_test,

    y_test,

    verbose=0
)


print(
    f"\n🎯 Accuracy : {accuracy * 100:.2f}%"
)


# ============================================================
# PRÉDICTIONS
# ============================================================

probabilites = model.predict(
    X_test,
    verbose=0
)

predictions = np.argmax(
    probabilites,
    axis=1
)


# ============================================================
# RAPPORT
# ============================================================

print(
    "\nRapport de classification :\n"
)

print(
    classification_report(

        y_test,

        predictions,

        target_names=label_encoder.classes_,

        zero_division=0
    )
)


# ============================================================
# SAUVEGARDE
# ============================================================

model.save(
    MODEL_FILE
)


print(
    "\n============================================"
)

print(
    "      MODÈLE DEEP LEARNING SAUVEGARDÉ"
)

print(
    "============================================"
)

print(
    f"\n🧠 Modèle : {MODEL_FILE}"
)

print(
    f"🏷️ Encodeur : "
    f"{MODEL_DIR / 'label_encoder.pkl'}"
)

print(
    f"📊 Scaler : "
    f"{MODEL_DIR / 'scaler.pkl'}"
)

print(
    f"📋 Features : "
    f"{MODEL_DIR / 'feature_columns.pkl'}"
)

print(
    "\n✅ Entraînement terminé."
)