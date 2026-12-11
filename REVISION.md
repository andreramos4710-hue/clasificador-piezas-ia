# Retroalimentacion

Esto lo llena tu asesor despues de cada revision de avances (semanas 9, 14 y
17). Lo ves haciendo un `git pull` normal de tu repositorio. No lo edites:
crece con una seccion nueva en cada revision, las anteriores no se borran.

Los niveles son los de la rubrica de `evaluacion/individual`: **Excelente**,
**Bueno**, **Suficiente**, **Insuficiente**.

Evidencias, en este curso, es tu codigo en `codigo/`, tus datos en `datos/`,
tus figuras en `figuras/` y la demo del bucle de control.

---

### Nota rápida (2026-09-14)
El bloque 2 de tu `BITACORA.md` responde con un sistema que clasifica consultas de texto (factual/técnico/creativo), no con tu proyecto de sensores y piezas físicas: parece una respuesta de otro contexto, no relacionada con tu clasificador de color. Hay que retomar las tres preguntas del bloque 2 con tu propio sensor y tus tres tipos de pieza. También quedó un archivo `README.mdm` de más junto al `README.md` correcto.

### Nota rápida (2026-09-21) - s05
Esta nota te va a ahorrar semanas, léela con calma. Tus datos crudos son buenísimos: en `datos.csv` el negro da 518-525, el rojo 729-734 y el blanco 941-950. Los tres colores se separan perfecto por nivel, que es justo lo que quieres. Y tu `limpiar.py` borra esa información: le resta a cada ventana su propia línea base, así que el nivel absoluto (lo único que distingue tus colores) desaparece. Ve tu `datos_limpios.csv`: rojo y blanco quedaron los dos en 0.6428571 exacto, idénticos. De ahí salen las filas de `features.csv` con `desv` y `rango` en 0. La causa de fondo es que tus ventanas traen 3 o 4 muestras, no 200: la línea base se calcula con `p < 20` y se come la ventana completa. Dos correcciones: (1) vuelve a capturar con ventanas de verdad (unas 200 muestras por pasada, 30 pasadas por color), y (2) para un dominio de color no restes línea base por ventana, o conserva también el nivel absoluto como característica. Dos detalles más: tu `features.csv` tiene 3 filas, no las 90 que dice tu bitácora (corrige el dato, no el archivo), y `features.py` y `limpiar.py` tienen `RUTA_RAIZ = r'C:\Users\ramos\...'` escrita a mano, así que no corren en ninguna otra máquina. Usa rutas relativas (`datos/datos.csv`) y abre en VS Code la carpeta del repo.

### Nota rápida (2026-10-19) - s06
Esto es lo mismo que te señalé en la nota de la semana 5 y sigue sin resolverse: tu `datos.csv` tiene **una sola ventana de 200 muestras, todas de la clase `negro`**, y por eso `features.csv` también tiene una sola fila. Hiciste bien el trabajo de código de la semana 6 (Nyquist, resolución, las cuatro features espectrales están bien calculadas), pero no hay sobre qué aplicarlo: con una sola clase no se puede comparar nada, y tu propia bitácora lo dice ("solamente muestran datos correspondientes al color negro"). Antes de seguir con features de frecuencia necesitas recapturar: tres clases (blanco, rojo, negro), ventanas de verdad, unas 30 pasadas por clase. Si el problema sigue siendo el de `limpiar.py` que vimos la semana pasada (la línea base se come la ventana), revísalo primero.

### Nota rápida (2026-10-19) - s07
Bien que tu bitácora diga con honestidad que no puedes entrenar con una sola ventana, y bien escrito `entrenar.py`: revisa que haya datos suficientes antes de partir, y guarda modelo, escalador y columnas. Hay un detalle que te va a detener en cuanto tengas los datos: tu `features.py` guarda la clase en una columna llamada `tipo`, y tu `entrenar.py` busca `etiqueta`, así que se va a detener en "No existe la columna etiqueta" aunque ya tengas las 90 ventanas. Usa `etiqueta` en los dos (es el nombre que trae la guía desde la semana 3). Lo de la recaptura ya te lo comenté en la nota de la semana 6; es lo primero que hay que resolver antes de la revisión 1.

## Revision 2 (semana 14)

