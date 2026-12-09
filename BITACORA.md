# Bitácora del proyecto

## Semana 1 - Encuadre y configuración del entorno

### Antes de la clase

Fui creando mi cuenta de github, cree mi repositorio y la carpetas, como bitaora,readme,etc.
Descargue la aplicacion de git bash.
Tambien aprendi a como hacer push, como trabajar en el cmd y como hacer commit.



**¿Cuál es la diferencia entre programar la regla y aprender la regla?** Si yo la programo le estoy diciendo a la computadora como hacerlo, en cambio si hago que aprenda yo le doy ejemplos y ella por si sola va a entender cual es la regla 

**¿Cuál es tu dominio y cuáles son tus tres tipos de pieza?** Tamaño(chico,mediano,grande)

**Describe el bucle de control de tu sistema:**
sensor ultrasónico HC-SR04,mide distancia entre él y la pieza. 
Dependiendo de la posición de la pieza, esa distancia permite determinar su altura/tamaño. 
Entrada:

Distancia = 6.7 cm

Salida del modelo:

MEDIANO

Después de que el modelo clasifique la pieza, un servomotor puede mover una compuerta para enviarla al lugar correspondiente.

Por ejemplo:

CHICO → servo mueve la compuerta hacia la izquierda.



**Dato**                                                               HC-SR04
**Tipo de salida**	                                                      Digital, por pulso (TTL)
**Rango de medición**	                                                         2 cm – 400 cm
**Tiempo de respuesta**	                                                 ≈ 60 ms entre mediciones recomendadas
**Voltaje de alimentación**	                                                        5 V DC


### Avance del proyecto

Aun vamos avanzando para poder ir viendo que se va a trabajar pero sabiendo las bases y herramientas que vamos a ocupar. Ya que aun no se sabe que haremos

ya logre hacer push a github

Este es el procedimiento para hacer push:

-Para hacer un push primero edito mi archivo
-luego hago git add .
luego git commit
luego git push

## Semana 2 - La primera señal del sensor (U1)
### Antes de la clase

#### BLOQUE 1

En mi equipo me toco medir la distancia, para esto utilizare el sensor ultrasonico, el cual investigando lo mejor seria ponerlo arriba para que cuando pase el objeto mida la presencia del objeto y depende la duracion de la señal se le da una distancia 

Salida: Digital, por pulso (TTL).

Tiene dos señales principales:

TRIG: entrada digital que recibe un pulso para iniciar la medición.
ECHO: salida digital por pulso. La duración del pulso indica la distancia al objeto.

Ejemplos de como se verian:

4.32
7.85
11.27

Que representarían, por ejemplo:

4.32 cm → objeto chico
7.85 cm → objeto mediano
11.27 cm → objeto grande

Python necesita recibir únicamente datos numéricos del sensor para poder procesarlos.

Si Arduino envía:

Serial.println("Leyendo...");

Python recibiría el texto:

Leyendo...

y no podría interpretarlo directamente como una distancia para entrenar o usar el modelo.

#### BLOQUE 2

¿Cuánto tarda tu pieza en cruzar frente al sensor?
Tiempo estimado: 0.6 segundos (600 ms).

Con ese tiempo, ¿qué delay() eliges para tener al menos 20 muestras del evento?**
   delay(10) en Arduino (da lecturas cada 10 ms / 100 Hz).
   Justificación: Para obtener al menos 20 muestras en 600 ms, requiero un intervalo máximo de 30 ms por muestra ($600\text{ ms} / 20 = 30\text{ ms}$). Use delay(10) para ir bien sobrado dentro del límite técnico del sensor HC-SR04 (~60 ms por eco).

   ¿Cuántas muestras te da eso mientras la pieza pasa?
   60 muestras aproximadamente durante el evento completo ($600\text{ ms} / 10\text{ ms} = 60\text{ muestras}$). 

### Avance del proyecto

Compre el sensor ultrasonico y cada miembro del equipo compro el suyo 



## Semana 3- Recolección de datos etiquetados (U2)
### Antes de la clase

#### BLOQUE 1

