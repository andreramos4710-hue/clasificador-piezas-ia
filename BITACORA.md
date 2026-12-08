# Bitácora del proyecto
## Semana 1 Encuadre y configuración del entorno
### Antes de la clase

Se descarga el programa que vamos a utilizar durante el semestre y se configuro el entorno, se configuro nustros repositorio, la busqueda de cosasa mas eficaz utilizando material adquirido, configurando entornos y todo lo que necesita

¿Cuál es la diferencia entre programar la regla y aprender la regla? Programar la regla: se define explícitamente qué hacer en cada caso y Aprender la regla: se entrena con ejemplos y el sistema generaliza. 

¿Cuál es tu dominio y cuáles son tus tres tipos de pieza? procesamiento de información y asistencia técnica.
1. Pregunta factual → requiere búsqueda y cita.

2. Problema técnico → requiere diagnóstico y guía paso a paso.

3. Creatividad aplicada → requiere ejemplos, tablas, mapas o brainstorming.

- Describe el bucle de control de tu sistema: Sensor (entrada): el texto del usuario (palabras, contexto, idioma).

Modelo (decisión): clasifica si es factual, técnico o creativo y decide la estrategia.

Actuador (salida):

- Si es factual, entrego respuesta con fuentes.

- Si es técnico, doy pasos concretos y verificables.
  
- Si es creativo, genero comparaciones, tablas o ideas nuevas.

### Avance del proyecto

prueba agregar
Este es el procedimiento para hacer push:
- Para hacer push primero edito
- Luego hago git add .
- Luego git commit
- Luego git push
_______________________________________________________________________________________________________________________________________________
## Semana  2 La primera señal del sensor
### Antes de clase 
#### Bloque 1 Cómo se hablan el Arduino y Python

 1. Que sensor vas a usar y que tipo de salida tiene: usare el sensor tcrt5000 el cual va a ser para detectar el color de los objectos y es de una salida analogica

 2. Tres líneas de ejemplo tal como se van a ver saliendo de tu Arduino, con valores plausibles para tu caso. 
 - 996
 - 1015
 - 1018

 3. Por qué el Arduino no puede mandar Serial.println("Leyendo...").
 El Arduino manda solo datos, nunca mensajes para humanos.

#### Bloque 2 leerlo desde Python, y a qué velocidad

Para esta práctica se utilizó un sensor TCR5000 mediante su salida analógica (AO), conectada a la entrada A0 del Arduino.

1. ¿Cuánto tarda la pieza en cruzar frente al sensor?

Se estima que la pieza tarda aproximadamente 0.5 segundos en cruzar frente al sensor TCR5000.

2. ¿Qué delay se necesita para tener al menos 20 muestras del evento?

Se necesitan al menos 20 muestras durante los 0.5 segundos que tarda la pieza en pasar.

Se realiza el cálculo:

0.5 s ÷ 20 muestras = 0.025 s

Por lo tanto:

0.025 s = 25 ms

El delay máximo sería de 25 ms.

3. ¿Cuántas muestras da eso mientras la pieza pasa?

Con un delay de 20  se obtiene aproximadamente:

1000 ms ÷ 20 ms = 50 muestras por segundo

Como la pieza tarda aproximadamente 0.5 segundos:

0.5 s × 50 muestras/s = 25 muestras

Por lo tanto, se obtienen aproximadamente 25 muestras mientras la pieza pasa frente al sensor.

Esto supera las 20 muestras mínimas solicitadas.

4. Ajuste del delay en sensor.ino, el delay queda en 20 
_______________________________________________________________________________________________________________________________________________
## Semana 3 Recolección de datos etiquetados
### Antes de clase 
#### Bloque 1 Qué es un dataset etiquetado

1. las columnas que son exactas de tu datos.csv, en el cual contene cada uno del nombre de cada unaa y que guarda:
ventana,P,Valor,Tipo

2. tus etiquetas, escritas tal cual como van a aparecer en el archivo:
Rojo,Blanco,Negro

3. cinco filas de ejemplo de tu tabla, con valores plausibles de tu sensor: 
523 blanco 
410 rojo 
85 negro 

#### Bloque 2 El protocolo de recolección
1. ¿Cuántas ventanas por clase vas a capturar?
30 por cada una de las clases 
2. ¿En qué orden? 
Blanco Rojo Negro 
3. ¿Cómo vas a mantener pareja la velocidad de la mano, en concreto? 
voy a marcar una linea de 15 cm, y mi sensor va a estra ubicado en 5cm. 
4. ¿A qué distancia del sensor va a pasar la pieza? 
Aproximadamente a 3cm 

### Avance del proyecto
difinir las databases que se van a usar en cada uno de nuestros sensores y marcando las etiquetas que cada uno va a usar. 
_______________________________________________________________________________________________________________________________________________
## Semana 4 Limpieza y normalización de señales
### Antes de clase 
#### bloque 1 El ruido y cómo se quita
 
1. ¿Qué tipo de ruido ves en tu señal y de dónde crees que viene? 
El sensor presentar pequeñas variaciones en las lecturas debido a interferencias eléctricas, cables,o cambios de luz del salon que interfieren en varias ocasiones. 
2. ¿Qué rango físico tiene tu sensor y qué valores estás descartando por imposibles?
El Arduino mide valores de 0 a 1023. Los valores fuera de este rango se consideran incorrectos y se eliminan.
3. ¿Qué tamaño de filtro elegiste y por qué, en relación con la duración de tu evento?
Se eligió un filtro de 5 muestras porque cada ventana tiene 200 muestras. Esto ayuda a reducir el ruido sin cambiar demasiado la señal.

#### Bloque 2  Poner todas las ventanas en la misma escala

