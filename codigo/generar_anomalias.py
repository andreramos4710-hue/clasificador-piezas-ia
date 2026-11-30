# generar_anomalias.py
# Generacion de anomalias sinteticas
# Proyecto: Clasificador de colores TCR5000
# Semana 12

from pathlib import Path
import numpy as np
import pandas as pd
import shutil

from sklearn.model_selection import train_test_split

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"

# ==========================================
# 1. SEPARAR LOS DATOS
# ==========================================

def separar(df):

    train, resto = train_test_split(
        df,
        test_size=0.30,
        random_state=42,
        stratify=df["etiqueta"]
    )

    cal, test = train_test_split(
        resto,
        test_size=0.50,
        random_state=42,
        stratify=resto["etiqueta"]
    )

    return train, cal, test

# ==========================================
# 2. GENERAR ANOMALIAS SINTETICAS
# ==========================================

def generar():

    df = pd.read_csv(DATOS / "features.csv")

    _, _, test = separar(df)

    filas = []

    tipos = [
        "objeto_ajeno",
        "pieza_danada",
        "posicion_incorrecta"
    ]

    for j, tipo in enumerate(tipos):

        bases = test.sample(
            5,
            random_state=42 + j
        )

        for _, base in bases.iterrows():

            r = base.copy()

            # Perturbaciones hipoteticas
            a, b = [
                (0.7, 200),
                (2.0, 0),
                (0.65, 40)
            ][j]

            # Caracteristicas temporales
            for c in ["media", "minimo", "maximo"]:

                r[c] = a * base[c] + b

            r["desv"] = a * base["desv"]

            r["rango"] = (
                r["maximo"] - r["minimo"]
            )

            n = base["energia"] / (
                base["media"] ** 2 +
                base["desv"] ** 2
            )

            r["energia"] = n * (
                r["media"] ** 2 +
                r["desv"] ** 2
            )

            # Caracteristicas espectrales
            for c in [
                "energia_espectral",
                "banda_baja",
                "banda_media",
                "banda_alta"
            ]:

                r[c] = a * a * base[c]

            # Conservar duracion original
            r["duracion"] = base["duracion"]

            # Identificacion de la anomalia
            r["ventana"] = 1000 + len(filas)

            r["etiqueta"] = tipo

            r["ventana_origen"] = base["ventana"]

            r["color_origen"] = base["etiqueta"]

            r["origen"] = "sintetica"

            filas.append(r)

    # ======================================
    # 3. GUARDAR ARCHIVOS
    # ======================================

    salida = DATOS / "anomalias.csv"

    respaldo = DATOS / "anomalias_simuladas.csv"

    if salida.exists() and not respaldo.exists():

        shutil.copy2(salida, respaldo)

    anomalias = pd.DataFrame(filas)

    anomalias.to_csv(
        salida,
        index=False
    )

    print("\n" + "=" * 50)
    print("ANOMALIAS SINTETICAS GENERADAS")
    print("=" * 50)

    print(anomalias["etiqueta"].value_counts())

    print("\nTotal de anomalias:", len(anomalias))

    print("\nArchivo guardado:")
    print(salida)

    print("\nProceso terminado correctamente.")

if __name__ == "__main__":

    generar()