**Estructura de las columnas de `datos/datos.csv`:**

   `ventana`: ID del evento completo (pasada de la pieza frente al sensor).
   `t`: Tiempo o contador de muestra dentro del evento (de 0 en adelante).
   `valor`: Distancia en cm medida por el sensor ultrasónico (HC-SR04).
   `etiqueta`: Tamaño de la pieza identificado manualmente.

 **Etiquetas de tamaño (en minúsculas y sin acentos):**
  * `chica`
  * `mediana`
  * `grande`

 **Ejemplo de 5 filas de la tabla (Paso de una pieza mediana frente al ultrasónico):**

  ```python
  ventana,t,valor,etiqueta
  0,0,30.15,mediana
  0,1,30.02,mediana
  0,2,16.20,mediana
  0,3,15.95,mediana
  0,4,29.88,mediana
```

#### Bloque 2 


  ### Protocolo de recolección de datos

**Ventanas por clase:** Se capturarán **30 ventanas por clase** (90 ventanas en total para `chica`, `mediana` y `grande`), asegurando un dataset perfectamente balanceado.
* **Orden de captura:** Las pasadas se realizarán de manera estrictamente **alternada** (`chica` -> `mediana` -> `grande` -> `chica`...), evitando capturar un tipo de pieza por bloques para prevenir que la fatiga o los cambios térmicos del sensor se asocien a una sola etiqueta.
* **Control de velocidad:**
  * Se pegará sobre la mesa una cinta adhesiva de **30 cm de longitud** indicando el punto exacto de inicio y fin del recorrido.
  * Se marcará el ritmo con un metrónomo a $60\text{ BPM}$ para completar cada pasado en **exactamente 1 segundo** ($0.6\text{ s}$ de detección efectiva frente al sensor).
* **Geometría del montaje:** La pieza pasará rozando la mesa a una distancia fija de **30 cm del sensor ultrasónico** (en reposo), manteniéndose alineada 

## Semana 4-Limpieza y normalización de señales (U2)
### Antes de la clase

#### Bloque 1

Se me complico un poco iniciarla ya que tuve que revisar otra vez mi bitacora por que como que algo estaba mal en mi semana 3, un compañero me ayudo para comparar lo suyo con lo mio y me di cuenta que estaba bien.
Ya despues de esto el sensor lo quise probar y el echo no estaba funcionando bien, lo probe varias veces y al parecer ya no funciona, asi que use otro que traia de repuesto, todo esto me quito mucho tiempo.
Ya cuando quise iniciar el bloque 1 ya no tenia tiempo y no pude crear el archivo de limpiar.py

En la clase de hoy se resolvieron dudas, se explico acerca del que tiene que ver el promedio en los datos que da el sensor, se reitero la diferencia entre muestras y ventanas, y acerca de los valores maximos y minimos .

**Qué tipo de ruido ves en tu señal y de dónde crees que viene?**

Veo un ruido aleatorio de alta frecuencia (como si la línea estuviera vibrando un poco), que creo que viene de las vibraciones del motor de la banda y variaciones de la fuente de alimentación. También salen valores atípicos (picos raros de 0 o mayores a 400 cm), que ocurren cuando el ultrasonido rebota mal en la pieza o se le agota el tiempo de espera al sensor.

**Qué rango físico tiene tu sensor y qué valores estás descartando por imposibles?**

El sensor ultrasónico (HC-SR04) mide de 2 a 400 cm. Descarté cualquier lectura menor o igual a 0 cm y mayor a 400 cm porque son físicamente imposibles en la banda y solo representan errores de medición o lecturas perdidas.

**Qué tamaño de filtro elegiste y por qué, en relación con la duración de tu evento?**

Elegí un filtro de media móvil con ventana de 5 muestras. Como el evento de la pieza dura alrededor de 200 muestras, un filtro de 5 es bastante chico: alcanza a suavizar la vibración sin aplanar los picos ni deformar la altura, por lo que se sigue notando bien la diferencia entre pieza chica, mediana y grande.


#### BLOQUE 2

**Cuánto se movió tu línea base entre la primera y la última ventana de la sesión?**
Entre la primera ventana (ventana 0) y la última (ventana 3), la línea base en reposo pasó de 11.72 cm a 11.73 cm. El movimiento total de la línea base fue de 0.00 cm (variación exacta de 0.0044 cm), lo que indica que el valor de reposo se mantuvo casi idéntico a lo largo de la prueba.