1. ¿Cuánto se movió tu línea base entre la primera y la última ventana de la sesión?
La línea base se calculó utilizando el promedio de las primeras 20 muestras de cada ventana. Al comparar la primera y la última ventana hubo una deriva en la señal.
2. ¿Qué normalización elegiste y por qué?
Elegí la normalización Min-Max, porque las lecturas del sensor tienen un rango conocido y permite llevar los valores a un rango de 0 a 1, facilitando el procesamiento posterior del clasificador.
3. ¿Al comparar antes y después: ¿se parecen más entre sí las ventanas de una misma clase?
Después de corregir la línea base, las ventanas de una misma clase presentan formas más parecidas y comienzan cerca de un mismo nivel, ayudando a identificar las diferencias entre las piezas y no las variaciones. 

### Avance del proyecto
1. ¿Qué le hiciste a tu señal, en orden, y por qué en ese orden?
Primero se revisaron los datos obtenidos del sensor TCR5000 para eliminar valores inválidos. Después se aplicó un filtro de media móvil para reducir el ruido de las mediciones. Finalmente, se conservaron los valores de intensidad de cada color para mantener las diferencias entre blanco, rojo y negro, generando el archivo `datos_limpios.csv`.
2. ¿Qué tanto se parecen entre sí las ventanas de una misma clase después de limpiar, comparado con antes?**
Después de aplicar la limpieza, las señales de un mismo color presentan un comportamiento más uniforme y con menos variaciones de ruido. En comparación con las señales originales, las ventanas deberían mostrar mayor estabilidad, facilitando la identificación de las características de cada color.
3. Si dos de tus clases se traslapan, ¿qué vas a hacer al respecto?
Si las señales de dos colores presentan valores similares, se pueden revisar las condiciones de medición, como la iluminación y la distancia entre el sensor y la superficie. También se pueden capturar nuevas muestras y utilizar características temporales y espectrales para mejorar la clasificación de los colores.
_______________________________________________________________________________________________________________________________________________
## Semana 5 Características en el dominio del tiempo 
### Antes de clase 
#### Bloque 1 Por qué una ventana no le sirve al modelo

| Característica      | ¿Por qué debería distinguir mis clases?                             |
| ------------------- | ------------------------------------------------------------------- |
| Media               | Permite conocer el valor promedio que genera cada color.            |
| Desviación estándar | Indica cuánto cambia la señal mientras el sensor detecta la pieza.  |
| Mínimo              | Puede mostrar qué tan baja llega la señal para cada color.          |
| Máximo              | Permite comparar el valor más alto producido por cada color.        |
| Rango               | Muestra la diferencia entre el valor máximo y mínimo de cada pieza. |
| Duración            | Indica cuánto tiempo permanece la pieza frente al sensor.           |

Predicción: Creo que el mínimo será la característica más útil porque cada color puede reflejar diferente cantidad de luz. La duración podría ser la menos útil porque depende de la velocidad con la que pase la pieza frente al sensor.

#### Bloque 2 Features.py y la tabla final

1. ¿Cuántas filas y cuántas columnas quedó tu features.csv, y por qué ese número de filas?
El archivo features.csv quedó con 90 filas y 9 columnas. Las 90 filas corresponden a las ventanas obtenidas de las tres clases: Blanco, Negro y Rojo, y las columnas corresponden a las características calculadas de cada ventana.
2. ¿Qué par de características separa mejor tus clases, con la gráfica que lo muestra?
Al analizar el diagrama de dispersión de rango vs duración, se observa que estas características permiten diferenciar la clase Negro, pero no separan correctamente las clases Blanco y Rojo, ya que sus puntos se encuentran encimados. Por lo tanto, es necesario probar otros pares de características para encontrar una mejor separación entre las tres clases.
3. ¿Si hay dos clases que se encimen, ¿cuáles y qué vas a hacer?
Las clases Blanco y Rojo se encuentran encimadas en la gráfica de rango vs duración, debido a que presentan valores muy similares. Para mejorar la separación, se probarán otras características, como media vs energía y desviación estándar vs rango, con el objetivo de encontrar un par que permita distinguir mejor las tres clases.

### Avance del proyecto
Se empezo con la creacion de las piezas a usar para empezar a darles un color especifico para mas muestreos y que solo se base en una solo calidad de color y tomar mas muestras en diferentes entornos para mayor adquisicion de datos para tener menor cantidad de errores al momento de una variacion.

1. ¿Qué características te quedaste y cuáles descartaste? ¿Por qué?
Se conservaron características temporales como la media, desviación estándar, mínimo, máximo, rango, energía y duración. También se incluyeron características espectrales como la frecuencia dominante, el centroide espectral y la energía por bandas. No se descartaron características en esta etapa, ya que se utilizaron para evaluar cuáles aportaban más información a la clasificación.
1. ¿Cuál característica separa mejor tus clases? ¿Coincidió con lo que predijiste en el bloque 1?
La media de los valores del sensor fue una de las características más útiles para diferenciar los colores blanco, rojo y negro, debido a sus distintos niveles de reflexión infrarroja. Esto coincidió con lo esperado en el bloque 1, donde se había previsto que la intensidad de la señal permitiría distinguir los colores.
1. Si tuviste que recapturar, ¿qué cambiaste y qué mejoró?
Se completó la captura de 90 ventanas, obteniendo 30 muestras por cada color. También se corrigió el procesamiento para conservar los valores absolutos de la señal y evitar que la normalización eliminara las diferencias entre colores. Esto permitió generar un conjunto de características más adecuado para entrenar el clasificador KNN.
_______________________________________________________________________________________________________________________________________________
## Semana 6  Características en el dominio de la frecuencia
### Antes de clase 
#### Bloque 1  Mirar una señal en frecuencia

