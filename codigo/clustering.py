
# clustering.py
# K-Means y DBSCAN
# Clasificador de piezas con sensor TCR5000

import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA

# ==========================================================
# 1. RUTAS
# ==========================================================

RUTA_RAIZ = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

ruta_features = os.path.join(
    RUTA_RAIZ, "datos", "features.csv"
)

carpeta_figuras = os.path.join(
    RUTA_RAIZ, "figuras"
)

carpeta_datos = os.path.join(
    RUTA_RAIZ, "datos"
)

os.makedirs(carpeta_figuras, exist_ok=True)
os.makedirs(carpeta_datos, exist_ok=True)

# ==========================================================
# 2. CARGAR FEATURES
# ==========================================================

features = pd.read_csv(ruta_features)

print("\nDatos cargados correctamente")
print("Total de ventanas:", len(features))

# Características numéricas
columnas_X = features.drop(
    columns=["ventana", "etiqueta"]
).columns

X = features[columnas_X]

y = features["etiqueta"]

ventanas = features["ventana"]

# ==========================================================
# 3. K-MEANS CON 4 GRUPOS
# ==========================================================

escalador = StandardScaler()

X_esc = escalador.fit_transform(X)

kmeans = KMeans(
    n_clusters=4,
    n_init=10,
    random_state=42
)

grupos_kmeans = kmeans.fit_predict(X_esc)

tabla_kmeans = pd.crosstab(
    y,
    grupos_kmeans,
    rownames=["Color real"],
    colnames=["Grupo K-Means"]
)

print("\nCOMPARACION K-MEANS")
print(tabla_kmeans)

tabla_kmeans.to_csv(
    os.path.join(carpeta_figuras, "tabla_kmeans.csv")
)

# ==========================================================
# 4. PCA
# ==========================================================

pca = PCA(n_components=2)

componentes = pca.fit_transform(X_esc)

varianza = pca.explained_variance_ratio_

# ==========================================================
# 5. DBSCAN - COMPARACION DE EPS
# ==========================================================

valores_eps = [0.5, 0.8, 1.0, 1.2, 1.5]

resultados_eps = []

print("\n======================================")
print("COMPARACION DE VALORES EPS - DBSCAN")
print("======================================")

for eps in valores_eps:

    modelo = DBSCAN(
        eps=eps,
        min_samples=5
    )

    grupos = modelo.fit_predict(X_esc)

    n_grupos = len(
        set(grupos) - {-1}
    )

    n_ruido = list(grupos).count(-1)

    resultados_eps.append({
        "eps": eps,
        "grupos": n_grupos,
        "ruido": n_ruido
    })

    print(
        f"eps={eps} | "
        f"Grupos={n_grupos} | "
        f"Ruido={n_ruido}"
    )

tabla_eps = pd.DataFrame(resultados_eps)

tabla_eps.to_csv(
    os.path.join(
        carpeta_figuras,
        "tabla_dbscan_eps.csv"
    ),
    index=False
)

# ==========================================================
# 6. DBSCAN PRINCIPAL
# ==========================================================

EPS_ELEGIDO = 1.2

dbscan = DBSCAN(
    eps=EPS_ELEGIDO,
    min_samples=5
)

grupos_db = dbscan.fit_predict(X_esc)

n_grupos = len(
    set(grupos_db) - {-1}
)

n_ruido = list(grupos_db).count(-1)

print("\n======================================")
print("RESULTADO DBSCAN")
print("======================================")

print("EPS elegido:", EPS_ELEGIDO)
print("Grupos encontrados:", n_grupos)
print("Puntos de ruido:", n_ruido)

# ==========================================================
# 7. GRAFICA DBSCAN
# ==========================================================

plt.figure(figsize=(10, 7))

for grupo in sorted(set(grupos_db)):

    mascara = grupos_db == grupo

    if grupo == -1:

        plt.scatter(
            componentes[mascara, 0],
            componentes[mascara, 1],
            color="black",
            marker="x",
            s=90,
            label="Ruido (-1)"
        )

    else:

        plt.scatter(
            componentes[mascara, 0],
            componentes[mascara, 1],
            label=f"Grupo {grupo}",
            alpha=0.75,
            s=55
        )

plt.xlabel(
    f"PC1 ({varianza[0]*100:.2f}%)"
)

plt.ylabel(
    f"PC2 ({varianza[1]*100:.2f}%)"
)

plt.title(
    f"DBSCAN - Sensor TCR5000 (eps={EPS_ELEGIDO})"
)

plt.legend(title="Grupos DBSCAN")
plt.grid(alpha=0.3)
plt.tight_layout()

