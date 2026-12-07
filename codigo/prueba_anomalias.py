
# prueba_anomalias.py
# Semana 10 - Evaluacion de piezas raras con KNN

import os
import pandas as pd
import numpy as np
import joblib

# 1. RUTAS

RUTA_RAIZ = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

ruta_modelo = os.path.join(
    RUTA_RAIZ, "modelo.pkl"
)

ruta_anomalias = os.path.join(
    RUTA_RAIZ, "datos", "anomalias.csv"
)

carpeta_figuras = os.path.join(
    RUTA_RAIZ, "figuras"
)

os.makedirs(carpeta_figuras, exist_ok=True)

# 2. CARGAR MODELO KNN

paquete = joblib.load(ruta_modelo)

modelo = paquete["modelo"]
escalador = paquete["escalador"]
columnas = paquete["columnas"]

# 3. CARGAR ANOMALIAS

anomalias = pd.read_csv(ruta_anomalias)

X = anomalias[columnas]

X_esc = escalador.transform(X)

# 4. CLASIFICAR SIN AUTOENCODER

predicciones = modelo.predict(X_esc)

probabilidades = modelo.predict_proba(X_esc)

confianzas = np.max(probabilidades, axis=1)

# 5. GUARDAR RESULTADOS

resultados = pd.DataFrame({
    "ventana": range(1, len(anomalias) + 1),
    "etiqueta_real": "anomalia",
    "prediccion_knn": predicciones,
    "confianza": confianzas,
    "confianza_porcentaje": confianzas * 100
})

if "tipo_anomalia" in anomalias.columns:

    resultados["tipo_anomalia"] = (
        anomalias["tipo_anomalia"]
    )

elif "etiqueta" in anomalias.columns:

    resultados["tipo_anomalia"] = (
        anomalias["etiqueta"]
    )

# 6. MOSTRAR RESULTADOS

print("=" * 60)
print("PRUEBA DE ANOMALIAS CON KNN")
print("SIN AUTOENCODER")
print("=" * 60)

print("\nTotal de anomalias:", len(anomalias))

print("\nRESULTADOS POR VENTANA\n")

print(resultados.to_string(index=False))

print("\nCLASIFICACIONES DEL KNN")

print(
    resultados["prediccion_knn"].value_counts()
)

print(
    f"\nConfianza promedio: "
    f"{confianzas.mean() * 100:.2f}%"
)

print(
    f"Confianza maxima: "
    f"{confianzas.max() * 100:.2f}%"
)

print(
    f"Confianza minima: "
    f"{confianzas.min() * 100:.2f}%"
)

print(
    "\nAnomalias clasificadas con confianza >= 60%:",
    np.sum(confianzas >= 0.6)
)

print(
    "Anomalias clasificadas con confianza del 100%:",
    np.sum(np.isclose(confianzas, 1.0))
)

# 7. EXPORTAR RESULTADOS

ruta_salida = os.path.join(
    carpeta_figuras,
    "anomalias_knn.csv"
)

resultados.to_csv(
    ruta_salida,
    index=False
)

print("\nArchivo generado:")
print("figuras/anomalias_knn.csv")

print("\nPRUEBA TERMINADA CORRECTAMENTE")
