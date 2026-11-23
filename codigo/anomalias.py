# simular_anomalias.py - genera datos/anomalias.csv basado en las estadisticas reales del dataset
import os
import numpy as np
import pandas as pd

carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)
ruta_limpios = os.path.join(carpeta_proyecto, 'datos', 'datos_limpios.csv')
ruta_crudos = os.path.join(carpeta_proyecto, 'datos', 'datos.csv')
ruta_features = os.path.join(carpeta_proyecto, 'datos', 'features.csv')
ruta_salida = os.path.join(carpeta_proyecto, 'datos', 'anomalias.csv')

# 1. Leer archivo base existente para respetar exactamente sus columnas, linea base y ruido
ruta_base = ruta_limpios if os.path.exists(ruta_limpios) else ruta_crudos
df_base = pd.read_csv(ruta_base)
df_feat = pd.read_csv(ruta_features)

# Filtrar solo filas normales por si features.csv ya tenia anomalias
df_feat_norm = df_feat[~df_feat['etiqueta'].astype(str).str.lower().isin(['anomalia', 'rara'])]

# Estimar parametros fisicos de tus datos reales
max_caida_normal = abs(df_feat_norm['minimo'].min())   # caida mas profunda normal (cm)
max_dur_normal = int(df_feat_norm['duracion'].max())    # duracion mas larga normal (muestras)
min_dur_normal = int(df_feat_norm['duracion'].min())    # duracion mas corta normal (muestras)

# Detectar linea base (meseta superior sin objetos) y ruido de fondo de tu sensor
if 'distancia' in df_base.columns:
    dist_serie = pd.to_numeric(df_base['distancia'], errors='coerce').dropna()
    dist_valida = dist_serie[(dist_serie >= 1.0) & (dist_serie <= 100.0)]
    if 'etiqueta' in df_base.columns and (df_base['etiqueta'].astype(str).str.lower() == 'fondo').any():
        fondo = dist_valida[df_base.loc[dist_valida.index, 'etiqueta'].astype(str).str.lower() == 'fondo']
        linea_base = float(fondo.median())
        sigma_ruido = float(fondo.std())
    else:
        linea_base = float(np.percentile(dist_valida, 85))
        fondo = dist_valida[np.abs(dist_valida - linea_base) < 0.6]
        sigma_ruido = float(fondo.std()) if len(fondo) > 10 else 0.12
else:
    linea_base = 20.0
    sigma_ruido = 0.12

# Detectar paso de tiempo (dt)
col_tiempo = None
for c in df_base.columns:
    if 'tiempo' in c.lower() or c.lower() in ['t', 'timestamp', 'ms']:
        col_tiempo = c
        break

if col_tiempo is not None and len(df_base) > 2:
    diffs = pd.to_numeric(df_base[col_tiempo], errors='coerce').diff().dropna()
    dt = float(diffs[diffs > 0].median())
else:
    dt = 0.01  # 100 Hz por defecto

print("=== Parametros detectados de tu dataset real ===")
print(f"Archivo base: {os.path.basename(ruta_base)} | Columnas: {list(df_base.columns)}")
print(f"Linea base sensor: {linea_base:.2f} cm | Ruido fondo (std): {sigma_ruido:.3f} cm")
print(f"Rango normal -> Caida max: -{max_caida_normal:.2f} cm | Duracion: [{min_dur_normal}, {max_dur_normal}] muestras")

# 2. Construir senal simulada con 4 piezas anomalas (fuera de catalogo)
np.random.seed(42)
n_muestras = 1300  # 13 segundos a 100 Hz
senal_corr = np.random.normal(0.0, sigma_ruido, n_muestras)
etiquetas = np.array(['fondo'] * n_muestras, dtype=object)

# Anomalia 1: Objeto muy alto / cercano al sensor (caida ~2.0x mayor que la pieza grande)
caida_1 = -min(linea_base - 2.5, max_caida_normal * 2.0)
dur_1 = int(np.mean([min_dur_normal, max_dur_normal]))
senal_corr[100:100+dur_1] += caida_1
etiquetas[100:100+dur_1] = 'anomalia'

# Anomalia 2: Objeto muy largo / caja extensa (duracion ~2.2x mayor que la pieza mas larga)
caida_2 = -max_caida_normal * 0.65
dur_2 = int(max_dur_normal * 2.2)
ini_2 = 100 + dur_1 + 90
senal_corr[ini_2:ini_2+dur_2] += caida_2
etiquetas[ini_2:ini_2+dur_2] = 'anomalia'

# Anomalia 3: Objeto muy delgado / paso ultrarrapido (duracion ~0.35x de la pieza chica, caida fuerte)
caida_3 = -min(linea_base - 3.0, max_caida_normal * 1.45)
dur_3 = max(14, int(min_dur_normal * 0.35))
ini_3 = ini_2 + dur_2 + 90
senal_corr[ini_3:ini_3+dur_3] += caida_3
etiquetas[ini_3:ini_3+dur_3] = 'anomalia'

# Anomalia 4: Pieza irregular / doble escalon (desviacion estandar y rango extremos)
ini_4 = ini_3 + dur_3 + 90
dur_4 = int(max_dur_normal * 1.15)
mitad = dur_4 // 2
senal_corr[ini_4:ini_4+mitad] += -min(linea_base - 2.5, max_caida_normal * 1.7)
senal_corr[ini_4+mitad:ini_4+dur_4] += -max_caida_normal * 0.35
etiquetas[ini_4:ini_4+dur_4] = 'anomalia'

# 3. Armar DataFrame con EXACTAMENTE las mismas columnas que tu archivo base
df_anom = pd.DataFrame()
for col in df_base.columns:
    cl = col.lower()
    if col == col_tiempo:
        df_anom[col] = np.round(np.arange(n_muestras) * dt, 4)
    elif 'valor_corregido' in cl:
        df_anom[col] = np.round(senal_corr, 4)
    elif 'distancia' in cl:
        df_anom[col] = np.round(linea_base + senal_corr, 4)
    elif 'etiqueta' in cl or 'clase' in cl:
        df_anom[col] = etiquetas
    else:
        df_anom[col] = 0

df_anom.to_csv(ruta_salida, index=False)
print(f"\nArchivo simulado guardado en: {ruta_salida} ({len(df_anom)} filas, 4 eventos anomalos)")