# features.py - incorpora las ventanas de datos/anomalias.csv dentro de datos/features.csv
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np
import pandas as pd

carpeta_codigo = os.path.dirname(os.path.abspath(__file__))
carpeta_proyecto = os.path.dirname(carpeta_codigo)
ruta_features = os.path.join(carpeta_proyecto, 'datos', 'features.csv')
ruta_anomalias = os.path.join(carpeta_proyecto, 'datos', 'anomalias.csv')


def limpiar_y_centrar(df):
    """Centra la senal del sensor respecto a su linea base de fondo."""
    if 'valor_corregido' in df.columns:
        return pd.to_numeric(df['valor_corregido'], errors='coerce').interpolate().bfill().ffill().to_numpy(dtype=float)

    col_dist = 'distancia' if 'distancia' in df.columns else [
        c for c in df.select_dtypes(include=[np.number]).columns if 'tiempo' not in c.lower()
    ][-1]
    dist = pd.to_numeric(df[col_dist], errors='coerce')
    dist = dist.where((dist >= 1.0) & (dist <= 100.0)).interpolate().bfill().ffill()
    linea_base = float(np.percentile(dist, 85))
    return (dist - linea_base).to_numpy(dtype=float)


def calcular_7_features(seg, etiqueta='anomalia'):
    """Calcula exactamente las mismas 7 caracteristicas que el dataset normal."""
    return {
        'media': round(float(np.mean(seg)), 4),
        'desv': round(float(np.std(seg)), 4),
        'minimo': round(float(np.min(seg)), 4),
        'maximo': round(float(np.max(seg)), 4),
        'rango': round(float(np.max(seg) - np.min(seg)), 4),
        'energia': round(float(np.sum(seg ** 2)), 4),
        'duracion': int(len(seg)),
        'etiqueta': str(etiqueta)
    }


def extraer_anomalias(df, umbral=-1.0, min_muestras=10):
    """Extrae las ventanas de obstruccion de anomalias.csv y calcula sus 7 features."""
    senal = limpiar_y_centrar(df)
    activa = senal < umbral
    filas = []
    inicio = None

    for i, val in enumerate(activa):
        if val and inicio is None:
            inicio = i
        elif not val and inicio is not None:
            if (i - inicio) >= min_muestras:
                filas.append(calcular_7_features(senal[inicio:i], 'anomalia'))
            inicio = None

    if inicio is not None and (len(senal) - inicio) >= min_muestras:
        filas.append(calcular_7_features(senal[inicio:], 'anomalia'))

    return pd.DataFrame(filas)


# 1. Cargar las ventanas normales existentes de datos/features.csv (sin duplicar anomalias previas)
df_actual = pd.read_csv(ruta_features)
es_anom_previa = df_actual['etiqueta'].astype(str).str.lower().isin(['anomalia', 'rara'])
features_norm = df_actual[~es_anom_previa].drop(columns=['ventana'], errors='ignore').reset_index(drop=True)
print(f"Ventanas normales conservadas en features.csv: {len(features_norm)}")

# 2. Extraer features de datos/anomalias.csv y pegarlas debajo
if os.path.exists(ruta_anomalias):
    df_anom = pd.read_csv(ruta_anomalias)
    features_anom = extraer_anomalias(df_anom)
    print(f"Ventanas anomalas extraidas de anomalias.csv: {len(features_anom)}")
    features_total = pd.concat([features_norm, features_anom], ignore_index=True)
else:
    raise FileNotFoundError(f"No se encontro {ruta_anomalias}. Ejecuta primero python codigo/simular_anomalias.py")

# 3. Reindexar columna 'ventana' (0 a N-1) y guardar en datos/features.csv
features_total.insert(0, 'ventana', range(len(features_total)))
features_total.to_csv(ruta_features, index=False)

print(f"\nArchivo actualizado exitosamente: {ruta_features}")
print(features_total['etiqueta'].value_counts())
print("\nUltimas 6 filas de datos/features.csv:")
print(features_total.tail(6)[['ventana', 'duracion', 'minimo', 'energia', 'etiqueta']])