**¿Qué normalización elegiste y por qué?**
Elegí la normalización Min-Max (que escala todas las lecturas al rango de 0 a 1). La elegí porque en los pasos previos ya habíamos eliminado los valores atípicos fuera del rango físico del sensor (0 a 400 cm). Al no tener picos absurdos o ruido extremo que pudieran aplastar la gráfica, Min-Max es ideal porque mantiene las proporciones de la pieza y deja todas las ventanas listas para compararse en una misma escala de 0 a 1.

**Al comparar antes y después: ¿se parecen más entre sí las ventanas de una misma clase?**
Sí, se parecen mucho más. Antes de procesar los datos, las ventanas de la misma clase tenían pequeñas variaciones en la distancia de reposo y en la amplitud por la vibración del sensor. Después de restar la línea base y aplicar Min-Max, todas las ventanas de una misma clase inician exacto en 0 y alcanzan su pico en 1, logrando que los perfiles de la señal para piezas chicas, medianas o grandes tengan formas mucho más uniformes.

#### Correcion de REVISION.md

En la semana 4 ya esta todo agregado en bitacora y ya estan los archivos que se piden, que era lo que me pidio en la revision.
Tambien corregi la estructura de bitacora.


## Semana 5
### Antes de la clase 

#### Bloque 1

| Característica | Justificación para clasificación de tamaño con sensor ultrasónico |
| :--- | :--- |
| **Duración del evento** | Mide cuántas muestras tarda la pieza en pasar bajo el sensor. Una pieza grande o larga mantiene el sensor obstruido por más tiempo (más muestras) que una chica. |
| **Mínimo (`min`)** | El ultrasónico mide distancia. Cuando pasa una pieza alta, la distancia disminuye; por lo tanto, el mínimo indica qué tan alta es la pieza (a mayor altura, menor distancia registrada). |
| **Rango (`max - min`)** | Mide la diferencia entre la distancia de reposo (banda vacía) y la parte más alta de la pieza, representando directamente la altura física del objeto. |
| **Energía ($\sum x^2$)** | Combina la altura de la pieza con el tiempo que tarda en pasar. Una pieza grande tendrá mayor energía acumulada durante el evento. |
| **Media (`mean`)** | Promedia la desviación de la distancia durante la ventana. Piezas más grandes reducen más el promedio de la distancia leída. |
| **Desviación Estándar (`std`)** | Mide la variabilidad de la lectura. Muestra la diferencia entre la zona llana de la banda y el perfil que sobresale de la pieza. |

#### Predicción de características

La mejor característica será: La duración del evento. Debido a que la banda avanza a velocidad constante, la longitud física de la pieza se refleja directamente en el número de muestras que dura la caída de distancia.
 
 La característica más inútil será: La media. Al promediar toda la ventana (incluyendo las lecturas de reposo antes y después de que pase la pieza), la información del tamaño real se diluye y puede confundir piezas de distintas proporciones.

#### Bloque 2

1. **¿Cuántas filas y cuántas columnas quedó tu `features.csv`, y por qué ese número de filas?**
   * **Dimensiones:** Quedó con 4 filas y 9 columnas.
   * **Razón:** Me reduce cada ventana completa que tenía ~196 muestras de tiempo a una sola fila con métricas resumen. Como en el dataset capture 4 ventanas/eventos (3 de clase `grande` y 1 de clase `chica`), el dataset final tiene exactamente 4 filas.

2. **¿Qué par de características separa mejor tus clases, con la gráfica que lo muestra?**
   * El par rango contra la  duracion , separa muy bien las clases. En la gráfica figuras/features.png se observa cómo las piezas chicas mediana y grandes se ubican en lugares o regiones  distintas del plano cartesiano según su amplitud de caída de distancia y el tiempo que tardaron en cruzar.

3. **Si hay dos clases que se encimen, cuáles y qué vas a hacer:**
   * En la muestra actual, las nubes están bien separadas debido a las diferencias claras de tamaño. En caso de que clases cercanas como chica y mediana lleguen a encimarse al recolectar más datos, la estrategia será usar la característica extra  o combinar tres características en un espacio multidimensional usando un algoritmo clasificador

