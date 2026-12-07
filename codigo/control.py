
# control.py
# Clasificador de colores TCR5000
# Semana 13 - Clasificacion, anomalias y registro automatico

import os
import time
import csv
import joblib
import serial
import numpy as np
import pandas as pd

from datetime import datetime

# ==========================================================
# 1. CONFIGURACION
# ==========================================================

PUERTO = "COM3"
BAUDIOS = 115200
N_MUESTRAS = 200
FS = 100.0
UMBRAL = 50

UMBRAL_CONFIANZA = 0.60

ORDENES = {
    "Negro": b"A",
    "Rojo": b"B",
    "Blanco": b"C",
    "Rechazo": b"D"
}

# ==========================================================
# 2. RUTAS Y CARGA DE LOS MODELOS
# ==========================================================

RAIZ = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

RUTA_MODELO = os.path.join(RAIZ, "modelo.pkl")

RUTA_DETECTOR = os.path.join(RAIZ, "detector.pkl")

RUTA_REGISTRO = os.path.join(
    RAIZ, "datos", "registro.csv"
)

if not os.path.exists(RUTA_MODELO):

    raise FileNotFoundError(
        f"No se encontro el modelo: {RUTA_MODELO}"
    )

if not os.path.exists(RUTA_DETECTOR):

    raise FileNotFoundError(
        f"No se encontro el detector: {RUTA_DETECTOR}"
    )

# Cargar clasificador KNN

paquete = joblib.load(RUTA_MODELO)

modelo = paquete["modelo"]
escalador = paquete["escalador"]
columnas = paquete["columnas"]

# Cargar detector de anomalias

detector = joblib.load(RUTA_DETECTOR)

autoencoder = detector["autoencoder"]
escalador_detector = detector["escalador"]
columnas_detector = detector["columnas"]
umbral_anomalia = float(detector["umbral"])

print("=" * 55)
print("SISTEMA DE CLASIFICACION - SEMANA 13")
print("=" * 55)

print("Modelo KNN cargado correctamente.")
print("Autoencoder cargado correctamente.")

print("Caracteristicas KNN:", len(columnas))

print(
    "Caracteristicas detector:",
    len(columnas_detector)
)

print(
    f"Umbral de anomalia: {umbral_anomalia:.6f}"
)

print(
    f"Confianza minima: {UMBRAL_CONFIANZA:.0%}"
)

print("Puerto:", PUERTO)

# ==========================================================
# 3. CAPTURAR VENTANA
# ==========================================================

def capturar_ventana(ser, n):

    muestras = []

    while len(muestras) < n:

        linea = ser.readline().decode(
            "utf-8",
            errors="ignore"
        ).strip()

        if not linea:
            continue

        try:

            valor = float(linea)

        except ValueError:

            continue

        if 0 <= valor <= 1023:

            muestras.append(valor)

    return np.asarray(muestras, dtype=float)


# ==========================================================
# 4. LIMPIAR VENTANA
# ==========================================================

def limpiar(ventana):

    ventana = np.asarray(
        ventana,
        dtype=float
    )

    if len(ventana) == 0:

        raise ValueError(
            "La ventana esta vacia."
        )

    serie = pd.Series(ventana)

    limpia = serie.rolling(
        window=5,
        center=True,
        min_periods=1
    ).mean()

    return limpia.to_numpy(dtype=float)


# ==========================================================
# 5. CALCULAR CARACTERISTICAS
# ==========================================================

def calcular_features(x):

    x = np.asarray(x, dtype=float)

    if len(x) < 2:

        raise ValueError(
            "Se necesitan al menos 2 muestras."
        )

    # Caracteristicas temporales

    media = np.mean(x)

    desviacion = np.std(x)

    minimo = np.min(x)

    maximo = np.max(x)

    rango = maximo - minimo

    energia = np.sum(x ** 2)

    duracion = np.sum(
        np.abs(x - media) > UMBRAL
    )

    # Transformada rapida de Fourier

    x_fft = x - media

    espectro = np.abs(
        np.fft.rfft(x_fft)
    )

    frecuencias = np.fft.rfftfreq(
        len(x_fft),
        d=1 / FS
    )

    # Eliminar componente de 0 Hz

    espectro = espectro[1:]

    frecuencias = frecuencias[1:]

    # Caracteristicas espectrales

    energia_espectral = np.sum(
        espectro ** 2
    )

    if np.sum(espectro) > 1e-12:

        f_dominante = frecuencias[
            np.argmax(espectro)
        ]

        centroide = (
            np.sum(frecuencias * espectro)
            / np.sum(espectro)
        )

    else:

        f_dominante = 0.0

        centroide = 0.0

    banda_baja = np.sum(
        espectro[
            (frecuencias > 0) &
            (frecuencias < 10)
        ] ** 2
    )

    banda_media = np.sum(
        espectro[
            (frecuencias >= 10) &
            (frecuencias < 25)
        ] ** 2
    )

    banda_alta = np.sum(
        espectro[
            (frecuencias >= 25) &
            (frecuencias <= FS / 2)
        ] ** 2
    )

    return {

        "media": media,

        "desv": desviacion,

        "minimo": minimo,

        "maximo": maximo,

        "rango": rango,

        "energia": energia,

        "duracion": duracion,

        "f_dominante": f_dominante,

        "energia_espectral": energia_espectral,

        "centroide": centroide,

        "banda_baja": banda_baja,

        "banda_media": banda_media,

        "banda_alta": banda_alta
    }


