
# autoencoder.py
# Detector de anomalias por error de reconstruccion
# Proyecto: Clasificador de colores TCR5000
# Semana 12

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split

# ==========================================
# CONFIGURACION
# ==========================================

PERCENTIL = 95
CUELLO = 2

PERCENTILES = [90, 95, 99]
CUELLOS = [1, 2, 3, 4]

os.makedirs("figuras", exist_ok=True)

# ==========================================
# CARGAR DATOS
# ==========================================

features = pd.read_csv("datos/features.csv")
anomalias = pd.read_csv("datos/anomalias.csv")

columnas = [
    c for c in features.columns
    if c not in ["ventana", "etiqueta"]
]

faltantes = [
    c for c in columnas
    if c not in anomalias.columns
]

if faltantes:
    raise ValueError(
        f"Faltan columnas en anomalias.csv: {faltantes}"
    )

# Normalizar etiquetas

features["etiqueta"] = (
    features["etiqueta"].astype(str).str.strip().str.lower()
)

anomalias["etiqueta"] = (
    anomalias["etiqueta"].astype(str).str.strip().str.lower()
)

# ==========================================
# SEPARAR MUESTRAS NORMALES Y DE PRUEBA
# ==========================================

# Evitar que las muestras apartadas se utilicen
# durante el entrenamiento.
# Se identifican por ventana y etiqueta.

identificadores = ["ventana", "etiqueta"]

indice_features = pd.MultiIndex.from_frame(
    features[identificadores]
)

indice_anomalias = pd.MultiIndex.from_frame(
    anomalias[identificadores]
)

normales = features.loc[
    ~indice_features.isin(indice_anomalias)
].copy()

X = normales[columnas]
X_anomalias = anomalias[columnas]

if X.empty or X_anomalias.empty:
    raise ValueError("No hay suficientes datos para la prueba.")

if not np.isfinite(X.to_numpy(dtype=float)).all():
    raise ValueError("Existen valores invalidos en los datos normales.")

if not np.isfinite(X_anomalias.to_numpy(dtype=float)).all():
    raise ValueError("Existen valores invalidos en anomalias.csv.")

print("\n" + "=" * 50)
print("DATOS DEL PROYECTO")
print("=" * 50)

print("Caracteristicas:", len(columnas))
print("Muestras originales:", len(features))
print("Muestras normales:", len(normales))
print("Muestras de prueba:", len(anomalias))

print("\nClases utilizadas como normales:")
print(normales["etiqueta"].value_counts())

print("\nClases utilizadas para la prueba:")
print(anomalias["etiqueta"].value_counts())

# ==========================================
# ENTRENAMIENTO Y VALIDACION
# ==========================================

X_train, X_val = train_test_split(
    X,
    test_size=0.3,
    random_state=42,
    stratify=normales["etiqueta"]
)

escalador = StandardScaler()

X_train_esc = escalador.fit_transform(X_train)
X_val_esc = escalador.transform(X_val)

X_anomalias_esc = escalador.transform(
    X_anomalias
)

print("\nMuestras de entrenamiento:", len(X_train))
print("Muestras de validacion:", len(X_val))

# ==========================================
# FUNCION PARA ENTRENAR AUTOENCODER
# ==========================================

def entrenar_autoencoder(cuello):

    modelo = MLPRegressor(
        hidden_layer_sizes=(4, cuello, 4),
        activation="relu",
        max_iter=5000,
        random_state=42
    )

    modelo.fit(
        X_train_esc,
        X_train_esc
    )

    return modelo

# ==========================================
# ERROR DE RECONSTRUCCION
# ==========================================

def error_reconstruccion(modelo, X_esc):

    reconstruido = modelo.predict(X_esc)

    errores = np.mean(
        (X_esc - reconstruido) ** 2,
        axis=1
    )

    return errores

# ==========================================
# ENTRENAR AUTOENCODER PRINCIPAL
# ==========================================

print("\n" + "=" * 50)
print("ENTRENAMIENTO DEL AUTOENCODER")
print("=" * 50)

autoencoder = entrenar_autoencoder(CUELLO)

print("Arquitectura:", (4, CUELLO, 4))
print("Entrenamiento terminado.")

# ==========================================
# CALCULAR ERRORES
# ==========================================

errores_normales = error_reconstruccion(
    autoencoder,
    X_val_esc
)

