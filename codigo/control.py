# codigo/control.py - Bucle de control: deteccion de anomalias antes de clasificar
import argparse
import os
import time
import joblib
import numpy as np
import pandas as pd

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from features import calcular_7_features, limpiar_y_centrar

CARPETA_CODIGO = os.path.dirname(os.path.abspath(__file__))
CARPETA_PROYECTO = os.path.dirname(CARPETA_CODIGO)
RUTA_DETECTOR = os.path.join(CARPETA_PROYECTO, "detector.pkl")
RUTA_MODELO = os.path.join(CARPETA_PROYECTO, "modelo.pkl")
RUTA_FEATURES = os.path.join(CARPETA_PROYECTO, "datos", "features.csv")


def cargar_sistemas():
    if not os.path.exists(RUTA_DETECTOR):
        raise FileNotFoundError(
            f"No se encontro {RUTA_DETECTOR}. Ejecuta primero: python codigo/autoencoder.py"
        )
    detector = joblib.load(RUTA_DETECTOR)

    if not os.path.exists(RUTA_MODELO):
        raise FileNotFoundError(
            f"No se encontro {RUTA_MODELO}. Ejecuta primero: python codigo/entrenar.py"
        )
    clasificador = joblib.load(RUTA_MODELO)
    return detector, clasificador


def evaluar_ventana_features(feat_dict, detector, clasificador):
    """Evalua primero con el autoencoder; si es anomalia, rechaza sin clasificar."""
    cols_det = detector["columnas"]
    X_det = pd.DataFrame([{c: feat_dict[c] for c in cols_det}])
    X_det_esc = detector["escalador"].transform(X_det)
    reconstruido = detector["autoencoder"].predict(X_det_esc)
    error_mse = float(np.mean((X_det_esc - reconstruido) ** 2, axis=1)[0])
    umbral = float(detector["umbral"])

    if error_mse > umbral:
        return {
            "estado": "RECHAZO_ANOMALIA",
            "comando_serial": "R",
            "error_mse": error_mse,
            "umbral": umbral,
            "clase": None,
        }

    cols_clf = clasificador["columnas"]
    X_clf = pd.DataFrame([{c: feat_dict[c] for c in cols_clf}])
    X_clf_esc = clasificador["escalador"].transform(X_clf)
    clase_pred = str(clasificador["modelo"].predict(X_clf_esc)[0]).strip().lower()

    mapa_comandos = {
        "chica": "C",
        "mediana": "M",
        "grande": "G",
    }
    comando = mapa_comandos.get(clase_pred, "R")

    return {
        "estado": "CLASIFICADA",
        "comando_serial": comando,
        "error_mse": error_mse,
        "umbral": umbral,
        "clase": clase_pred,
    }


def enviar_comando_serial(ser, comando):
    if ser is not None and ser.is_open:
        ser.write((comando + "\n").encode("utf-8"))
        time.sleep(0.05)
        if ser.in_waiting > 0:
            respuesta = ser.readline().decode("utf-8", errors="ignore").strip()
            if respuesta:
                print(f"  [Arduino]: {respuesta}")


def ejecutar_desde_csv(ruta_csv, detector, clasificador, ser=None):
    df = pd.read_csv(ruta_csv)
    if "ventana" in df.columns:
        ventanas = list(df.groupby("ventana", sort=True))
    else:
        ventanas = [(0, df)]

    for idx_v, df_v in ventanas:
        senal_corr = limpiar_y_centrar(df_v)
        etiqueta_real = (
            str(df_v["etiqueta"].iloc[0])
            if "etiqueta" in df_v.columns and not df_v.empty
            else "desconocida"
        )
        feat = calcular_7_features(senal_corr, etiqueta=etiqueta_real)
        res = evaluar_ventana_features(feat, detector, clasificador)

        enviar_comando_serial(ser, res["comando_serial"])

        if res["estado"] == "RECHAZO_ANOMALIA":
            print(
                f"Ventana {idx_v} | real={etiqueta_real} | "
                f"MSE={res['error_mse']:.4f} > umbral={res['umbral']:.4f} -> "
                f"RECHAZO (comando '{res['comando_serial']}')"
            )
        else:
            print(
                f"Ventana {idx_v} | real={etiqueta_real} | "
                f"MSE={res['error_mse']:.4f} <= umbral={res['umbral']:.4f} -> "
                f"CLASE: {res['clase']} (comando '{res['comando_serial']}')"
            )


def ejecutar_desde_serial(puerto, baudios, n_muestras, detector, clasificador):
    import serial

    ser = serial.Serial(puerto, baudios, timeout=1)
    time.sleep(2)
    print(f"Conectado a {puerto} a {baudios} baudios. Ctrl+C para detener.")

    ventana_num = 0
    try:
        while True:
            input(f"\n[Ventana {ventana_num}] Presiona Enter cuando pase una pieza...")
            ser.reset_input_buffer()
            lecturas = []
            while len(lecturas) < n_muestras:
                linea = ser.readline().decode("utf-8", errors="ignore").strip()
                try:
                    val = float(linea)
                except ValueError:
                    continue
                if 0 < val <= 400:
                    lecturas.append(val)

            df_v = pd.DataFrame({"t": np.arange(len(lecturas)), "distancia": lecturas})
            senal_corr = limpiar_y_centrar(df_v)
            feat = calcular_7_features(senal_corr, etiqueta="en_vivo")
            res = evaluar_ventana_features(feat, detector, clasificador)
            enviar_comando_serial(ser, res["comando_serial"])

            if res["estado"] == "RECHAZO_ANOMALIA":
                print(
                    f"  -> RECHAZO por anomalia (MSE={res['error_mse']:.4f} > {res['umbral']:.4f}) | "
                    f"Cmd='{res['comando_serial']}'"
                )
            else:
                print(
                    f"  -> Pieza {res['clase'].upper()} (MSE={res['error_mse']:.4f} <= {res['umbral']:.4f}) | "
                    f"Cmd='{res['comando_serial']}'"
                )
            ventana_num += 1
    except KeyboardInterrupt:
        print("\nBucle de control detenido por el usuario.")
    finally:
        ser.close()


def main():
    parser = argparse.ArgumentParser(description="Control de piezas con detector de anomalias")
    parser.add_argument("--csv", type=str, default=None, help="Ruta a CSV de ventanas (ej. datos/anomalias.csv)")
    parser.add_argument("--puerto", type=str, default=None, help="Puerto serial de Arduino (ej. COM4)")
    parser.add_argument("--baudios", type=int, default=115200)
    parser.add_argument("--muestras", type=int, default=200)
    args = parser.parse_args()

    detector, clasificador = cargar_sistemas()

    if args.puerto:
        ejecutar_desde_serial(args.puerto, args.baudios, args.muestras, detector, clasificador)
    elif args.csv:
        ejecutar_desde_csv(args.csv, detector, clasificador)
    else:
        ruta_anom = os.path.join(CARPETA_PROYECTO, "datos", "anomalias.csv")
        if os.path.exists(ruta_anom):
            print("Sin --puerto ni --csv: probando sobre datos/anomalias.csv...")
            ejecutar_desde_csv(ruta_anom, detector, clasificador)
        else:
            print("Usa --csv <archivo.csv> o --puerto <COMx> para ejecutar el control.")


if __name__ == "__main__":
    main()