# ==========================================================
# 6. PREPARAR ENTRADA DE LOS MODELOS
# ==========================================================

def preparar_entrada(
    caracteristicas,
    columnas_modelo
):

    faltantes = [

        c for c in columnas_modelo

        if c not in caracteristicas
    ]

    if faltantes:

        raise ValueError(
            f"Caracteristicas faltantes: {faltantes}"
        )

    return pd.DataFrame(

        [[
            caracteristicas[c]
            for c in columnas_modelo
        ]],

        columns=columnas_modelo
    )


# ==========================================================
# 7. DETECTAR ANOMALIAS
# ==========================================================

def detectar_anomalia(caracteristicas):

    entrada = preparar_entrada(
        caracteristicas,
        columnas_detector
    )

    entrada_escalada = (
        escalador_detector.transform(entrada)
    )

    reconstruccion = autoencoder.predict(
        entrada_escalada
    )

    # Error cuadratico medio de reconstruccion

    error = float(

        np.mean(
            (entrada_escalada - reconstruccion) ** 2
        )
    )

    es_anomala = error > umbral_anomalia

    return es_anomala, error


# ==========================================================
# 8. CLASIFICAR Y CALCULAR CONFIANZA
# ==========================================================

def clasificar(caracteristicas):

    entrada = preparar_entrada(
        caracteristicas,
        columnas
    )

    entrada_escalada = escalador.transform(
        entrada
    )

    probabilidades = modelo.predict_proba(
        entrada_escalada
    )[0]

    confianza = float(
        np.max(probabilidades)
    )

    prediccion = modelo.predict(
        entrada_escalada
    )[0]

    color = str(
        prediccion
    ).strip().capitalize()

    return color, confianza


# ==========================================================
# 9. LOGICA DE DECISION
# ==========================================================

def decidir(ventana):

    caracteristicas = calcular_features(
        ventana
    )

    # Primero detectar anomalias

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

    # Solo clasificar si la pieza es normal

    color, confianza = clasificar(
        caracteristicas
    )

    # Rechazar por baja confianza

    if confianza < UMBRAL_CONFIANZA:

        return (
            "Rechazo",
            error,
            confianza,
            "Baja confianza"
        )

    # Verificar que la clase sea conocida

    if color not in (
        "Negro",
        "Rojo",
        "Blanco"
    ):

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


# ==========================================================
# 10. REGISTRO AUTOMATICO DE ANOMALIAS
# ==========================================================

def registrar_anomalia(
    numero,
    error,
    confianza,
    motivo
):

    os.makedirs(

        os.path.dirname(RUTA_REGISTRO),

        exist_ok=True
    )

    nuevo = (

        not os.path.exists(RUTA_REGISTRO)

        or os.path.getsize(RUTA_REGISTRO) == 0
    )

    with open(

        RUTA_REGISTRO,

        "a",

        newline="",

        encoding="utf-8"

    ) as archivo:

        escritor = csv.writer(archivo)

        # Crear encabezados si el archivo es nuevo

        if nuevo:

            escritor.writerow([

                "fecha",

                "hora",

                "ventana",

                "error_reconstruccion",

                "umbral_anomalia",

                "confianza",

                "motivo",

                "orden"
            ])

        ahora = datetime.now()

        # Guardar informacion del rechazo

        escritor.writerow([

            ahora.strftime("%Y-%m-%d"),

            ahora.strftime("%H:%M:%S"),

            numero,

            round(error, 6),

            round(umbral_anomalia, 6),

            round(confianza, 4)
            if confianza is not None else "",

            motivo,

            "D"
        ])

    print(
        "Rechazo guardado en datos/registro.csv"
    )