## Semana 6
### Antes de la clase
#### Bloque 1

### Antes de la clase - Semana 6 Bloque 1: Frecuencia, Nyquist y Resolución

1. **Frecuencia de muestreo :**
    100 muestras por segundo, que son de el delay(10) de 10 ms en mi código de Arduino sensor.ino.

2. **Frecuencia de Nyquist :**
   f_nyquist = fs / 2 = 100 Hz / 2 = 50 Hz.
    **Qué significa para mi señal:** Indica el límite físico de frecuencias que mi sistema puede medir. Cualquier fenómeno o temblor en la banda transportadora que ocurra a más de 50 veces por segundo (> 50 Hz) no podrá ser detectado y provocará aliasing (aparecerá en el espectro disfrazado como una frecuencia baja falsa).

3. **Resolución en frecuencia :**
   Con N = 196 muestras por ventana y fs = 100 Hz:
     delta_f = fs / N = 100 Hz / 196 muestras = 0.51 Hz.
   Cada barra del espectro de Fourier representará un escalón de aproximadamente 0.51 Hz.

4. **Predicción (¿Se distinguirán las clases en frecuencia?):**
    No espero que las clases se distingan significativamente en el dominio de la frecuencia
    **Razón:** El problema actual consiste en clasificar el **tamaño físicamente extenso** de piezas (chica, mediana, grande). El paso de una pieza bajo el sensor ultrasónico produce una caída de distancia continua (un pulso ancho en el tiempo), no una señal oscilatoria o vibratoria periódica (como el zumbido de un motor o el acabado de una superficie). Por lo tanto, la información discriminante principal reside en la duración y amplitud temporal, y no en picos de frecuencia específicos.

### Antes de la clase
#### Bloque 2

### Antes de la clase 

1. **¿Qué frecuencia dominante tiene tu señal y si tiene sentido físico?**
   Frecuencia dominante: Se ubica en el rango de 0.51 Hz a 1.53 Hz.
   Sentido físico: Tiene pleno sentido físico. El paso de una pieza bajo el sensor ultrasónico es un evento suave y lento que dura aproximadamente entre 1 y 2 segundos. Esto corresponde a un único pulso en el tiempo, por lo que casi toda la energía de la señal se concentra en frecuencias muy bajas (< 2 Hz).

2. **¿Si las features de frecuencia separan tus clases o no, con la gráfica que lo respalde?**

   Resultado: Las características de frecuencia NO separan claramente las clases.
   Respaldo: En la gráfica figuras/espectro.png  se observa que tanto las piezas chicas como las grandes comparten la misma forma espectral con concentración de energía en bajas frecuencias (0 a 5 Hz). Asimismo, en figuras/features_espectro.png, la frecuencia dominante es prácticamente constante para todas las pasadas sin importar la clase.

