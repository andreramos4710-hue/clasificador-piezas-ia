
# prueba_control.py
# Semana 13 - Pruebas sin hardware
# Clasificador de colores TCR5000

import os
import pandas as pd

from control import (
    detectar_anomalia,
    clasificar,
    umbral_anomalia,
    UMBRAL_CONFIANZA,
    ORDENES
)

# ==========================================
# 1. RUTAS
# ==========================================

RAIZ = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATOS = os.path.join(RAIZ, "datos")

FIGURAS = os.path.join(RAIZ, "figuras")

os.makedirs(FIGURAS, exist_ok=True)

# ==========================================
# 2. CARGAR DATOS
# ==========================================

normales = pd.read_csv(
    os.path.join(DATOS, "features.csv")
)

anomalias = pd.read_csv(
    os.path.join(DATOS, "anomalias.csv")
)

print("\n" + "=" * 60)
print("PRUEBA DEL SISTEMA SIN ARDUINO")
print("=" * 60)

print("Ventanas normales:", len(normales))
print("Ventanas anomalas:", len(anomalias))

print(f"Umbral de anomalia: {umbral_anomalia:.6f}")
print(f"Confianza minima: {UMBRAL_CONFIANZA:.0%}")

# ==========================================
# 3. FUNCION DE DECISION
# ==========================================

def evaluar(caracteristicas):

    es_anomala, error = detectar_anomalia(
        caracteristicas
    )

    if es_anomala:

        return (
            "Rechazo",
            error,
            None,
            "Anomalia detectada"
        )

    color, confianza = clasificar(
        caracteristicas
    )

    if confianza < UMBRAL_CONFIANZA:

        return (
            "Rechazo",
            error,
            confianza,
            "Baja confianza"
        )

    if color not in ("Negro", "Rojo", "Blanco"):

        return (
            "Rechazo",
            error,
            confianza,
            "Clase desconocida"
        )

    return (
        color,
        error,
        confianza,
        "Pieza aceptada"
    )


# ==========================================
# 4. EVALUAR VENTANAS
# ==========================================

resultados = []

for tipo, datos in [
    ("Normal", normales),
    ("Anomalia", anomalias)
]:

    for _, fila in datos.iterrows():

        caracteristicas = fila.to_dict()

        resultado, error, confianza, motivo = (
            evaluar(caracteristicas)
        )

        etiqueta = str(
            fila["etiqueta"]
        ).strip().capitalize()

        orden = ORDENES[resultado].decode()

        if tipo == "Normal":

            correcto = resultado == etiqueta

        else:

            correcto = resultado == "Rechazo"

        resultados.append({

            "ventana": fila["ventana"],

            "tipo": tipo,

            "etiqueta_real": etiqueta,

            "resultado": resultado,

            "error_reconstruccion": error,

            "umbral_anomalia": umbral_anomalia,

            "confianza": confianza,

            "motivo": motivo,

            "orden": orden,

            "correcto": correcto
        })

        print(
            f"{tipo} | "
            f"Real: {etiqueta} | "
            f"Resultado: {resultado} | "
            f"Error: {error:.6f} | "
            f"Orden: {orden}"
        )

# ==========================================
# 5. CONVERTIR RESULTADOS A TABLA
# ==========================================

df = pd.DataFrame(resultados)

df_normales = df[
    df["tipo"] == "Normal"
]

df_anomalias = df[
    df["tipo"] == "Anomalia"
]

# ==========================================
# 6. CALCULAR RESULTADOS
# ==========================================

total_normales = len(df_normales)

total_anomalias = len(df_anomalias)

normales_correctas = int(
    df_normales["correcto"].sum()
)

falsas_alarmas = int(
    (df_normales["resultado"] == "Rechazo").sum()
)

anomalias_detectadas = int(
    (
        df_anomalias["motivo"] ==
        "Anomalia detectada"
    ).sum()
)

anomalias_rechazadas = int(
    (
        df_anomalias["resultado"] ==
        "Rechazo"
    ).sum()
)

anomalias_no_detectadas = (
    total_anomalias - anomalias_rechazadas
)

