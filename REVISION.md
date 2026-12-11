# Retroalimentacion

Esto lo llena tu asesor despues de cada revision de avances (semanas 9, 14 y
17). Lo ves haciendo un `git pull` normal de tu repositorio. No lo edites:
crece con una seccion nueva en cada revision, las anteriores no se borran.

Los niveles son los de la rubrica de `evaluacion/individual`: **Excelente**,
**Bueno**, **Suficiente**, **Insuficiente**.

Evidencias, en este curso, es tu codigo en `codigo/`, tus datos en `datos/`,
tus figuras en `figuras/` y la demo del bucle de control.

---

### Nota rápida (2026-09-14) - s04
El commit `s04 bloque 1` solo agregó dos líneas a tu `BITACORA.md` (los encabezados de la semana); no hay `codigo/limpiar.py` ni ningún filtrado real todavía, y tampoco el bloque 2. Sí tienes `datos.csv` capturado (800 ventanas, aunque muy desbalanceado: 600 `grande` contra 200 `chica`), así que hay con qué trabajar. Antes de avanzar a la semana 5 necesitas resolver la limpieza de tu señal: `datos_limpios.csv` es la base de las features que vienen.

### Nota rápida (2026-09-21) - s05
No veo commits de la semana 05 (`s05 bloque 1`/`s05 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

### Nota rápida (2026-10-19) - s06
No veo commits de la semana 06 (`s06 bloque 1`/`s06 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

### Nota rápida (2026-10-19) - s07
Veo que hoy subiste los dos bloques de la semana 5, bien que te estés poniendo al día. De la semana 07 todavía no veo commits (`s07 bloque 1`/`s07 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

## Revision 2 (semana 14)

| Instrumento | Peso | Nivel |
|---|---|---|
| Evidencias | 50% | Bueno |
| BITACORA.md | 30% | Bueno |
| Preguntas | 20% | 50.00 |

### Evidencias

Semanas 10 a 12 completas: PCA (92.70%), K-Means, DBSCAN con `eps = 1.20` y su tabla, y el autoencoder con `detector.pkl`, `anomalias.png` y umbral en el percentil 95. Tus 4 piezas raras son simuladas y lo dices.

La semana 13 tiene el código (`control.py` con el detector antes del clasificador y el caso `R` en `control.ino`), pero no hay evidencia de que corra. En tu `README.md` quedó la línea de la plantilla sin llenar: "*(Agrega aquí el enlace a tu video si lo subiste...)*". Por eso, y porque el percentil 95 no está justificado con tus números, el nivel es "bueno".

Ten presente lo que dice la semana 14: con solo 4 anomalías simuladas, un 4 de 4 dice poco.

### BITACORA.md

Semanas 10 a 12 con sus tablas (tabla cruzada, `eps`, detección). Faltan cosas:
- La semana 13 solo tiene un avance corto. No están el diagrama de decisión, por qué el detector va antes, el ejemplo de baja confianza ni la tabla de acciones.
- Las falsas alarmas no están medidas: dices "~5% teóricas".
- En la semana 10 quedó una nota de plantilla: "*(actualiza estos valores si la consola te muestra otros al correr el script...)*". Asegúrate de que esos números sean los que da tu script.

### Preguntas

- "¿Cuáles son los dos mecanismos para que tu sistema reconozca que no sabe?": elegiste "K-Means y DBSCAN". Los dos mecanismos son el detector de anomalías (piezas que no se parecen a nada conocido) y el umbral de confianza con `predict_proba` (piezas que quedan entre dos clases).
- La de tu proyecto (tus dos histogramas) la contestaste muy bien.

### Autoevaluacion entre pares (proyecto integrador)

Tomé tu autoevaluación de tu repositorio `autoeval-ia`. En la segunda línea pusiste `219400751.100` con punto en vez de coma; corrígelo para que se lea bien.

### Para la siguiente revision

Esta fue la última revisión del semestre. Si sigues con el sistema: una captura de la terminal donde se vea un rechazo, y completar la semana 13 de tu bitácora con su tabla de acciones.

### Calificacion final

| Rubro | Peso | Calificación |
|---|---|---|
| **Prácticas** | **35%** | **85.88** |
| Revisión 1 (semana 9) | 33% | 84.00 |
| Revisión 1: evidencias | 50% | 80.00 |
| Revisión 1: bitácora | 30% | 80.00 |
| Revisión 1: preguntas | 20% | 100.00 |
| Revisión 2 (semana 14) | 34% | 74.00 |
| Revisión 2: evidencias | 50% | 80.00 |
| Revisión 2: bitácora | 30% | 80.00 |
| Revisión 2: preguntas | 20% | 50.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| **Proyecto integrador** | **35%** | **97.73** |
| Revisión 1 (semana 9) | 33% | 100.00 |
| Revisión 1: evidencias | 45% | 100.00 |
| Revisión 1: bitácora | 25% | 100.00 |
| Revisión 1: preguntas | 20% | 100.00 |
| Revisión 1: autoevaluación | 10% | 100.00 |
| Revisión 2 (semana 14) | 34% | 93.33 |
| Revisión 2: evidencias | 45% | 100.00 |
| Revisión 2: bitácora | 25% | 100.00 |
| Revisión 2: preguntas | 20% | 66.67 |
| Revisión 2: autoevaluación | 10% | 100.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| Proyecto final de carrera | 20% | 100.00 |
| Actividades integradoras | 5% | 100.00 |
| Asistencia | 5% | 100.00 |
| Puntos extra | | +10.00 |
| Maqueta del integrador | | +1.00 |
| **Final** | | **100.00** |

```
Final = 0.35 * Prácticas + 0.35 * Proyecto integrador
      + 0.20 * Proyecto final de carrera
      + 0.05 * Actividades integradoras + 0.05 * Asistencia
      + Puntos extra + Maqueta del integrador
(la calificación final no pasa de 100)

Final = 0.35 * 85.88 + 0.35 * 97.73 + 0.20 * 100.00 + 0.05 * 100.00 + 0.05 * 100.00 + 10.00 + 1.00
      = 94.26 + 10.00 + 1.00
      = 105.26 -> 100.00
```