1. Tu frecuencia de muestreo (la que quedó en tu sensor.ino después de la semana 2)
Mi frecuencia de muestreo es de 100 Hz, porque el sensor toma aproximadamente 100 muestras por segundo.
2. Tu frecuencia de Nyquist, y qué significa para tu señal.
Mi frecuencia de Nyquist es de 50 Hz. Esto significa que solo puedo analizar correctamente frecuencias de hasta 50 Hz. Las frecuencias mayores pueden producir aliasing y aparecer como frecuencias falsas más bajas.
3. Tu resolución con el largo de ventana que usas. 
Mi ventana tiene 200 muestras, por lo tanto:
Δf = 100 Hz / 200 = 0.5 Hz. Esto significa que el espectro mostrará información cada 0.5 Hz. 
4. Tu predicción: ¿esperas que tus clases se distingan en frecuencia? ¿Por qué sí o por qué no?
Espero que las clases blanco, rojo y negro puedan presentar diferencias en frecuencia, porque cada color produce una respuesta diferente en el TCR5000 y las variaciones de la señal pueden cambiar entre cada clase. Sin embargo, es posible que la diferencia principal esté en la intensidad de la señal y no tanto en su frecuencia.

#### Bloque 2 la FFT en Python y las features espectrales

1. ¿Qué frecuencia dominante tiene tu señal y tiene sentido físico?
La frecuencia dominante de la señal analizada es aproximadamente 4.5 Hz. Esto representa una de las variaciones principales que detectó el sensor TCR5000 y puede relacionarse con cambios en la lectura durante la medición.
2. ¿Las características de frecuencia permiten distinguir entre blanco, rojo y negro?
Por el momento no es posible determinarlo, ya que las gráficas solamente muestran datos correspondientes al color negro. Es necesario analizar muestras de los otros dos colores para realizar una comparación.
3. ¿Conviene conservar las características espectrales o eliminarlas? ¿Por qué?
Por ahora conviene conservarlas para continuar el análisis. Una vez que se tengan muestras de los tres colores, se podrá determinar si estas características ayudan a diferenciarlos o si es mejor eliminarlas.

### Avance del proyecto

1. ¿La frecuencia te sirvió o no? Explica físicamente por qué.
Las características de frecuencia sirvieron como información complementaria para analizar las variaciones de las señales del sensor TCR5000. Sin embargo, la principal diferencia entre los colores se encuentra en la intensidad de la luz infrarroja reflejada, por lo que las características temporales, especialmente la media, resultan más importantes para distinguir blanco, rojo y negro.
1. ¿Cuál es la lista final de características con las que vas a entrenar?
Se seleccionaron 13 características para el entrenamiento del clasificador KNN:
- Temporales:media, desviación estándar, mínimo, máximo, rango, energía y duración.
- Espectrales:frecuencia dominante, energía espectral, centroide espectral, banda baja, banda media y banda alta.
Estas características permiten describir tanto la intensidad como las variaciones de las señales obtenidas del sensor.
1. ¿Cómo se ve la separación de tus clases con el conjunto final? ¿Qué tan bien predices que funcionará el clasificador?
Las clases presentan una separación favorable debido a las diferencias de intensidad registradas por el sensor TCR5000. Se espera que el clasificador KNN consiga una exactitud alta, aunque podrían presentarse pequeñas confusiones entre los colores rojo y blanco debido a la similitud de algunas mediciones.
_______________________________________________________________________________________________________________________________________________
## Semana 7 Entrenamiento del clasificador 
### Antes de clase 
#### Bloque 1 Qué significa entrenar

1. ¿Con cuántos ejemplos vas a entrenar y con cuántos a probar?
Actualmente cuento con una ventana de datos correspondiente al color negro. Por el momento no es posible dividir los datos en entrenamiento y prueba, ya que necesito más muestras de los tres colores.
Mi objetivo es recolectar 90 ventanas, distribuidas en 30 de color negro, 30 de rojo y 30 de blanco. Una vez completadas, utilizaré 72 ventanas para entrenamiento (80%) y 18 para prueba (20%).
2. ¿Qué algoritmo eliges para empezar y por qué?
Elegiré el algoritmo de árbol de decisión porque permite clasificar las piezas mediante las características obtenidas del sensor TCR5000. Además, es fácil de interpretar, no requiere estandarizar los datos y permite identificar las reglas que utiliza para diferenciar los colores negro, rojo y blanco.
3. ¿Por qué un modelo que acierta el 100% en entrenamiento puede ser inútil?
Porque puede memorizar los datos de entrenamiento sin aprender a identificar correctamente piezas nuevas. Aunque obtenga un 100% de aciertos con los datos que ya conoce, puede equivocarse cuando se le presenten muestras diferentes. Por eso es importante evaluar el modelo con datos que no haya utilizado durante el entrenamiento.

#### Bloque 2 Entrenar.py y el modelo guardado

1. ¿Cuál fue tu exactitud en el conjunto de prueba?
Se obtuvo una exactitud del 95.65 % en el conjunto de prueba, logrando clasificar correctamente 22 de las 23 muestras evaluadas. Esto demuestra que el modelo KNN tiene un buen desempeño para identificar los colores blanco, rojo y negro mediante el sensor TCR5000.
2. ¿Qué par de clases se confunde más?
Las clases que presentaron confusión fueron rojo y blanco, ya que una muestra correspondiente al color rojo fue clasificada incorrectamente como blanco. Los demás colores se identificaron correctamente, como se observa en la matriz de confusión.
3. ¿El resultado coincidió con lo que predijiste en la Semana 6?
Sí, los resultados coincidieron con lo esperado en la Semana 6, ya que anteriormente se habían observado diferencias en los valores registrados por el sensor TCR5000 para cada color. Al entrenar el clasificador KNN, se obtuvo una exactitud del 95.65 %, lo que confirma que las características de las señales permiten distinguir los tres colores con buenos resultados en las muestras evaluadas.

### Avance del proyecto
Algoritmo seleccionado: K-Nearest Neighbors (KNN).
Objetivo:Clasificar los colores blanco, rojo y negro utilizando las características temporales y espectrales obtenidas del sensor TCR5000.

