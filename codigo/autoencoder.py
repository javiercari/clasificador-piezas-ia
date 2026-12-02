# autoencoder.py - detector de anomalias por error de reconstruccion
import os

# Limitar hilos de OpenBLAS antes de importar librerias numericas (evita error de memoria en Windows)
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split

from features import extraer_anomalias

carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)
ruta_features = os.path.join(carpeta_proyecto, "datos", "features.csv")
ruta_anomalias = os.path.join(carpeta_proyecto, "datos", "anomalias.csv")
ruta_modelo = os.path.join(carpeta_proyecto, "detector.pkl")
ruta_figura = os.path.join(carpeta_proyecto, "figuras", "anomalias.png")

os.makedirs(os.path.join(carpeta_proyecto, "figuras"), exist_ok=True)

features = pd.read_csv(ruta_features)

# Separar piezas normales y anomalias (si ya existen filas 'anomalia' en features.csv)
es_anom = features["etiqueta"].astype(str).str.lower().isin(["anomalia", "rara"])
df_norm = features[~es_anom].reset_index(drop=True)

X = df_norm.drop(columns=["ventana", "etiqueta"], errors="ignore")
columnas_X = list(X.columns)

# Solo piezas normales, y se aparta una porcion para calcular el umbral
X_train, X_val = train_test_split(X, test_size=0.3, random_state=42)

escalador = StandardScaler()
X_train_esc = escalador.fit_transform(X_train)
X_val_esc = escalador.transform(X_val)

autoencoder = MLPRegressor(
    hidden_layer_sizes=(4, 2, 4),  # el 2 del medio es el cuello de botella
    activation="relu",
    max_iter=5000,
    random_state=42,
)
autoencoder.fit(X_train_esc, X_train_esc)  # entrada y salida son lo mismo


def error_reconstruccion(X_esc):
    reconstruido = autoencoder.predict(X_esc)
    return np.mean((X_esc - reconstruido) ** 2, axis=1)


errores_normales = error_reconstruccion(X_val_esc)
UMBRAL = float(np.percentile(errores_normales, 95))
print(f"Umbral (percentil 95 de las normales): {UMBRAL:.4f}")

joblib.dump(
    {
        "autoencoder": autoencoder,
        "escalador": escalador,
        "umbral": UMBRAL,
        "columnas": columnas_X,
    },
    ruta_modelo,
)

# TODO 1: carga anomalias.csv, calcula sus caracteristicas con el mismo features.py,
#         escalalas con este mismo escalador y calcula sus errores
if os.path.exists(ruta_anomalias):
    df_anom_raw = pd.read_csv(ruta_anomalias)
    df_anom_feat = extraer_anomalias(df_anom_raw)
    X_anom = df_anom_feat[columnas_X]
else:
    X_anom = features[es_anom][columnas_X].reset_index(drop=True)

X_anom_esc = escalador.transform(X_anom)
errores_anomalias = error_reconstruccion(X_anom_esc)

# Tambien evaluamos todas las piezas normales para reportar falsas alarmas
X_all_norm_esc = escalador.transform(X)
errores_all_norm = error_reconstruccion(X_all_norm_esc)

# TODO 2: cuenta cuantas anomalias quedaron por encima del umbral (detectadas)
#         y cuantas normales quedaron por encima (falsas alarmas)
anom_detectadas = int(np.sum(errores_anomalias > UMBRAL))
falsas_alarmas_val = int(np.sum(errores_normales > UMBRAL))
falsas_alarmas_total = int(np.sum(errores_all_norm > UMBRAL))

print(f"Anomalias detectadas (> umbral): {anom_detectadas} de {len(errores_anomalias)}")
print(f"Falsas alarmas en validacion ({len(errores_normales)} normales): {falsas_alarmas_val}")
print(f"Falsas alarmas en todas las normales ({len(errores_all_norm)} normales): {falsas_alarmas_total}")

# TODO 3: grafica los dos histogramas de error, normales y anomalas,
#         con una linea vertical en el umbral. Guarda en figuras/anomalias.png
fig, ax = plt.subplots(figsize=(9, 5.5))

max_val = max(float(np.max(errores_all_norm)), float(np.max(errores_anomalias)), UMBRAL) * 1.1
bins = np.linspace(0, max_val, 20)

ax.hist(
    errores_all_norm,
    bins=bins,
    alpha=0.65,
    color="steelblue",
    edgecolor="black",
    label=f"Piezas normales (n={len(errores_all_norm)})",
)
ax.hist(
    errores_anomalias,
    bins=bins,
    alpha=0.80,
    color="crimson",
    edgecolor="black",
    label=f"Piezas anómalas (n={len(errores_anomalias)})",
)
ax.axvline(
    UMBRAL,
    color="darkgreen",
    linestyle="--",
    linewidth=2.2,
    label=f"Umbral (p95 = {UMBRAL:.4f})",
)

ax.set_xlabel("Error de reconstrucción (MSE)")
ax.set_ylabel("Frecuencia")
ax.set_title("Distribución del error de reconstrucción: normales vs. anómalas")
ax.legend(loc="best")
ax.grid(True, linestyle="--", alpha=0.4)

plt.savefig(ruta_figura, dpi=300, bbox_inches="tight")
plt.close()
print(f"Grafica guardada en: {ruta_figura}")