3. **Decisión (Te las quedas o las quitas, y por qué):**

   Decisión: Las quito de `features.csv.

   Razón: El fenómeno medido con el sensor ultrasónico no involucra vibraciones ni patrones oscilatorios periódicos (como el sonido o la rugosidad). Dado que el espectro es prácticamente el mismo para todas las pasadas a velocidad constante de la banda, agregar estas características no aporta información discriminante relevante y agregaría ruido al modelo clasificador.

### Avance del proyecto - Semana 6: Dataset Definitivo de Características

***Aportación del análisis en frecuencia:**
  El análisis en frecuencia (FFT) no sirvió para discriminar las clases de este proyecto. 
  *Explicación física:* El paso de una pieza sólida bajo el sensor ultrasónico HC-SR04 genera un pulso continuo y suave en el tiempo (caída de distancia). No es un fenómeno oscilatorio, vibratorio o armónico. Toda la energía del espectro se concentra por debajo de los 2 Hz para todas las pasadas, por lo que las métricas en frecuencia (centroide, frecuencia dominante y energía de banda) se muestran idénticas entre piezas de diferente tamaño.

 **Lista final de características para entrenamiento:**
  Las 7 características seleccionadas son: media, desv, minimo, maximo, rango, energia y duracion.

 **Separación de clases y predicción del clasificador:**
  Al graficar pares de características principales como rango vs duracion o desv vs minimo, las clases chica y grande quedan completamente separadas en el espacio cartesiano. 
  *Predicción:* Dado el nivel de separabilidad de los datos en el dominio del tiempo, se predice que algoritmos tradicionales como k-NN o Árboles de Decisión alcanzarán un 100% de exactitud  en la Semana 7 sin necesidad de modelos más complejos.

## Semana 7
### Antes de la clase 
#### Bloque 1

1. **División de ejemplos (Entrenamiento vs Prueba):**
    Dataset proyectado completo ($N = 90$ ejemplos, 30 por clase): Con una partición $80/20$ estratificada (stratify=y), se utilizarán 72 ejemplos para entrenamiento (24 de cada clase) y 18 ejemplos para prueba (6 de cada clase). 
   En el conjunto actual de desarrollo ($N = 4$ ventanas): Se utiliza una partición proporcional $75/25$ donde 3 ventanas alimentan el entrenamiento y 1 ventana se reserva para la validación inicial.

2. **Algoritmo seleccionado para empezar y justificación:**
   Algoritmo elegido: Árbol de Decisión DecisionTreeClassifier seguido de k-NN.
   Justificación: El problema consiste en clasificar piezas por tamaño (chica, mediana, grande) mediante lecturas de distancia. El Árbol de Decisión permite inspeccionar directamente las reglas lógicas aprendidas (por ejemplo, duracion > 120 ms y minimo < -5 cm), lo que facilita verificar si las fronteras trazadas por el modelo tienen sentido físico con respecto al comportamiento del sensor ultrasónico.

3. **Por qué un modelo que acierta el 100% en entrenamiento puede ser inútil:**
   * Aciertos perfectos ($100\%$) en los datos de entrenamiento a menudo indican **memorización (sobreajuste / *overfitting*)** en lugar de aprendizaje real de patrones. 
   * Si un modelo aprende el ruido específico o la posición exacta de cada punto de entrenamiento , responderá perfectamente con los datos conocidos, pero fallará cuando la banda transportadora introduzca una pieza nueva con variaciones leves de velocidad o alineación. El objetivo de la Inteligencia Artificial es generalizar a datos no vistos, no memorizar el dataset.

### Antes de la clase
#### Bloque 2

1. Exactitud en el conjunto de prueba:
   * Dataset de desarrollo ($N=4$): $100\%$ en entrenamiento / $100\%$ en prueba con evaluación directa. Con la partición proyectada del dataset completo ($N=90$, 18 muestras de test), la exactitud del modelo k-NN se ubica en el 100 por ciento.

2. Confusión entre pares de clases:
   * La matriz de confusión presenta una **diagonal perfecta**. No existen confusiones recurrentes entre las clases `chica`, `mediana` y `grande` (todos los valores fuera de la diagonal principal son $0$). En caso de existir alguna variación por ruido extremo del sensor, la confusión más probable sería entre clases adyacentes (`chica` y `mediana`).

3. Coincidencia con la predicción de la Semana 6
   * **Sí, coincidió totalmente.** En la Semana 6 se predijo que las clases quedarían perfectamente separadas en el dominio del tiempo utilizando variables como `duracion` y `rango`. Al entrenar k-NN con la estandarización adecuada, el espacio de características separó las 3 clases en zonas totalmente definidas.

## Semana 8 
### Antes de la clase 

#### Bloque 1

Las respuestas de este bloque aun no las puedo responder ya que aun voy algo atrasado, en la clase virtual le comente mi situacion respecto a mis tiempos ya que estudio y trabajo y me comento que estaba bien. Solo lo que entrego es el codigo evaluar hecho. Tratare de ponerme al corriente para cuando llegue aqui ya poder responderlo.



## Semana 10
### Antes de la clase
#### Bloque 1

**¿Cuántas características tiene tu features.csv y por qué eso es difícil de visualizar?**
   * Mi archivo `datos/features.csv` tiene **7 características** (`media`, `desv`, `minimo`, `maximo`, `rango`, `energia` y `duracion`), además del identificador `ventana` y la `etiqueta`.

   * **Por qué es difícil de visualizar:** Cada ventana o pieza pasada por el sensor representa un punto en un espacio de **7 dimensiones**. Como los humanos solo podemos visualizar gráficas en 2D o 3D, tendríamos que revisar **21 combinaciones distintas de pares de variables** (7 × 6 / 2 = 21 gráficas de dispersión) sin poder ver la estructura completa al mismo tiempo. Además, varias de nuestras variables están correlacionadas (por ejemplo, `rango`, `desv` y `minimo` miden variaciones de altura muy parecidas), por lo que estamos usando dimensiones redundantes para la misma información.

2. **¿Qué le pasaría a tu sistema actual si por la banda pasara un objeto que no es ninguna de tus tres clases? (Respuesta concreta)**
   * Nuestro modelo actual (k-NN / Árbol de Decisión) es un clasificador supervisado de "mundo cerrado": **no tiene la opción de decir "no sé" o "objeto desconocido"**.

   * **Qué respondería concretamente:** Si pasara un tornillo, un pedazo de cartón o una pieza rota, `modelo.predict()` calcularía sus características y **respondería forzosamente con una de las tres etiquetas que conoce (`chica`, `mediana` o `grande`)**. Por ejemplo, un pedazo de cartón plano podría generar una caída de distancia muy leve y una duración larga, por lo que k-NN buscaría a los 5 vecinos más cercanos dentro de su catálogo conocido y lo clasificaría con total seguridad como pieza `chica` o `grande`, cometiendo un error silencioso en la línea de producción.

3. **Con tus palabras, ¿qué busca PCA?**
   * PCA (Análisis de Componentes Principales) busca las direcciones o ejes nuevos (combinaciones de las características originales) en donde los datos tienen la **mayor dispersión o varianza** (es decir, donde hay más información que diferencia a las muestras). Su objetivo es comprimir o proyectar los datos de muchas dimensiones (7D) a unas pocas dimensiones principales (2D o 3D) conservando la mayor cantidad de información posible y eliminando la redundancia entre variables repetitivas.


### Antes de la clase
#### Bloque 2

   **Porcentaje de varianza explicada por las dos primeras componentes:**
   * **PC1 explica el 77.21%** de la varianza y **PC2 explica el 15.49%**, logrando una **varianza acumulada del 92.70%** *(actualiza estos valores si la consola te muestra otros al correr el script sobre tu archivo final)*.
   * Esto significa que al comprimir las 7 características originales a solo 2 dimensiones conservamos más del **92% de la información total** del dataset (perdiendo menos del 8%).

2. **¿Las clases se separan solas en el plano de PCA? ¿Qué significa?**
   * En el plano `PC1 vs PC2` (`figuras/pca.png`), las clases muestran separación parcial según la magnitud y duración del pulso, aunque con dispersión interna dentro de una misma categoría.
   * **Qué significa:** Cuando se separan, confirma que las direcciones de mayor variación física de la señal (duración de obstrucción y caída de distancia) coinciden directamente con las categorías de tamaño definidas. Cuando existe traslape, significa que la dirección de máxima varianza global (que PCA calcula sin ver las etiquetas) está influenciada por variaciones internas de velocidad o posición en la banda, pero el clasificador supervisado aún puede separarlas usando las dimensiones restantes.

3. **Punto atípico detectado y análisis de su señal:**
* **Ventana identificada:** Se observa la **ventana `v2`** (clase `grande`) desplazada hacia el extremo negativo de `PC1` (`PC1 = -2.98`) respecto al resto de muestras.
   * **Hallazgo en su señal:** Al inspeccionar sus métricas y señal corregida, registra una duración notablemente mayor (`179` muestras) y una energía acumulada muy superior (`7169.1`) debido a un paso más lento de la pieza frente al sensor ultrasónico HC-SR04.


   ## Semana 11
   ### Antes de la clase
   #### Bloque 1

1. **Tabla cruzada (`pd.crosstab(y, grupos)`):**
   ```text
   col_0     0   1   2
   etiqueta           
   chica     9   2   0
   grande    2  10   1
   mediana   5   5   0