Configuración del modelo:
- Algoritmo: KNN.
- Número de vecinos (K): pendiente de verificar en `entrenar.py`.
- Escalado de características: verificar configuración del `StandardScaler`.
- Características utilizadas: 13.
- Total de ventanas: 90.
- Entrenamiento: 67 ventanas.
- Prueba: 23 ventanas.

Resultados:
- Exactitud en entrenamiento: pendiente de calcular.
- Exactitud en prueba: 95.65 %.
- Predicciones correctas: 22.
- Predicciones incorrectas: 1.
- Principal confusión: rojo clasificado como blanco.

Archivos:
- `datos/features.csv`: características para el entrenamiento.
- `modelo.pkl`: modelo entrenado.
- `figuras/confusion.png`: matriz de confusión.

Es necesario validar el modelo con nuevas capturas independientes para comprobar su capacidad de generalización.
_______________________________________________________________________________________________________________________________________________
## Semana 8 Redes neuronales y primer bucle de control
### Antes de clase 
#### Bloque 1 la red neuronal como clasificador

1. |    Modelo               | Exactitud train | Exactitud test |
KNN (referencia)                95.24               85.71
Red (10 neuronas)               100.00              100.00
Red (50 neuronas)               100.00              100.00

2. Modelo seleccionado:
Justificación:Seleccioné este modelo porque obtuvo una exactitud de prueba de 95.24% y presentó un comportamiento adecuado entre entrenamiento y prueba. También consideraré su desempeño al clasificar piezas nuevas.

3. ¿Por qué una red neuronal no necesariamente gana?
Una red neuronal tiene más capacidad para aprender patrones complejos, pero necesita datos suficientes para generalizar correctamente. Con un conjunto pequeño como el mío, puede aprender demasiado los ejemplos de entrenamiento y cometer más errores con datos nuevos. Por eso debo comparar los resultados y no elegir un algoritmo solo por su complejidad.

#### Bloque 2 Cerrar el bucle

1. Tabla de acciones del sistema clasificador
El sistema utiliza un protocolo de comunicación serial mediante el cual Python envía un carácter a Arduino dependiendo de la clasificación realizada por el modelo KNN.

| Carácter | Clase identificada | Acción del servomotor | Justificación |

| A        | Negro              | Gira a 45°            | Dirigir la pieza negra hacia su posición de clasificación. |
| B        | Rojo               | Gira a 90°            | Dirigir la pieza roja hacia su posición correspondiente. |
| C        | Blanco             | Gira a 135°           | Dirigir la pieza blanca hacia su posición correspondiente. |
| 0        | Reposo             | Regresa a 90°         | Mantener una posición neutra cuando no se realiza una clasificación. |

2. Justificación del funcionamiento
La utilización del servomotor permite convertir la decisión del modelo de inteligencia artificial en un movimiento físico observable. De esta manera, el sistema no solamente identifica los colores de las piezas, sino que también permite establecer un mecanismo de separación según la clasificación obtenida. Las posiciones indicadas representan la configuración programada y deberán validarse mediante pruebas físicas del actuador.

### Avance del proyecto

1. Integración del sistema
Durante esta etapa se trabajó en la integración del sensor TCR5000 con Arduino y Python para desarrollar un sistema de clasificación automática de colores mediante un modelo de inteligencia artificial KNN.
El programa recibe las lecturas del sensor, procesa las señales en ventanas de 200 muestras y utiliza el modelo entrenado para identificar piezas negras, rojas y blancas. Posteriormente, Python envía una orden mediante comunicación serial a Arduino para controlar un servomotor.

2. Tabla de acciones

| Carácter | Clase | Acción del actuador |
| A | Negro | Posiciona el servomotor para dirigir la pieza negra. |
| B | Rojo | Posiciona el servomotor para dirigir la pieza roja. |
| C | Blanco | Posiciona el servomotor para dirigir la pieza blanca. |
| 0 | Reposo | Regresa el servomotor a su posición neutra. |

3. Exactitud de clasificación en vivo
Se realizaron pruebas físicas con diez piezas de cada clase para comparar el funcionamiento del modelo en tiempo real con los resultados obtenidos durante su evaluación con los datos CSV.
| Clase | Pruebas | Aciertos | Exactitud |
|---|---:|---:|---:|
| Negro | 10 | Pendiente | Pendiente |
| Rojo | 10 | Pendiente | Pendiente |
| Blanco | 10 | Pendiente | Pendiente |
| Total | 30 | Pendiente | Pendiente |
La exactitud en vivo se comparará con la exactitud obtenida durante la evaluación del conjunto de datos CSV. Las posibles diferencias pueden deberse a variaciones en la iluminación, distancia entre la pieza y el sensor, ruido en las lecturas y condiciones físicas durante las pruebas.

4. Problemas encontrados y soluciones
Durante la integración se identificó la necesidad de verificar la comunicación serial entre Arduino y Python, así como el funcionamiento del servomotor.
También se revisaron las velocidades de comunicación serial para mantener la misma configuración en ambos programas, utilizando 115200 baudios.
Se trabajó en la integración de las funciones de captura, limpieza y extracción de características para conservar el mismo procesamiento utilizado durante el entrenamiento del modelo KNN.
Los resultados definitivos de estas pruebas se documentarán una vez comprobado el funcionamiento físico del sistema.

5. Evidencias
Se agregarán fotografías y un video que demuestren el funcionamiento del sensor, la clasificación realizada por Python y la respuesta física del servomotor.

6. Conclusión del avance

El proyecto avanzó hacia la integración de un sistema mecatrónico inteligente capaz de identificar diferentes colores mediante procesamiento de señales e inteligencia artificial. La siguiente etapa consiste en validar experimentalmente la clasificación en tiempo real, comprobar la respuesta del actuador y documentar los resultados obtenidos.
_______________________________________________________________________________________________________________________________________________
## Semana 10  Aprendizaje no supervisado y PCA
### Antes de clase 
#### Bloque 1 Aprender sin etiquetas