rechazos_confianza = int(
    (df["motivo"] == "Baja confianza").sum()
)

tasa_clasificacion = (
    normales_correctas / total_normales
) * 100

tasa_deteccion = (
    anomalias_detectadas / total_anomalias
) * 100

tasa_rechazo_anomalias = (
    anomalias_rechazadas / total_anomalias
) * 100

tasa_falsas_alarmas = (
    falsas_alarmas / total_normales
) * 100

exactitud_general = (
    df["correcto"].sum() / len(df)
) * 100

# ==========================================
# 7. MOSTRAR RESULTADOS
# ==========================================

print("\n" + "=" * 60)
print("RESULTADOS GENERALES")
print("=" * 60)

print("Total de ventanas:", len(df))

print("Ventanas normales:", total_normales)

print("Ventanas anomalas:", total_anomalias)

print("Normales clasificadas correctamente:",
      normales_correctas)

print("Falsas alarmas:", falsas_alarmas)

print("Anomalias detectadas por autoencoder:",
      anomalias_detectadas)

print("Anomalias rechazadas por el sistema:",
      anomalias_rechazadas)

print("Anomalias aceptadas incorrectamente:",
      anomalias_no_detectadas)

print("Rechazos por baja confianza:",
      rechazos_confianza)

print(
    f"Clasificacion correcta de normales: "
    f"{tasa_clasificacion:.2f}%"
)

print(
    f"Tasa de deteccion del autoencoder: "
    f"{tasa_deteccion:.2f}%"
)

print(
    f"Tasa de rechazo de anomalias: "
    f"{tasa_rechazo_anomalias:.2f}%"
)

print(
    f"Tasa de falsas alarmas: "
    f"{tasa_falsas_alarmas:.2f}%"
)

print(
    f"Exactitud general sobre estos datos: "
    f"{exactitud_general:.2f}%"
)

# ==========================================
# 8. TABLA GENERAL
# ==========================================

tabla = pd.DataFrame({

    "Evaluacion": [

        "Normales correctas",

        "Anomalias detectadas por autoencoder",

        "Anomalias rechazadas por el sistema",

        "Falsas alarmas"
    ],

    "Detectadas": [

        normales_correctas,

        anomalias_detectadas,

        anomalias_rechazadas,

        falsas_alarmas
    ],

    "Total": [

        total_normales,

        total_anomalias,

        total_anomalias,

        total_normales
    ],

    "Tasa": [

        tasa_clasificacion,

        tasa_deteccion,

        tasa_rechazo_anomalias,

        tasa_falsas_alarmas
    ]
})

print("\nTABLA DE RESULTADOS")

print(
    tabla.round(2).to_string(index=False)
)

# ==========================================
# 9. RESULTADOS POR TIPO DE ANOMALIA
# ==========================================

tabla_anomalias = (
    df_anomalias.groupby("etiqueta_real")
    ["correcto"]
    .agg(
        rechazadas="sum",
        total="size"
    )
)

tabla_anomalias["tasa"] = (

    tabla_anomalias["rechazadas"] /

    tabla_anomalias["total"]

) * 100

print("\nRESULTADOS POR TIPO DE ANOMALIA")

print(
    tabla_anomalias.round(2).to_string()
)

# ==========================================
# 10. GUARDAR RESULTADOS
# ==========================================

df.to_csv(

    os.path.join(
        FIGURAS,
        "resultados_control.csv"
    ),

    index=False
)

tabla.to_csv(

    os.path.join(
        FIGURAS,
        "tabla_control.csv"
    ),

    index=False
)

tabla_anomalias.to_csv(

    os.path.join(
        FIGURAS,
        "control_por_anomalia.csv"
    )
)

print("\n" + "=" * 60)
print("ARCHIVOS GENERADOS")
print("=" * 60)

print("figuras/resultados_control.csv")

print("figuras/tabla_control.csv")

print("figuras/control_por_anomalia.csv")

print("\nPRUEBA TERMINADA CORRECTAMENTE")
print("No se enviaron comandos fisicos al Arduino.")