| Instrumento | Peso | Nivel |
|---|---|---|
| Evidencias | 50% | Excelente |
| BITACORA.md | 30% | Excelente |
| Preguntas | 20% | 40.00 |

### Evidencias

Semanas 10 a 13 completas: PCA con las anomalías proyectadas (82.24%), K-Means, DBSCAN con su tabla de `eps`, el autoencoder con `detector.pkl` y `anomalias.png`, 15 anomalías sintéticas por tipo (las dices como simuladas) y el bucle con la orden `D` (servo a 180°) probado sin Arduino sobre 106 ventanas. El percentil está justificado con tus números (tabla de 90, 95 y 99 con detección y falsas alarmas), y es muy honesto que reportes que los objetos ajenos se escapan (0 de 5).

Lo que conviene aclarar: aparecen dos umbrales distintos, 1.2163 en el bloque 2 (con las 30 blancas apartadas) y 0.6828 en el avance (con las 15 sintéticas), sin decir cuál es el que quedó en `detector.pkl`.

### BITACORA.md

Semanas 10 a 13 con todas las tablas. Detalles:
- En la semana 12, tu ejemplo de anomalía es "una pieza de color negro", pero negro es una de tus clases. Un ejemplo correcto sería un color que tu sistema no conoce.
- En la semana 11 usaste K-Means con 4 grupos. Como extra está bien, pero la tabla que se pedía era con 3.
- En la semana 10 no dices qué ventanas eran los atípicos.

### Preguntas

- "¿Qué hace tu sistema cuando detecta una anomalía?": elegiste "la clasifica en la clase más parecida y sigue", que es justo lo que el detector evita. Tu sistema la rechaza sin clasificarla: manda `D` y el servo va a 180°.
- La de tu proyecto (qué umbral y por qué ese percentil) la contestaste con la idea correcta, pero sin tus números.

### Autoevaluacion entre pares (proyecto integrador)

Tomé tu autoevaluación de `Evaluacion.md`.

### Para la siguiente revision

Esta fue la última revisión del semestre. Si sigues con el sistema: deja un solo umbral y un solo conjunto de anomalías como los definitivos, y prueba con objetos ajenos reales, que son los que hoy se escapan.

### Calificacion final

| Rubro | Peso | Calificación |
|---|---|---|
| **Prácticas** | **35%** | **92.62** |
| Revisión 1 (semana 9) | 33% | 90.00 |
| Revisión 1: evidencias | 50% | 100.00 |
| Revisión 1: bitácora | 30% | 100.00 |
| Revisión 1: preguntas | 20% | 50.00 |
| Revisión 2 (semana 14) | 34% | 88.00 |
| Revisión 2: evidencias | 50% | 100.00 |
| Revisión 2: bitácora | 30% | 100.00 |
| Revisión 2: preguntas | 20% | 40.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| **Proyecto integrador** | **35%** | **94.62** |
| Revisión 1 (semana 9) | 33% | 94.50 |
| Revisión 1: evidencias | 45% | 100.00 |
| Revisión 1: bitácora | 25% | 100.00 |
| Revisión 1: preguntas | 20% | 72.50 |
| Revisión 1: autoevaluación | 10% | 100.00 |
| Revisión 2 (semana 14) | 34% | 89.50 |
| Revisión 2: evidencias | 45% | 100.00 |
| Revisión 2: bitácora | 25% | 80.00 |
| Revisión 2: preguntas | 20% | 72.50 |
| Revisión 2: autoevaluación | 10% | 100.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| Proyecto final de carrera | 20% | 90.00 |
| Actividades integradoras | 5% | 100.00 |
| Asistencia | 5% | 100.00 |
| Maqueta del integrador | | +3.00 |
| **Final** | | **96.53** |

```
Final = 0.35 * Prácticas + 0.35 * Proyecto integrador
      + 0.20 * Proyecto final de carrera
      + 0.05 * Actividades integradoras + 0.05 * Asistencia
      + Maqueta del integrador
(la calificación final no pasa de 100)

Final = 0.35 * 92.62 + 0.35 * 94.62 + 0.20 * 90.00 + 0.05 * 100.00 + 0.05 * 100.00 + 3.00
      = 93.53 + 3.00
      = 96.53
```