1. ¿Cuántas características tiene tu features.csv y por qué eso es difícil de visualizar?
Mi archivo features.csv contiene 13 características que describen el comportamiento de las señales obtenidas durante el análisis de las piezas. Estas características incluyen medidas estadísticas, como la media, desviación, mínimo, máximo y rango, además de características relacionadas con la energía y las frecuencias de la señal. Utilizaré PCA para reducir las dimensiones y facilitar la visualización, conservando la mayor cantidad posible de información.

2. ¿Qué le pasaría a tu sistema actual si por la banda pasara un objeto que no es ninguna de tus tres clases?
Si por la banda transportadora pasara una pieza de un color diferente a los tres colores con los que entrené mi modelo, el sistema probablemente la clasificaría dentro de alguna de las tres categorías conocidas, aunque realmente no pertenezca a ninguna, porque mi modelo fue entrenado de manera supervisada y solamente reconoce los colores que tiene registrados.
Por ejemplo, si mi sistema está entrenado para identificar piezas rojas, blancas y negras, y pasa una pieza amarilla, podría clasificarla incorrectamente como roja, blanca o negra. Esto demuestra la importancia de implementar métodos no supervisados que permitan identificar colores desconocidos y diferenciarlos de las clases que el sistema ya conoce.

3. ¿Con tus palabras, ¿qué busca PCA?
PCA reduce las dimensiones, conserva la mayor cantidad de información posible y permite visualizar patrones y agrupaciones.

### Bloque 2: PCA sobre mi dataset

1. ¿Qué porcentaje de varianza explican tus dos primeras componentes?
Las dos primeras componentes principales explican un total de 82.24% de la varianza de mis datos. La primera componente (PC1) representa el 51.86%, mientras que la segunda componente (PC2) representa el 30.38%. Esto significa que al reducir mis 12 características a dos dimensiones conservo el 82.24% de la variación original de los datos.

2. ¿Tus clases se separan solas en el plano de PCA? ¿Qué significa que sí o que no?
Al observar la gráfica de PCA, puedo identificar que mis tres clases presentan agrupaciones bastante diferenciadas. El color negro se concentra principalmente en la parte superior, el rojo en la zona central y el blanco en la parte inferior. Esto significa que las características extraídas de las señales del sensor contienen información útil para distinguir los diferentes colores. Sin embargo, existen algunos puntos cercanos entre las agrupaciones de rojo y blanco.

3. ¿Viste algún punto atípico? ¿Cuál ventana era y qué encontraste al graficar su señal?
En la gráfica se observan dos posibles puntos atípicos: uno correspondiente al color negro, bastante alejado hacia la derecha, y otro correspondiente al color blanco. 

### Avance del proyecto– Semana 10

1. ¿Qué objetos usaste como piezas raras y por qué esos?
Utilicé 15 ventanas de anomalías sintéticas, divididas en cinco de objetos ajenos, cinco de piezas dañadas y cinco de piezas en posición incorrecta. Elegí estas categorías porque representan situaciones que podrían ocurrir durante el funcionamiento de mi clasificador de colores con el sensor TCR5000. Las anomalías fueron simuladas debido a que no tenía conectado el Arduino.

2. ¿Qué respondió tu clasificador ante ellas?
El clasificador KNN identificó seis anomalías como piezas negras, cinco como rojas y cuatro como blancas. Obtuvo una confianza promedio del 85.33 %, y ocho anomalías fueron clasificadas con una confianza del 100 %. Esto demuestra que el clasificador puede asignar un color con alta confianza, aunque la pieza no pertenezca a ninguna de las clases conocidas.

3. ¿En el plano de PCA caen fuera de tus tres grupos o se camuflan dentro de alguno?
En las gráficas de PCA observé que algunas anomalías se encuentran alejadas de los tres grupos, mientras que otras se camuflan dentro o cerca de los grupos negro, rojo y blanco. Estas últimas representan un caso difícil para la detección de anomalías de la semana 12, debido a que presentan características similares a las piezas normales. Por esta razón, será necesario implementar un detector mediante un autoencoder y evaluar su capacidad para reconocerlas.
_______________________________________________________________________________________________________________________________________________
## Semana 11 Agrupamiento: K-Means y DBSCAN
### Antes de clase 
#### Bloque 1  K-Means, agrupar por cercanía

1. Tabla cruzada de resultados

| Color real | Grupo 0 | Grupo 1 | Grupo 2 | Grupo 3 |

| Blanco     | 2       | 0       | 0       | 28      |
| Negro      | 0       | 30      | 1       | 0       |
| Rojo       | 19      | 0       | 0       | 11      |

2. ¿K-Means encontró tus clases o no
Al aumentar el número de clústeres de tres a cuatro, obtuve una separación más detallada de los datos. Las piezas negras quedaron prácticamente separadas en su propio grupo, mientras que las piezas blancas se concentraron principalmente en el grupo 3 y las rojas se distribuyeron entre los grupos 0 y 3. Esto demuestra que existen similitudes entre algunas señales de los colores rojo y blanco, por lo que K-Means no logró separarlos completamente.

3. Si no encontró las clases, ¿qué crees que separó en su lugar?
El algoritmo agrupó las muestras según las similitudes de sus características estadísticas y espectrales. Al utilizar cuatro clústeres, dividió las muestras que anteriormente estaban juntas en grupos más específicos. También identificó una ventana negra aislada, correspondiente a la ventana 0, que presenta características diferentes al resto. Esto demuestra que el número de clústeres influye en la organización de los datos y que las agrupaciones naturales no siempre coinciden exactamente con los colores originales.

### Bloque 2: DBSCAN, agrupar por densidad

1. Tabla de comparación de eps
Se probaron diferentes valores de `eps` para observar cómo cambia el agrupamiento y la cantidad de muestras identificadas como ruido.

| eps | Grupos encontrados | Puntos de ruido |
| 0.5 | 2                  | 76              |
| 0.8 | 3                  | 56              |
| 1.0 | 4                  | 26              |
| 1.2 | 3                  | 6               |
| 1.5 | 1                  | 3               |

