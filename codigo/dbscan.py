# dbscan.py - agrupa el dataset por densidad y detecta anomalias (ruido = -1)
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import DBSCAN

carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)
ruta_features = os.path.join(carpeta_proyecto, 'datos', 'features.csv')
ruta_figura = os.path.join(carpeta_proyecto, 'figuras', 'dbscan.png')

os.makedirs(os.path.join(carpeta_proyecto, 'figuras'), exist_ok=True)

features = pd.read_csv(ruta_features)
COLUMNAS_FEATURES = ['media', 'desv', 'minimo', 'maximo', 'rango', 'energia', 'duracion']

# Separar filas normales vs filas etiquetadas como 'anomalia' dentro de features.csv
es_anomalia = features['etiqueta'].astype(str).str.lower().isin(['anomalia', 'rara'])
df_normales = features[~es_anomalia].reset_index(drop=True)
df_raras = features[es_anomalia].reset_index(drop=True)

X_norm = df_normales[COLUMNAS_FEATURES]
X_norm_esc = StandardScaler().fit_transform(X_norm)

# 1. Tabla de exploracion de eps sobre el dataset normal
MIN_SAMPLES = 4
valores_eps = [0.5, 0.8, 1.0, 1.2, 1.5, 1.8]

print("=== Exploracion de eps en DBSCAN (dataset normal) ===")
print(f"{'eps':>6} | {'grupos encontrados':>18} | {'puntos de ruido':>15}")
print("-" * 46)

for eps_val in valores_eps:
    db_test = DBSCAN(eps=eps_val, min_samples=MIN_SAMPLES)
    etiquetas_db = db_test.fit_predict(X_norm_esc)
    n_grupos = len(set(etiquetas_db)) - (1 if -1 in etiquetas_db else 0)
    n_ruido = list(etiquetas_db).count(-1)
    print(f"{eps_val:6.2f} | {n_grupos:18d} | {n_ruido:15d}")

EPS_ELEGIDO = 1.2

dbscan_norm = DBSCAN(eps=EPS_ELEGIDO, min_samples=MIN_SAMPLES)
grupos_norm = dbscan_norm.fit_predict(X_norm_esc)
n_grupos = len(set(grupos_norm)) - (1 if -1 in grupos_norm else 0)
n_ruido = list(grupos_norm).count(-1)

print(f"\nCon eps={EPS_ELEGIDO} y min_samples={MIN_SAMPLES} (solo normales):")
print(f"Grupos encontrados: {n_grupos}")
print(f"Puntos marcados como ruido (-1): {n_ruido}")

# 2. Prueba de fuego: DBSCAN sobre features.csv completo (normales + anomalias juntas)
X_completo = features[COLUMNAS_FEATURES]
X_completo_esc = StandardScaler().fit_transform(X_completo)

dbscan_fuego = DBSCAN(eps=EPS_ELEGIDO, min_samples=MIN_SAMPLES)
grupos_completo = dbscan_fuego.fit_predict(X_completo_esc)

grupos_normales_plot = grupos_completo[~es_anomalia]
grupos_raras = grupos_completo[es_anomalia]

if len(df_raras) > 0:
    raras_como_ruido = list(grupos_raras).count(-1)
    print("\n=== PRUEBA DE FUEGO: Conjunto completo en features.csv ===")
    print(f"Ventanas normales: {len(df_normales)} | Ventanas anomalas: {len(df_raras)}")
    print(f"Grupos asignados a las piezas raras: {list(grupos_raras)}")
    print(f"Piezas raras marcadas como ruido (-1): {raras_como_ruido} de {len(df_raras)}")
else:
    print("\n[Aviso] Aun no hay filas con etiqueta 'anomalia' en datos/features.csv.")

# 3. Grafica en plano PCA marcando ruido normal y anomalias
pca = PCA(n_components=2)
comp_todo = pca.fit_transform(X_completo_esc)
comp_norm = comp_todo[~es_anomalia]
comp_anom = comp_todo[es_anomalia]

var_pc1 = pca.explained_variance_ratio_[0] * 100
var_pc2 = pca.explained_variance_ratio_[1] * 100

fig, ax = plt.subplots(figsize=(9, 6))

for g in sorted([g for g in set(grupos_normales_plot) if g != -1]):
    mascara = (grupos_normales_plot == g)
    ax.scatter(
        comp_norm[mascara, 0],
        comp_norm[mascara, 1],
        label=f"Grupo DBSCAN {g}",
        s=80,
        alpha=0.85,
        edgecolors='black'
    )

mascara_ruido = (grupos_normales_plot == -1)
if mascara_ruido.any():
    ax.scatter(
        comp_norm[mascara_ruido, 0],
        comp_norm[mascara_ruido, 1],
        c='black',
        marker='X',
        s=130,
        label='Ruido normal (-1)',
        zorder=5
    )

if len(df_raras) > 0:
    leyenda_ruido = False
    leyenda_camuflada = False
    for idx_a, g_a in enumerate(grupos_raras):
        es_ruido = (g_a == -1)
        etiqueta_leyenda = ""
        if es_ruido and not leyenda_ruido:
            etiqueta_leyenda = "Anomalía detectada como ruido (-1)"
            leyenda_ruido = True
        elif not es_ruido and not leyenda_camuflada:
            etiqueta_leyenda = "Anomalía camuflada en grupo"
            leyenda_camuflada = True

        ax.scatter(
            comp_anom[idx_a, 0],
            comp_anom[idx_a, 1],
            c='red' if es_ruido else 'orange',
            marker='*' if es_ruido else '^',
            s=240 if es_ruido else 150,
            edgecolors='black',
            linewidths=1.2,
            label=etiqueta_leyenda,
            zorder=6
        )
        vent_a = df_raras.loc[idx_a, 'ventana']
        ax.annotate(
            f"v{vent_a} (anom, g={g_a})",
            (comp_anom[idx_a, 0], comp_anom[idx_a, 1]),
            textcoords="offset points",
            xytext=(6, 6),
            fontsize=8,
            fontweight='bold',
            color='darkred'
        )

for i, vent in enumerate(df_normales['ventana']):
    ax.annotate(
        f"v{vent}",
        (comp_norm[i, 0], comp_norm[i, 1]),
        textcoords="offset points",
        xytext=(4, 4),
        fontsize=7,
        alpha=0.65
    )

ax.set_xlabel(f"PC1 ({var_pc1:.2f}% de varianza explicada)")
ax.set_ylabel(f"PC2 ({var_pc2:.2f}% de varianza explicada)")
ax.set_title(f"Agrupamiento DBSCAN (eps={EPS_ELEGIDO}, min_samples={MIN_SAMPLES}) en plano PCA")
ax.legend(loc='best')
ax.grid(True, linestyle='--', alpha=0.5)

plt.savefig(ruta_figura, dpi=300, bbox_inches='tight')
plt.close()

print(f"\nGráfica guardada exitosamente en: {ruta_figura}")