ruta_grafica = os.path.join(
    carpeta_figuras,
    "clustering.png"
)

plt.savefig(
    ruta_grafica,
    dpi=300
)

plt.show()

# ==========================================================
# 8. GUARDAR RESULTADOS DBSCAN
# ==========================================================

resultado = pd.DataFrame({
    "ventana": ventanas,
    "color_real": y,
    "grupo_dbscan": grupos_db,
    "PC1": componentes[:, 0],
    "PC2": componentes[:, 1]
})

resultado.to_csv(
    os.path.join(
        carpeta_figuras,
        "resultados_dbscan.csv"
    ),
    index=False
)

# ==========================================================
# 9. CREAR ANOMALIAS DE PRUEBA
# ==========================================================

# Esta prueba aparta una clase de los datos existentes.
# NO representa anomalías físicas reales.
# Solo sirve como evaluación preliminar.

COLOR_PRUEBA = "blanco"

y_normalizado = (
    y.astype(str)
    .str.strip()
    .str.lower()
)

mascara_prueba = (
    y_normalizado == COLOR_PRUEBA
)

datos_prueba = features.loc[
    mascara_prueba
].copy()

datos_normal = features.loc[
    ~mascara_prueba
].copy()

ruta_anomalias = os.path.join(
    carpeta_datos,
    "anomalias.csv"
)

if len(datos_prueba) > 0:

    datos_prueba.to_csv(
        ruta_anomalias,
        index=False
    )

    print("\n======================================")
    print("ARCHIVO DE PRUEBA CREADO")
    print("======================================")

    print("Archivo:", ruta_anomalias)
    print("Muestras apartadas:", len(datos_prueba))
    print("Clase apartada:", COLOR_PRUEBA)

else:

    print(
        "\nNo se encontró la clase seleccionada "
        "para la prueba."
    )

# ==========================================================
# 10. EVALUACION PRELIMINAR DE LA CLASE APARTADA
# ==========================================================

if len(datos_prueba) > 0:

    columnas_caracteristicas = list(columnas_X)

    X_normal = datos_normal[
        columnas_caracteristicas
    ]

    X_prueba = datos_prueba[
        columnas_caracteristicas
    ]

    # Escalado usando únicamente datos normales
    escalador_prueba = StandardScaler()

    X_normal_esc = escalador_prueba.fit_transform(
        X_normal
    )

    X_prueba_esc = escalador_prueba.transform(
        X_prueba
    )

    # Combinar normal y prueba para analizar densidad
    X_completo = pd.concat(
    [
        pd.DataFrame(X_normal_esc),
        pd.DataFrame(X_prueba_esc)
    ],
    ignore_index=True
    )

    dbscan_prueba = DBSCAN(
        eps=EPS_ELEGIDO,
        min_samples=5
    )

    etiquetas_prueba = dbscan_prueba.fit_predict(
        X_completo
    )

    cantidad_normal = len(X_normal_esc)

    etiquetas_anomalias = etiquetas_prueba[
        cantidad_normal:
    ]

    cantidad_ruido_prueba = list(
        etiquetas_anomalias
    ).count(-1)

    cantidad_detectada = len(
        etiquetas_anomalias
    )

    print("\n======================================")
    print("EVALUACION PRELIMINAR")
    print("======================================")

    print(
        "Muestras de prueba:",
        cantidad_detectada
    )

    print(
        "Muestras marcadas como ruido:",
        cantidad_ruido_prueba
    )

    porcentaje = (
        cantidad_ruido_prueba /
        cantidad_detectada * 100
    )

    print(
        f"Porcentaje marcado como ruido: "
        f"{porcentaje:.2f}%"
    )

    # Guardar resultado de prueba

    resultados_anomalias = datos_prueba.copy()

    resultados_anomalias[
        "resultado_dbscan"
    ] = etiquetas_anomalias

    resultados_anomalias[
        "marcada_como_ruido"
    ] = etiquetas_anomalias == -1

    resultados_anomalias.to_csv(
        os.path.join(
            carpeta_figuras,
            "resultado_prueba_anomalias.csv"
        ),
        index=False
    )

# ==========================================================
# 11. FINAL
# ==========================================================

print("\n======================================")
print("PROCESO TERMINADO")
print("======================================")

print("Grafica:", ruta_grafica)

print(
    "Tabla EPS:",
    os.path.join(
        carpeta_figuras,
        "tabla_dbscan_eps.csv"
    )
)

print(
    "Resultados:",
    os.path.join(
        carpeta_figuras,
        "resultados_dbscan.csv"
    )
)

print(
    "Proceso completado correctamente."
)