errores_anomalias = error_reconstruccion(
    autoencoder,
    X_anomalias_esc
)

# ==========================================
# CALCULAR UMBRAL
# ==========================================

UMBRAL = np.percentile(
    errores_normales,
    PERCENTIL
)

print("\n" + "=" * 50)
print("UMBRAL DE DETECCION")
print("=" * 50)

print("Percentil elegido:", PERCENTIL)
print(f"Umbral: {UMBRAL:.6f}")

# ==========================================
# DETECCIONES Y FALSAS ALARMAS
# ==========================================

detectadas = int(np.sum(
    errores_anomalias > UMBRAL
))

falsas_alarmas = int(np.sum(
    errores_normales > UMBRAL
))

total_anomalias = len(errores_anomalias)
total_normales = len(errores_normales)

tasa_deteccion = (
    detectadas / total_anomalias
) * 100

tasa_falsas_alarmas = (
    falsas_alarmas / total_normales
) * 100

print("\n" + "=" * 50)
print("RESULTADOS DEL AUTOENCODER")
print("=" * 50)

print(f"Muestras evaluadas: {total_anomalias}")

print(
    f"Anomalias detectadas: "
    f"{detectadas}/{total_anomalias}"
)

print(
    f"Anomalias no detectadas: "
    f"{total_anomalias - detectadas}"
)

print(
    f"Tasa de deteccion: "
    f"{tasa_deteccion:.2f}%"
)

print(
    f"Falsas alarmas: "
    f"{falsas_alarmas}/{total_normales}"
)

print(
    f"Tasa de falsas alarmas: "
    f"{tasa_falsas_alarmas:.2f}%"
)

# ==========================================
# COMPARACION DE PERCENTILES
# ==========================================

tabla_percentiles = []

for percentil in PERCENTILES:

    umbral_prueba = np.percentile(
        errores_normales,
        percentil
    )

    detectadas_prueba = int(np.sum(
        errores_anomalias > umbral_prueba
    ))

    falsas_prueba = int(np.sum(
        errores_normales > umbral_prueba
    ))

    tabla_percentiles.append({
        "percentil": percentil,
        "umbral": umbral_prueba,
        "detectadas": detectadas_prueba,
        "total_anomalias": total_anomalias,
        "deteccion_porcentaje":
            detectadas_prueba / total_anomalias * 100,
        "falsas_alarmas": falsas_prueba,
        "falsas_alarmas_porcentaje":
            falsas_prueba / total_normales * 100
    })

df_percentiles = pd.DataFrame(tabla_percentiles)

print("\n" + "=" * 50)
print("COMPARACION DE PERCENTILES")
print("=" * 50)

print(
    df_percentiles.round(4).to_string(index=False)
)

df_percentiles.to_csv(
    "figuras/comparacion_percentiles.csv",
    index=False
)

# ==========================================
# EJERCICIO EXTRA
# COMPARACION DE CUELLOS DE BOTELLA
# ==========================================

tabla_cuellos = []

for cuello in CUELLOS:

    if cuello == CUELLO:
        modelo_prueba = autoencoder
    else:
        modelo_prueba = entrenar_autoencoder(cuello)

    errores_n = error_reconstruccion(
        modelo_prueba,
        X_val_esc
    )

    errores_a = error_reconstruccion(
        modelo_prueba,
        X_anomalias_esc
    )

    umbral_prueba = np.percentile(
        errores_n,
        PERCENTIL
    )

    detectadas_prueba = int(np.sum(
        errores_a > umbral_prueba
    ))

    falsas_prueba = int(np.sum(
        errores_n > umbral_prueba
    ))

    tabla_cuellos.append({
        "cuello": cuello,
        "arquitectura": str((4, cuello, 4)),
        "umbral": umbral_prueba,
        "error_normal_promedio": np.mean(errores_n),
        "error_anomalia_promedio": np.mean(errores_a),
        "detectadas": detectadas_prueba,
        "deteccion_porcentaje":
            detectadas_prueba / total_anomalias * 100,
        "falsas_alarmas": falsas_prueba,
        "falsas_alarmas_porcentaje":
            falsas_prueba / total_normales * 100
    })

df_cuellos = pd.DataFrame(tabla_cuellos)

print("\n" + "=" * 50)
print("COMPARACION DE CUELLOS DE BOTELLA")
print("=" * 50)

print(
    df_cuellos.round(4).to_string(index=False)
)