Se eligió provisionalmente `eps=1.2`, debido a que permitió obtener tres agrupamientos y una cantidad reducida de puntos considerados ruido, facilitando la visualización y el análisis de los datos.

2. ¿Cuántos grupos encontró DBSCAN sin indicarle el número de clases? ¿Coincide con las tres clases?
Con el valor `eps=1.2`, DBSCAN encontró automáticamente 3 grupos, sin necesidad de indicarle previamente la cantidad de agrupamientos. El resultado coincide numéricamente con las tres clases de piezas utilizadas en el proyecto (negro, rojo y blanco). Sin embargo, esto no significa que cada grupo corresponda exactamente a un color, ya que DBSCAN realiza agrupamientos basándose en la densidad de las características.

3. ¿Cuántas piezas raras quedaron marcadas como ruido?
Se realizó una prueba preliminar apartando 30 muestras de la clase blanca, las cuales se guardaron en el archivo `datos/anomalias.csv`. Estas muestras se utilizaron para evaluar el comportamiento de DBSCAN ante datos separados del conjunto principal.

El resultado final de esta evaluación se registrará una vez que se compruebe cuántas de las 30 muestras fueron identificadas como ruido (`-1`) por el algoritmo.

### Avance del proyecto

Durante esta semana se trabajó con los algoritmos K-Means y DBSCAN para analizar la distribución de las características obtenidas del sensor TCR5000. Se realizaron agrupamientos y comparaciones para observar cómo se distribuyen las muestras de las tres clases de piezas: negro, rojo y blanco.

1. ¿La estructura natural de los datos coincide con mis etiquetas?
Con DBSCAN, utilizando `eps=1.2`, se encontraron 3 agrupamientos, lo cual coincide numéricamente con las tres clases utilizadas en el proyecto. Sin embargo, al analizar los agrupamientos se observa que la coincidencia en cantidad no garantiza que los grupos representen exactamente los colores originales, ya que los algoritmos agrupan de acuerdo con las características y la distribución de los datos.

2. ¿Qué eps elegí y cómo lo elegí?
Se seleccionó provisionalmente `eps=1.2`, después de probar los valores 0.5, 0.8, 1.0, 1.2 y 1.5. Se comparó la cantidad de grupos y puntos identificados como ruido en cada prueba. Con `eps=1.2` se obtuvieron 3 grupos y 6 puntos de ruido, por lo que se consideró un valor adecuado para continuar explorando la estructura de los datos.

3. ¿Cuál fue mi tasa de detección de piezas raras con DBSCAN?
Se apartaron 30 muestras de la clase blanca para realizar una evaluación preliminar. De ellas, 3 fueron identificadas como ruido por DBSCAN, lo que representa una tasa de detección del 10%. Las otras 27 muestras fueron asignadas a un agrupamiento. Este resultado se utilizará como línea base para comparar futuras pruebas con piezas que no formen parte de las clases conocidas.

4. ¿Qué me enseñó el agrupamiento sobre mi problema que las etiquetas no me habían dicho?
El agrupamiento permitió observar que las muestras no necesariamente se distribuyen de manera perfectamente separada de acuerdo con sus etiquetas. Aunque se utilizan tres colores como clases, los algoritmos analizan la similitud y densidad de las características, lo que permite descubrir agrupaciones, separaciones y puntos aislados que no se observan únicamente al conocer las etiquetas. También se comprendió que una muestra puede pertenecer a una clase conocida y aun así presentar características diferentes al resto, o que una muestra apartada puede continuar formando parte de un grupo denso. Esto permite comenzar a analizar la variabilidad de los datos y la posibilidad de detectar piezas atípicas.
_______________________________________________________________________________________________________________________________________________
### Semana 12 Autoencoders para detección de anomalías
### Antes de clase 
#### Bloque 1 Aprender a copiar para detectar lo raro

1. ¿Por qué obligar a la red a pasar por un cuello de botella es lo que hace que el truco funcione?
Porque el cuello de botella obliga a la red neuronal a comprimir la información de entrada en una representación más pequeña. Al tener menos neuronas en esa parte, no puede conservar directamente todos los datos, por lo que debe aprender cuáles son las características más importantes para poder reconstruir la información original. De esta manera, aprende los patrones de los datos en lugar de simplemente copiarlos.

2. ¿Por qué el autoencoder se entrena solo con piezas normales? ¿Qué pasaría si también se incluyeran las anómalas?
Se entrena solamente con piezas normales para que la red aprenda cómo se comportan las características de las piezas conocidas: negro, rojo y blanco. Así, cuando recibe una pieza diferente, puede tener dificultades para reconstruirla y generar un error de reconstrucción elevado.
Si también se incluyeran piezas anómalas durante el entrenamiento, la red podría aprender a reconstruirlas correctamente, haciendo más difícil distinguirlas de las piezas normales.

3. Da un ejemplo concreto, de tu propio dominio, de una anomalía que tu clasificador de la semana 7 no podría manejar.
Un ejemplo sería una pieza de color negro. Nuestro clasificador está entrenado para reconocer piezas negras, rojas y blancas, por lo que podría confundir la pieza negra y asignarla a alguna de las clases conocidas. En cambio, un autoencoder entrenado con las características de las piezas normales podría generar un error de reconstrucción elevado al recibir una pieza con características diferentes, permitiendo identificarla como una posible anomalía.

### Bloque 2: Autoencoder.py y el umbral

1. ¿Cuál es mi umbral y por qué elegí ese percentil en función de mi proceso?
Se seleccionó el percentil 95, obteniendo un umbral de error de reconstrucción de 1.216329. Se eligió este percentil porque permite mantener un equilibrio entre la detección de piezas atípicas y la cantidad de falsas alarmas. En mi sistema de clasificación de piezas por color mediante el sensor TCR5000, es importante detectar piezas diferentes sin rechazar innecesariamente las piezas normales ni generar interrupciones constantes en el proceso de clasificación.