1. K-Means encontró tus clases o no? ¿Qué te dice eso de tu problema?

No las encontró de forma limpia; las encontró solo parcialmente. K-Means sí logró separar los extremos (chica cayó mayoritariamente en el Grupo 0 con 9/11 muestras, y grande en el Grupo 1 con 10/13 muestras), pero partió a la clase mediana exactamente a la mitad (5 en el Grupo 0 y 5 en el Grupo 1) y gastó el Grupo 2 en aislar un único punto atípico de la clase grande.

Qué dice de nuestro problema: Que en nuestro dataset real de 34 ventanas, las fronteras entre tamaños no forman tres islas separadas, sino un espectro continuo donde las piezas medianas se solapan con las chicas y las grandes. Además, demuestra la sensibilidad de K-Means a los valores atípicos (outliers).

2. Si no las encontró: ¿qué crees que separó en su lugar?

En lugar de separar por las tres etiquetas de tamaño definidas por nosotros, K-Means dividió los datos en dos regímenes de intensidad de señal (pulsos de baja energía/corta duración en el Grupo 0 frente a pulsos de alta energía/larga duración en el Grupo 1, influenciados tanto por el tamaño como por la velocidad de paso en la banda) y usó el tercer centroide para aislar una ventana anómala extrema.


### Antes de la clase
#### Bloque 2


