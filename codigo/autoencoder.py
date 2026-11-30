# autoencoder.py
# Detector de anomalias
# Proyecto: Clasificador de colores TCR5000
# Semana 12

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor

from generar_anomalias import separar

# ==========================================
# 1. CONFIGURACION
# ==========================================

RAIZ = Path(__file__).resolve().parent.parent

DATOS = RAIZ / "datos"

FIGURAS = RAIZ / "figuras"

FIGURAS.mkdir(exist_ok=True)

PERCENTIL = 95

CUELLO = 2

# ==========================================
# 2. CARGAR DATOS
# ==========================================

features = pd.read_csv(
    DATOS / "features.csv"
)

anomalias = pd.read_csv(
    DATOS / "anomalias.csv"
)

columnas = [
    c for c in features.columns
    if c not in ["ventana", "etiqueta"]
]

print("\n" + "=" * 50)
print("DATOS DEL PROYECTO")
print("=" * 50)

print("\nCaracteristicas:", len(columnas))

print("\nClases normales:")
print(features["etiqueta"].value_counts())

print("\nTipos de anomalias sinteticas:")
print(anomalias["etiqueta"].value_counts())

# ==========================================
# 3. SEPARAR DATOS NORMALES
# ==========================================

train, cal, test = separar(features)

assert set(train["etiqueta"]) == {
    "negro", "rojo", "blanco"
}

assert set(
    zip(
        anomalias["ventana_origen"],
        anomalias["color_origen"]
    )
) <= set(
    zip(
        test["ventana"],
        test["etiqueta"]
    )
)

print("\nMuestras de entrenamiento:", len(train))

print("Muestras de calibracion:", len(cal))

print("Muestras normales de prueba:", len(test))

# ==========================================
# 4. ESTANDARIZACION
# ==========================================

escalador = StandardScaler()

X_train = escalador.fit_transform(
    train[columnas]
)

# ==========================================
# 5. ENTRENAR AUTOENCODER
# ==========================================

autoencoder = MLPRegressor(

    hidden_layer_sizes=(4, CUELLO, 4),

    activation="relu",

    max_iter=5000,

    random_state=42
)

autoencoder.fit(
    X_train,
    X_train
)

print("\nAutoencoder entrenado correctamente.")

# ==========================================
# 6. ERROR DE RECONSTRUCCION
# ==========================================

def errores(df):

    X_esc = escalador.transform(
        df[columnas]
    )

    reconstruccion = autoencoder.predict(
        X_esc
    )

    return np.mean(
        (X_esc - reconstruccion) ** 2,
        axis=1
    )

errores_calibracion = errores(cal)

errores_normales = errores(test)

errores_anomalias = errores(anomalias)

# ==========================================
# 7. CALCULAR UMBRAL
# ==========================================

UMBRAL = float(
    np.percentile(
        errores_calibracion,
        PERCENTIL
    )
)

print("\n" + "=" * 50)
print("UMBRAL DE DETECCION")
print("=" * 50)

print("Percentil:", PERCENTIL)

print(f"Umbral: {UMBRAL:.6f}")

# ==========================================
# 8. DETECTAR ANOMALIAS
# ==========================================

anomalias["error_reconstruccion"] = (
    errores_anomalias
)

anomalias["detectada"] = (
    errores_anomalias > UMBRAL
)

normales = test.copy()

normales["error_reconstruccion"] = (
    errores_normales
)

normales["falsa_alarma"] = (
    errores_normales > UMBRAL
)

detectadas = int(
    anomalias["detectada"].sum()
)

total_anomalias = len(anomalias)

falsas_alarmas = int(
    normales["falsa_alarma"].sum()
)

total_normales = len(normales)

tasa_deteccion = (
    detectadas / total_anomalias
) * 100

tasa_falsas_alarmas = (
    falsas_alarmas / total_normales
) * 100

# ==========================================
# 9. RESULTADOS POR TIPO
# ==========================================

resultados_tipo = (
    anomalias.groupby("etiqueta")["detectada"]
    .agg(
        detectadas="sum",
        total="size"
    )
)

resultados_tipo["tasa"] = (
    resultados_tipo["detectadas"] /
    resultados_tipo["total"]
) * 100

print("\n" + "=" * 50)
print("RESULTADOS POR TIPO DE ANOMALIA")
print("=" * 50)

print(
    resultados_tipo.round(2).to_string()
)

# ==========================================
# 10. TABLA GENERAL
# ==========================================

tabla = pd.DataFrame({

    "Evaluacion": [
        "Anomalias sinteticas",
        "Falsas alarmas sobre normales"
    ],

    "Detectadas": [
        detectadas,
        falsas_alarmas
    ],

    "Total": [
        total_anomalias,
        total_normales
    ],

    "Tasa": [
        tasa_deteccion,
        tasa_falsas_alarmas
    ]
})

print("\n" + "=" * 50)
print("TABLA GENERAL DE RESULTADOS")
print("=" * 50)

print(
    tabla.round(2).to_string(index=False)
)

# ==========================================
# 11. GUARDAR RESULTADOS
# ==========================================

resultados_tipo.to_csv(
    FIGURAS / "resultados_por_tipo.csv"
)

anomalias.to_csv(
    FIGURAS / "resultados_autoencoder.csv",
    index=False
)

normales.to_csv(
    FIGURAS / "errores_normales.csv",
    index=False
)

tabla.to_csv(
    FIGURAS / "tabla_resultados.csv",
    index=False
)

# ==========================================
# 12. GUARDAR DETECTOR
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
            train["etiqueta"].unique()
        )
    },

    RAIZ / "detector.pkl"
)

print("\nDetector guardado correctamente.")

# ==========================================
# 13. HISTOGRAMA DE ANOMALIAS
# ==========================================

todos = np.concatenate([
    errores_normales,
    errores_anomalias,
    [UMBRAL]
])

minimo = max(
    float(np.min(todos)),
    1e-12
)

maximo = max(
    float(np.max(todos)) * 1.01,
    minimo * 1.01
)

bins = np.geomspace(
    minimo,
    maximo,
    30
)

plt.figure(figsize=(12, 7))

plt.hist(

    np.maximum(errores_normales, 1e-12),

    bins=bins,

    color="blue",

    alpha=0.65,

    edgecolor="black",

    label="Piezas normales"
)

plt.hist(

    np.maximum(errores_anomalias, 1e-12),

    bins=bins,

    color="red",

    alpha=0.65,

    edgecolor="black",

    label="Anomalias sinteticas"
)

plt.axvline(

    max(UMBRAL, 1e-12),

    color="black",

    linestyle="--",

    linewidth=2,

    label=f"Umbral = {UMBRAL:.4f}"
)

plt.xscale("log")

plt.title(
    "Deteccion de anomalias con Autoencoder\n"
    "Percentil 95 | Cuello de botella: 2 neuronas"
)

plt.xlabel(
    "Error de reconstruccion (escala logaritmica)"
)

plt.ylabel("Frecuencia")

plt.legend()

plt.grid(alpha=0.25)

plt.tight_layout()

plt.savefig(
    FIGURAS / "anomalias.png",
    dpi=300
)

print("\n" + "=" * 50)
print("ARCHIVOS GENERADOS")
print("=" * 50)

print("detector.pkl")
print("figuras/anomalias.png")
print("figuras/resultados_por_tipo.csv")
print("figuras/resultados_autoencoder.csv")
print("figuras/errores_normales.csv")
print("figuras/tabla_resultados.csv")

print("\nPROCESO TERMINADO CORRECTAMENTE")

plt.show()