| Percentil | Umbral   | Tasa de detección | Falsas alarmas |
| 90        | 1.156436 |            73.33% |         10.53% |
| 95        | 1.216329 |            53.33% |          5.26% |
| 99        | 1.479474 |            26.67% |          5.26% |

2. ¿Cuántas piezas raras detectó el autoencoder en comparación con DBSCAN de la semana pasada?
Se evaluaron las 30 muestras blancas apartadas durante la Semana 11, obteniendo los siguientes resultados:

| Algoritmo  | Muestras evaluadas | Detectadas | No detectadas | Tasa de detección |
| DBSCAN     | 30                 | 3          | 27            |               10% |
| Autoencoder| 30                 | 16         | 14            |            53.33% |

El autoencoder logró detectar 13 muestras adicionales respecto a DBSCAN, obteniendo una mejora de 43.33 puntos porcentuales en esta evaluación.
Cabe mencionar que las muestras blancas se utilizaron como anomalías simuladas, por lo que todavía es necesario comprobar el funcionamiento con piezas realmente desconocidas.

3. ¿Cuántas falsas alarmas produce sobre piezas normales?
De las 19 muestras normales utilizadas para la validación, solamente una superó el umbral de reconstrucción y fue identificada incorrectamente como anomalía.
- Muestras normales evaluadas: 19.
- Muestras correctamente reconocidas como normales: 18.
- Falsas alarmas: 1.
- Porcentaje de falsas alarmas: 5.26%.

### Avance del proyecto

Durante la Semana 12 se implementó y mejoró un detector de anomalías mediante un autoencoder para el sistema clasificador de piezas por color utilizando el sensor TCR5000. Se utilizaron 91 ventanas correspondientes a las tres clases normales del proyecto: negro, rojo y blanco. Los datos se distribuyeron de la siguiente manera:

- Entrenamiento: 63 ventanas.
- Calibración del umbral: 14 ventanas.
- Evaluación: 14 ventanas.
- Características por ventana: 13.
- Arquitectura del autoencoder: (4, 2, 4).
- Cuello de botella: 2 neuronas.
- Percentil seleccionado: 95.
- Umbral de detección: 0.6828.

El modelo entrenado se guardó en el archivo `detector.pkl`, incluyendo el autoencoder, el escalador, el umbral de detección y las columnas utilizadas durante el entrenamiento.

#### Generación de anomalías

Se desarrolló el programa `generar_anomalias.py`, encargado de generar 15 ventanas de anomalías sintéticas mediante modificaciones matemáticas de las características originales.

Se consideraron tres escenarios hipotéticos:

- 5 ventanas de objetos ajenos.
- 5 ventanas de piezas dañadas.
- 5 ventanas de piezas en posición incorrecta.

Las ventanas se almacenaron en `datos/anomalias.csv`.
Debido a que no se contó con el Arduino conectado durante esta evaluación, las anomalías fueron generadas mediante simulación y no corresponden a nuevas capturas físicas del sensor.

#### Tabla de resultados

| Evaluación | Detectadas | Total | Tasa |
| Anomalías sintéticas | 4 | 15 | 26.67% |
| Falsas alarmas sobre normales | 2 | 14 | 14.29% |

#### Resultados por tipo de anomalía

| Tipo de anomalía simulada | Detectadas | Total | Tasa |
| Objeto ajeno | 0 | 5 | 0% |
| Pieza dañada | 3 | 5 | 60% |
| Posición incorrecta | 1 | 5 | 20% |

#### Interpretación de los resultados

El autoencoder presentó un mejor desempeño en la detección de las perturbaciones asociadas a piezas dañadas, alcanzando una tasa de detección del 60%.
Las perturbaciones asociadas a posiciones incorrectas presentaron una tasa de detección del 20%, mientras que las asociadas a objetos ajenos no fueron detectadas.
Esto se debe a que algunas características de las anomalías sintéticas pueden presentar errores de reconstrucción similares a los de las piezas normales, permaneciendo por debajo del umbral establecido.
También se identificaron dos falsas alarmas, lo que demuestra que algunas piezas normales pueden presentar variaciones que el autoencoder no logra reconstruir correctamente.
Los resultados permiten identificar las limitaciones actuales del modelo y la necesidad de ampliar el conjunto de datos y realizar pruebas físicas para mejorar y validar su desempeño.

#### Acción ante la detección de una anomalía

Para la siguiente semana se propone incorporar un nuevo carácter de comunicación entre Python y Arduino.
Cuando el error de reconstrucción supere el umbral establecido, Python enviará el carácter `X`, indicando que se ha detectado una anomalía.
El sistema evitará ejecutar la clasificación convencional mediante KNN y Arduino colocará el servomotor en su posición de reposo. Además, se mostrará un mensaje de advertencia indicando la detección de una pieza anómala.
Esta acción deberá implementarse en los programas `control.py` y `control.ino`. El rechazo físico de la pieza requerirá una validación adicional del mecanismo.

#### Conclusión
La implementación del autoencoder permitió incorporar un método de detección de anomalías basado en aprendizaje no supervisado. Aunque los resultados obtenidos muestran limitaciones en la tasa de detección, fue posible establecer un umbral, identificar falsas alarmas y analizar el comportamiento del modelo ante diferentes perturbaciones.
Como trabajo pendiente se deberán realizar pruebas con objetos ajenos reales, piezas físicamente dañadas y piezas colocadas incorrectamente, utilizando el sensor TCR5000.
_______________________________________________________________________________________________________________________________________________
### Semana 13 – La anomalía como señal de control (U3)
### Antes de la clase
#### Bloque 1: Qué hace un sistema cuando no sabe

1. Diagrama de decisión completo