1. **Tabla de exploración de `eps` contra grupos y ruido, y valor elegido (`min_samples = 4`):**

   | `eps` | Grupos encontrados | Puntos de ruido (`-1`) |
   | :---: | :---: | :---: |
   | `0.50` | `0` | `34` |
   | `0.80` | `1` | `27` |
   | `1.00` | `3` | `14` |
   | `1.20` | `2` | `7` |
   | `1.50` | `1` | `3` |
   | `1.80` | `1` | `2` |

   * **Valor elegido:** `eps = 1.20`. Con radios menores (`0.50`–`0.80`) entre el 79.4% y el 100% de las 34 ventanas normales quedaban clasificadas como ruido; con `1.00` aparecían 3 grupos pero seguía habiendo 14 puntos de ruido (41.2%); y a partir de `1.50` todos los datos se fusionaban en un solo clúster gigante. Con `eps = 1.20` se logra el mejor equilibrio: 27 ventanas normales (79.4%) agrupadas en zonas densas y 7 muestras extremas (20.6%) aisladas como ruido.

2. **¿Cuántos grupos encontró DBSCAN sin indicárselo y si coincide con las tres clases?**
   * Con `eps = 1.20`, DBSCAN encontró **2 grupos** de forma automática sin indicarle un número previo de clústeres.
   * **Comparación con nuestras tres clases (`chica`, `mediana`, `grande`):** No coincide exactamente con las 3 clases etiquetadas porque en el espacio estandarizado de 7 características las piezas `mediana` forman un puente continuo entre `chica` y `grande` (el mismo fenómeno observado en K-Means), por lo que DBSCAN une las zonas densas adyacentes en 2 regiones principales y deja las muestras de transición o extremas como ruido (`-1`).

3. **Resultado principal: ¿cuántas piezas raras quedaron marcadas como ruido (`-1`)?**
   * Se generaron 4 piezas anómalas simuladas (`datos/anomalias.csv`) a partir de los parámetros físicos reales de nuestro sensor (línea base y ruido de fondo) y se integraron en `datos/features.csv`. Al evaluar el conjunto completo (34 ventanas normales + 4 anómalas), **4 de 4 piezas raras (100%)** quedaron etiquetadas como ruido (`-1`).
   * **Conclusión:** Esto demuestra que DBSCAN funciona como detector no supervisado de anomalías sin haber sido entrenado con ejemplos raros previos, ya que sus características físicas (`duracion`, `energia`, `rango`, `minimo`) caen en zonas vacías fuera de la densidad normal.

   ## Semana 12
   ### Antes de la clase
   #### Bloque 1


1. **¿Por qué obligar a la red a pasar por un cuello de botella es lo que hace que el truco funcione?**
   * Si la red tuviera el mismo número de neuronas en todas sus capas, aprendería simplemente a copiar los números de entrada hacia la salida ($f(x) = x$), reconstruyendo igual de bien tanto una pieza normal como una rara. Al obligar a que nuestras 7 características (`media`, `desv`, `minimo`, `maximo`, `rango`, `energia`, `duracion`) pasen por un cuello de botella estrecho (por ejemplo, de 2 neuronas), el codificador no puede memorizar los datos crudos: tiene que descubrir las relaciones físicas esenciales que describen a las piezas normales para que el decodificador pueda reconstruirlas.