# ==========================================================
# 11. PROGRAMA PRINCIPAL
# ==========================================================

def main():


    numero_ventana = 0

    aceptadas = 0

    rechazadas = 0

    anomalias_detectadas = 0

    rechazos_confianza = 0

    try:

        with serial.Serial(

            PUERTO,

            BAUDIOS,

            timeout=3

        ) as arduino:

            # Esperar reinicio del Arduino

            time.sleep(2)

            arduino.reset_input_buffer()

            print("\nSistema iniciado.")

            print("Sensor TCR5000 conectado.")

            print("Detector de anomalias activo.")

            print("Registro automatico activo.")

            print("Esperando piezas...")

            print(
                "Presiona Ctrl+C para detener.\n"
            )

            while True:

                # 1. Capturar ventana

                ventana = capturar_ventana(
                    arduino,
                    N_MUESTRAS
                )

                # 2. Limpiar ventana

                ventana_limpia = limpiar(
                    ventana
                )

                # 3. Tomar decision

                inicio = time.perf_counter()

                resultado, error, confianza, motivo = (
                    decidir(ventana_limpia)
                )

                tiempo_ms = (

                    time.perf_counter() - inicio

                ) * 1000

                numero_ventana += 1

                # 4. Enviar orden al Arduino

                              # 4. Enviar orden al Arduino

                orden = ORDENES[resultado]

                arduino.write(orden)
                arduino.flush()

                # Tiempo de actuacion

                if resultado == "Rechazo":

                    time.sleep(1.0)

                else:

                    time.sleep(0.5)

                # Regresar a posicion de reposo

                arduino.write(b"0")
                arduino.flush()

                # Esperar el regreso del servomotor

                time.sleep(0.5)

                # Limpiar muestras acumuladas

                arduino.reset_input_buffer()

                # 5. Contabilizar resultados

                if resultado == "Rechazo":

                    rechazadas += 1

                    if motivo == "Anomalia detectada":

                        anomalias_detectadas += 1

                    elif motivo == "Baja confianza":

                        rechazos_confianza += 1

                    # Guardar rechazo en CSV

                    registrar_anomalia(

                        numero_ventana,

                        error,

                        confianza,

                        motivo
                    )

                else:

                    aceptadas += 1

                # 6. Mostrar resultados

                print("-" * 55)

                print(
                    f"Ventana: {numero_ventana}"
                )

                print(
                    f"Resultado: {resultado}"
                )

                print(
                    f"Motivo: {motivo}"
                )

                print(
                    f"Error de reconstruccion: {error:.6f}"
                )

                print(
                    f"Umbral de anomalia: {umbral_anomalia:.6f}"
                )

                if confianza is not None:

                    print(
                        f"Confianza KNN: {confianza:.2%}"
                    )

                else:

                    print(
                        "Confianza KNN: No se clasifico"
                    )

                print(
                    f"Orden: {orden.decode()}"
                )

                print(
                    f"Tiempo: {tiempo_ms:.2f} ms"
                )

                print(
                    f"Aceptadas: {aceptadas}"
                )

                print(
                    f"Rechazadas: {rechazadas}"
                )

                print(
                    f"Anomalias detectadas: {anomalias_detectadas}"
                )

                print(
                    f"Rechazos por confianza: {rechazos_confianza}"
                )

    except serial.SerialException as error:

        print(
            "\nError de comunicacion serial:",
            error
        )

        print(
            "Revisa el puerto COM, el cable y Arduino."
        )

    except KeyboardInterrupt:

        print(
            "\nControl detenido por el usuario."
        )

    except Exception as error:

        print(
            "\nError durante el control:",
            error
        )

    finally:

        print("\n" + "=" * 55)

        print("RESUMEN DEL SISTEMA")

        print("=" * 55)

        print(
            f"Ventanas procesadas: {numero_ventana}"
        )

        print(
            f"Aceptadas: {aceptadas}"
        )

        print(
            f"Rechazadas: {rechazadas}"
        )

        print(
            f"Anomalias detectadas: {anomalias_detectadas}"
        )

        print(
            f"Rechazos por confianza: {rechazos_confianza}"
        )

        if numero_ventana > 0:

            tasa_rechazo = (
                rechazadas / numero_ventana
            ) * 100

            print(
                f"Tasa de rechazo: {tasa_rechazo:.2f}%"
            )

        print(
            f"Ruta del registro: {RUTA_REGISTRO}"
        )

        print("Programa finalizado.")


if __name__ == "__main__":

    main()