```text
       Inicio
          |
          v
   Sensor TCR5000
          |
          v
   Adquirir 200 muestras
          |
          v
   Extraer 8 características
          |
          v
   Detector de anomalías
          |
     ¿Es anómala?
       |       |
      Sí       No
       |       |
       v       v
    RECHAZO   Clasificador KNN
    D: 180°          |
                     v
            ¿Confianza < 0.6?
                |         |
               Sí         No
                |         |
                v         v
             RECHAZO   Clasificar color
             D: 180°        |
                  __________|__________
                 |          |          |
               Negro       Rojo      Blanco
               A: 45°     B: 90°     C: 135°
```

2. ¿Qué hace mi sistema ante una anomalía y por qué esa acción y no otra?
Cuando mi sistema detecte una pieza anómala, enviará el comando D al Arduino para colocar el servomotor en una cuarta posición de 180 grados, destinada al rechazo de piezas.
Elegí esta acción porque permite separar las piezas desconocidas o defectuosas de las piezas normales sin necesidad de detener todo el proceso. Además, permite aprovechar el servomotor que ya forma parte de mi proyecto, evitando incorporar componentes electrónicos adicionales.

3. ¿Por qué el detector de anomalías va antes que el clasificador?
El detector de anomalías debe ejecutarse primero porque el clasificador KNN siempre intenta asignar una de las tres clases conocidas: negro, rojo o blanco, incluso cuando el objeto no pertenece a ninguna de ellas.
El autoencoder permite identificar si las características de una pieza son diferentes de las utilizadas durante el entrenamiento. De esta manera, solamente las piezas consideradas normales pasan al clasificador, reduciendo el riesgo de realizar una clasificación incorrecta y activar el servomotor en una posición equivocada.

4. Ejemplo de una pieza que pasaría el detector de anomalías, pero debería ser rechazada por baja confianza.
Un ejemplo sería una pieza de color rojo oscuro o una pieza roja con manchas negras. Sus características podrían ser similares a las de las piezas normales, por lo que el autoencoder podría no detectarla como una anomalía.
Sin embargo, el clasificador podría generar las siguientes probabilidades:
- Negro: 45 %.
- Rojo: 50 %.
- Blanco: 5 %.
Debido a que la confianza máxima sería del 50 %, inferior al umbral de rechazo del 60 %, el sistema rechazaría la pieza para evitar una clasificación incorrecta.

#### Bloque 2: control.py con anomalías

Se integró el detector de anomalías mediante un autoencoder en el código principal del clasificador de colores. El sistema primero verifica si la pieza es anómala utilizando un umbral de reconstrucción de 0.682791. Si la pieza supera este umbral, se genera una orden de rechazo. Si la pieza no es anómala, el modelo KNN clasifica su color y verifica que la confianza sea igual o superior al 60 %.

##### Tabla de acciones

| Clase   | Carácter | Actuador   | Efecto físico programado                                       |
| Negro   | A        | Servomotor | Movimiento a 45° para separar piezas negras.                   |
| Rojo    | B        | Servomotor | Posición de 90° para separar piezas rojas.                     |
| Blanco  | C        | Servomotor | Movimiento a 135° para separar piezas blancas.                 |
| Rechazo | D        | Servomotor | Movimiento a 180° para dirigir la pieza a la zona de descarte. |
| Reposo  | 0        | Servomotor | Retorno a la posición de 90°.                                  |

El rechazo se realiza cuando el error de reconstrucción supera el umbral del autoencoder o cuando la confianza del clasificador es inferior al 60 %. Se realizaron pruebas sin Arduino utilizando 106 ventanas, obteniendo una clasificación correcta de piezas normales del 87.91 %, una detección de anomalías del 26.67 % y una tasa de falsas alarmas del 8.79 %.

### Avance del proyecto - semana 13 

1. Tabla de medición del sistema
Se realizaron pruebas del sistema completo utilizando 91 ventanas normales y 15 ventanas anómalas sintéticas. Se obtuvo una clasificación correcta del 87.91 %, una detección de anomalías del 26.67 % y una tasa de falsas alarmas del 8.79 %. Las mediciones se realizaron mediante archivos CSV, debido a que el Arduino no se encontraba conectado.

2. ¿Qué anomalía se le escapó a tu sistema y por qué crees que se le escapó?
Las anomalías que más se le escaparon al sistema fueron los objetos ajenos, ya que ninguno de los cinco fue detectado. También se escaparon cuatro piezas en posición incorrecta y dos piezas dañadas.
Considero que esto ocurrió porque sus características eran similares a las de las piezas normales. Como observé en las gráficas de PCA de la semana 10, algunas anomalías se camuflan dentro de los grupos conocidos, provocando que el autoencoder pueda reconstruirlas con un error inferior al umbral establecido.

3. ¿Cuántas falsas alarmas tuviste y qué las causaba?
Obtuve ocho falsas alarmas de un total de 91 ventanas normales, lo que representa una tasa del 8.79 %. De estas, cinco correspondieron a piezas negras, una a una pieza roja y dos a piezas blancas.
La causa directa fue que su error de reconstrucción superó el umbral de 0.682791. Esto podría deberse a variaciones en las características de las piezas normales o a limitaciones del entrenamiento del autoencoder. Sin embargo, todavía no se ha comprobado la causa física.

4. ¿En qué se parece y en qué se diferencia lo que hace tu detector de anomalías de lo que hace tu clasificador?
Ambos modelos utilizan las características obtenidas de la señal del sensor TCR5000 y necesitan un proceso de entrenamiento para reconocer patrones. La diferencia es que el clasificador KNN utiliza aprendizaje supervisado para identificar si una pieza es negra, roja o blanca, mientras que el autoencoder aprende el comportamiento de las piezas normales y detecta datos desconocidos mediante el error de reconstrucción.
El clasificador responde a la pregunta de qué color es la pieza, mientras que el detector responde si la pieza presenta un comportamiento normal o anómalo. Al trabajar juntos, permiten construir un sistema capaz de clasificar y rechazar piezas.
_______________________________________________________________________________________________________________________________________________