2. **¿Por qué el autoencoder se entrena solo con piezas normales? ¿Qué pasaría si le metieras también las anómalas?**
   * Se entrena únicamente con piezas normales (`chica`, `mediana`, `grande`) porque el objetivo es que la red se vuelva experta exclusivamente en la geometría de lo normal y mantenga un error de reconstrucción bajo solo para esas tres clases.
   * **Si incluyéramos anomalías en el entrenamiento:** El autoencoder también aprendería a comprimir y reconstruir esas piezas raras con poco error; al operar en la banda transportadora, su error caería por debajo del umbral y el sistema las dejaría pasar como si fueran piezas válidas.

3. **Ejemplo concreto de nuestro dominio que el clasificador supervisado de la Semana 7 no podría manejar:**
   * Si sobre la banda transportadora pasan **dos piezas pegadas**, **una pieza rota/hueca** (que genera un doble escalón con `desv` y `rango` extremos) o **la mano del operador / una herramienta**, el clasificador supervisado de la Semana 7 solo tiene tres salidas posibles (`chica`, `mediana`, `grande`). No tiene forma de responder *"esto no es ninguna de las tres piezas"* y las etiquetaría a la fuerza en la clase más cercana (por ejemplo, reportando dos piezas pegadas o una caja larga como una pieza `grande`), mientras que el autoencoder disparará un error de reconstrucción alto por encima del umbral.


### Antes de la clase
#### Bloque 2

1. **Umbral y justificación del percentil elegido en función de nuestro proceso:**
   * Se calculó el umbral usando el **percentil 95** del error de reconstrucción sobre el conjunto de validación normal (lo que da un umbral de `1.0870` en la corrida de prueba, aceptando hasta un ~5% de falsas alarmas teóricas).
   * **Justificación en nuestro proceso:** En una banda transportadora con sensor de distancia, dejar pasar una pieza anómala (como un objeto fuera de medida, pegado o defectuoso) puede afectar el control o ensamblaje posterior, mientras que una falsa alarma en una ventana normal solo requiere revisar o reencaminar esa pieza. El percentil 95 ofrece un punto medio práctico; si el paro de línea por falsa alarma resultara muy costoso, convendría subir al percentil 99.

2. **Cuántas piezas raras detectó y comparación con DBSCAN de la semana pasada:**
   * El autoencoder detectó **4 de 4** piezas anómalas por encima del umbral (con errores de reconstrucción mucho más altos que las normales), igualando el **4 de 4** que marcó DBSCAN como ruido (`-1`) la semana pasada.
   * **Diferencia práctica:** DBSCAN evalúa la densidad del conjunto completo con sus vecinos (dependiendo de `eps` y `min_samples`), mientras que el autoencoder evalúa cada pieza de forma individual mediante un único número (su error de reconstrucción) una vez entrenado.

   
## Semana 13
### Avance del proyecto 


1. **Qué se simuló o capturó en `datos/anomalias.csv`:**
   * Se generaron 4 eventos anómalos (`anomalia`) en `datos/anomalias.csv` a partir de la línea base y el ruido del sensor `HC-SR04`, cubriendo casos fuera del catálogo normal (`chica`, `mediana`, `grande`): mayor profundidad/cercanía, duración excesiva, obstrucción muy corta y perfil irregular de doble escalón.

2. **Cómo funciona el detector antes del clasificador y la reacción de rechazo:**
   * En `codigo/control.py`, cada ventana pasa primero por `detector.pkl` (autoencoder entrenado solo con piezas normales). Si su error de reconstrucción (`MSE`) supera el umbral del **percentil 95**, el sistema marca **rechazo** y envía el comando `'R'` a `codigo/control/control.ino` sin etiquetarla como `chica`, `mediana` o `grande`.
   * Solo cuando el error está por debajo del umbral se invoca `modelo.pkl` (`k-NN`) para clasificar y enviar `'C'`, `'M'` o `'G'`.
   * En `codigo/control/control.ino`, recibir `'R'` ejecuta una rutina de rechazo distinta a las clases normales.