df_cuellos.to_csv(
    "figuras/comparacion_autoencoder.csv",
    index=False
)

# ==========================================
# IDENTIFICAR ERRORES NORMALES ELEVADOS
# ==========================================

resultados_normales = normales.loc[
    X_val.index
].copy()

resultados_normales["error_reconstruccion"] = (
    errores_normales
)

resultados_normales["falsa_alarma"] = (
    errores_normales > UMBRAL
)

resultados_normales = resultados_normales.sort_values(
    "error_reconstruccion",
    ascending=False
)

print("\n" + "=" * 50)
print("MUESTRAS NORMALES CON MAYOR ERROR")
print("=" * 50)

print(
    resultados_normales[
        [
            "ventana",
            "etiqueta",
            "error_reconstruccion",
            "falsa_alarma"
        ]
    ].head(5).to_string(index=False)
)

resultados_normales.to_csv(
    "figuras/errores_normales.csv",
    index=False
)

# ==========================================
# GUARDAR RESULTADOS DE ANOMALIAS
# ==========================================

resultados = anomalias.copy()

resultados["error_reconstruccion"] = (
    errores_anomalias
)

resultados["detectada"] = (
    errores_anomalias > UMBRAL
)

resultados.to_csv(
    "figuras/resultados_autoencoder.csv",
    index=False
)

# ==========================================
# GUARDAR DETECTOR
# ==========================================

joblib.dump(
    {
        "autoencoder": autoencoder,
        "escalador": escalador,
        "umbral": UMBRAL,
        "columnas": columnas,
        "percentil": PERCENTIL,
        "cuello": CUELLO,
        "clases_normales": sorted(
            normales["etiqueta"].unique().tolist()
        )
    },
    "detector.pkl"
)

print("\nDetector guardado correctamente.")

# ==========================================
# HISTOGRAMA DE ERRORES
# ==========================================

todos_errores = np.concatenate([
    errores_normales,
    errores_anomalias
])

# Evitar problemas con valores cero
# al utilizar escala logaritmica.

EPSILON = 1e-10

normales_grafica = np.maximum(
    errores_normales,
    EPSILON
)

anomalias_grafica = np.maximum(
    errores_anomalias,
    EPSILON
)

minimo = max(
    float(np.min(todos_errores)),
    EPSILON
)

maximo = max(
    float(np.max(todos_errores)),
    minimo * 1.01
)

bins = np.geomspace(
    minimo,
    maximo,
    30
)

plt.figure(figsize=(12, 7))

plt.hist(
    normales_grafica,
    bins=bins,
    alpha=0.65,
    color="blue",
    edgecolor="black",
    label="Piezas normales"
)

plt.hist(
    anomalias_grafica,
    bins=bins,
    alpha=0.65,
    color="red",
    edgecolor="black",
    label="Muestras de prueba"
)

plt.axvline(
    max(UMBRAL, EPSILON),
    color="black",
    linestyle="--",
    linewidth=2,
    label=f"Umbral = {UMBRAL:.4f}"
)

plt.xscale("log")

plt.title(
    "Deteccion de anomalias con Autoencoder\n"
    f"Percentil {PERCENTIL} | "
    f"Cuello de botella: {CUELLO} neuronas"
)

plt.xlabel(
    "Error de reconstruccion (escala logaritmica)"
)

plt.ylabel("Frecuencia")

plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()

plt.savefig(
    "figuras/anomalias.png",
    dpi=300
)

# ==========================================
# COMPARACION CON DBSCAN
# ==========================================

print("\n" + "=" * 50)
print("COMPARACION CON LA SEMANA 11")
print("=" * 50)

print("DBSCAN: 3 de 30 muestras (10.00%)")

print(
    f"Autoencoder: {detectadas} de "
    f"{total_anomalias} muestras "
    f"({tasa_deteccion:.2f}%)"
)

# ==========================================
# ARCHIVOS GENERADOS
# ==========================================

print("\n" + "=" * 50)
print("ARCHIVOS GENERADOS")
print("=" * 50)

print("detector.pkl")
print("figuras/anomalias.png")
print("figuras/resultados_autoencoder.csv")
print("figuras/comparacion_percentiles.csv")
print("figuras/comparacion_autoencoder.csv")
print("figuras/errores_normales.csv")

print("\nPROCESO TERMINADO CORRECTAMENTE")

plt.show()
