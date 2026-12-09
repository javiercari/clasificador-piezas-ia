# Clasificador de piezas - Material

Proyecto del curso Inteligencia Artificial.

- Alumno: Javier Corona Arias
- Código: 220398647
- Dominio: clasificación por tamaño (chico,mediano,grande)

## Descripción

Sistema que lee señales de sensores mientras una pieza pasa frente a ellos,
clasifica de qué tipo es con un modelo de aprendizaje de máquina y acciona
un actuador para enrutarla. Crece semana a semana con los temas del curso:
adquisición, características, clasificación, anomalías y despliegue en PLC.




## Ficha Técnica del Dataset (`datos/features.csv`)

- **Total de ventanas/eventos registrados:** 4 ventanas en fase de desarrollo (3 de clase `grande`, 1 de clase `chica`).
- **Número de características por ventana:** 7 características estadísticas y temporales.
- **Lista de características:**
  1. `media`: Valor promedio de la distancia corregida por línea base.
  2. `desv`: Desviación estándar de las lecturas en la ventana.
  3. `minimo`: Caída máxima en cm registrada durante el paso de la pieza.
  4. `maximo`: Valor máximo de la lectura corregida.
  5. `rango`: Diferencia entre el pico máximo y mínimo (`maximo - minimo`).
  6. `energia`: Suma de los cuadrados de la señal corregida ($ \sum x^2 $).
  7. `duracion`: Cantidad de muestras temporales donde la pieza obstruye el sensor ($ |x| > 0.5 \text{ cm} $).
- **Identificadores:** `ventana` (índice de rastro de la señal) y `etiqueta` (clase objetivo: `chica`, `mediana`, `grande`).
- **Dominio de variables:** Señales puramente temporales (las características espectrales FFT fueron descartadas por no ser discriminantes).


# Clasificador de piezas - Material

Proyecto del curso Inteligencia Artificial.

- Alumno: Javier Corona Arias
- Código: 220398647
- Dominio: clasificación por tamaño (`chica`, `mediana`, `grande`)
- Sensor: ultrasónico `HC-SR04` (muestreo a 100 Hz / `delay(10)`)

## Descripción

Sistema que lee señales de distancia del sensor ultrasónico `HC-SR04` mientras una pieza pasa frente a él, limpia y extrae características temporales, detecta anomalías con un autoencoder antes de clasificar, predice el tamaño con un modelo supervisado y envía una orden por serial al Arduino (incluyendo rechazo `'R'` para piezas fuera de catálogo).

## Configuración y decisiones de Unidad 3 (Semanas 10–13)

- **Clasificador supervisado:** `k-NN` (`modelo.pkl` en la raíz del proyecto).
- **Agrupamiento y densidad (Semana 11):** `K-Means` (`k=3`) y `DBSCAN` con `eps = 1.20`, `min_samples = 4`.
- **Detector de anomalías (Semana 12):** Autoencoder (`MLPRegressor` con cuello de botella `(4, 2, 4)`), guardado en `detector.pkl`, con umbral en el **percentil 95** del error de reconstrucción (MSE) sobre validación normal.
- **Bucle de control y rechazo (Semana 13):** `codigo/control.py` evalúa primero `detector.pkl`; si `error_mse > umbral`, envía comando `'R'` (rechazo) a `codigo/control/control.ino` sin pasar la pieza al clasificador normal.
- **Video / evidencia de demo:** *(Agrega aquí el enlace a tu video si lo subiste; si usaste captura de terminal/serial, indícalo aquí).*

## Ficha Técnica del Dataset (`datos/features.csv`)

- **Total de ventanas/eventos registrados:** 38 ventanas (34 normales: 13 `grande`, 11 `chica`, 10 `mediana`; y 4 filas de `anomalia` extraídas de `datos/anomalias.csv`).
- **Número de características por ventana:** 7 características estadísticas y temporales.
- **Lista de características:**
  1. `media`: Valor promedio de la distancia corregida por línea base.
  2. `desv`: Desviación estándar de las lecturas en la ventana.
  3. `minimo`: Caída máxima en cm registrada durante el paso de la pieza.
  4. `maximo`: Valor máximo de la lectura corregida.
  5. `rango`: Diferencia entre el pico máximo y mínimo (`maximo - minimo`).
  6. `energia`: Suma de los cuadrados de la señal corregida ($\sum x^2$).
  7. `duracion`: Cantidad de muestras temporales donde la pieza obstruye el sensor.
- **Identificadores:** `ventana` (índice de rastro de la señal) y `etiqueta` (clase objetivo: `chica`, `mediana`, `grande`, `anomalia`).
- **Dominio de variables:** Señales puramente temporales.