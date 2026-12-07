
# pca.py
# Reduccion de dimensiones mediante PCA
# Clasificador de colores con sensor TCR5000
# Semana 10 - PCA con anomalias

import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. RUTAS DEL PROYECTO

RUTA_RAIZ = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

ruta_features = os.path.join(
    RUTA_RAIZ, "datos", "features.csv"
)

ruta_anomalias = os.path.join(
    RUTA_RAIZ, "datos", "anomalias.csv"
)

carpeta_figuras = os.path.join(
    RUTA_RAIZ, "figuras"
)

os.makedirs(carpeta_figuras, exist_ok=True)

# 2. CARGAR LOS DATOS

features = pd.read_csv(ruta_features)
anomalias = pd.read_csv(ruta_anomalias)

print("=" * 60)
print("PCA CON ANOMALIAS")
print("=" * 60)

print("Ventanas normales:", len(features))
print("Ventanas anomalas:", len(anomalias))

# 3. SEPARAR CARACTERISTICAS Y ETIQUETAS

columnas = features.drop(
    columns=["ventana", "etiqueta"]
).columns.tolist()

faltantes = [
    c for c in columnas
    if c not in anomalias.columns
]

if faltantes:
    raise ValueError(
        f"Faltan columnas en anomalias.csv: {faltantes}"
    )

X = features[columnas]

X_anomalias = anomalias[columnas]

y = features["etiqueta"].astype(str).str.lower()

ventanas = features["ventana"]

print("Numero de caracteristicas:", len(columnas))

# 4. ESTANDARIZAR LOS DATOS

escalador = StandardScaler()

X_esc = escalador.fit_transform(X)

X_anomalias_esc = escalador.transform(
    X_anomalias
)

# 5. APLICAR PCA CON TRES COMPONENTES

pca = PCA(n_components=3)

componentes = pca.fit_transform(X_esc)

componentes_anomalias = pca.transform(
    X_anomalias_esc
)

varianza = pca.explained_variance_ratio_

print("\nVARIANZA EXPLICADA")

print(f"PC1: {varianza[0] * 100:.2f}%")
print(f"PC2: {varianza[1] * 100:.2f}%")
print(f"PC3: {varianza[2] * 100:.2f}%")

print(
    f"Varianza acumulada PC1 y PC2: "
    f"{varianza[:2].sum() * 100:.2f}%"
)

print(
    f"Varianza acumulada PC1, PC2 y PC3: "
    f"{varianza.sum() * 100:.2f}%"
)

# 6. COLORES DE LAS CLASES

colores = {
    "negro": "black",
    "rojo": "red",
    "blanco": "royalblue"
}

# 7. GRAFICA PCA EN DOS DIMENSIONES

fig2d, ax2d = plt.subplots(figsize=(11, 8))

for clase in y.unique():

    mascara = y == clase

    ax2d.scatter(
        componentes[mascara, 0],
        componentes[mascara, 1],
        label=clase.capitalize(),
        color=colores.get(clase, "gray"),
        alpha=0.75,
        s=50
    )

# Agregar las anomalias

ax2d.scatter(
    componentes_anomalias[:, 0],
    componentes_anomalias[:, 1],
    color="orange",
    marker="X",
    edgecolors="black",
    s=140,
    label="Anomalias",
    zorder=5
)

ax2d.set_xlabel(
    f"PC1 ({varianza[0] * 100:.2f}%)"
)

ax2d.set_ylabel(
    f"PC2 ({varianza[1] * 100:.2f}%)"
)

ax2d.set_title(
    "PCA 2D - Clasificador de colores con anomalias"
)

ax2d.legend()
ax2d.grid(alpha=0.3)

fig2d.tight_layout()

fig2d.savefig(
    os.path.join(carpeta_figuras, "pca.png"),
    dpi=300
)

# 8. GRAFICA PCA EN TRES DIMENSIONES

fig3d = plt.figure(figsize=(11, 8))

ax3d = fig3d.add_subplot(
    111, projection="3d"
)

for clase in y.unique():

    mascara = y == clase

    ax3d.scatter(
        componentes[mascara, 0],
        componentes[mascara, 1],
        componentes[mascara, 2],
        label=clase.capitalize(),
        color=colores.get(clase, "gray"),
        alpha=0.75,
        s=50
    )

# Agregar anomalias en 3D

ax3d.scatter(
    componentes_anomalias[:, 0],
    componentes_anomalias[:, 1],
    componentes_anomalias[:, 2],
    color="orange",
    marker="X",
    edgecolors="black",
    s=140,
    label="Anomalias"
)

ax3d.set_xlabel(
    f"PC1 ({varianza[0] * 100:.2f}%)"
)

ax3d.set_ylabel(
    f"PC2 ({varianza[1] * 100:.2f}%)"
)

ax3d.set_zlabel(
    f"PC3 ({varianza[2] * 100:.2f}%)"
)

ax3d.set_title(
    "PCA 3D - Clasificador de colores con anomalias"
)

ax3d.legend()

fig3d.tight_layout()

fig3d.savefig(
    os.path.join(carpeta_figuras, "pca_3d.png"),
    dpi=300
)

# 9. GUARDAR COORDENADAS NORMALES

resultado_normal = pd.DataFrame({
    "ventana": ventanas,
    "etiqueta": y,
    "tipo": "normal",
    "PC1": componentes[:, 0],
    "PC2": componentes[:, 1],
    "PC3": componentes[:, 2]
})

# 10. GUARDAR COORDENADAS ANOMALAS

resultado_anomalias = pd.DataFrame({
    "ventana": (
        anomalias["ventana"]
        if "ventana" in anomalias.columns
        else range(1, len(anomalias) + 1)
    ),
    "etiqueta": "anomalia",
    "tipo": "anomalia",
    "PC1": componentes_anomalias[:, 0],
    "PC2": componentes_anomalias[:, 1],
    "PC3": componentes_anomalias[:, 2]
})

# Conservar el tipo original de anomalia

if "tipo_anomalia" in anomalias.columns:

    resultado_anomalias["tipo_anomalia"] = (
        anomalias["tipo_anomalia"]
    )

elif "etiqueta" in anomalias.columns:

    resultado_anomalias["tipo_anomalia"] = (
        anomalias["etiqueta"]
    )

# 11. UNIR COORDENADAS PARA VISUALIZACION

resultado = pd.concat(
    [resultado_normal, resultado_anomalias],
    ignore_index=True
)

resultado.to_csv(
    os.path.join(
        carpeta_figuras,
        "coordenadas_pca.csv"
    ),
    index=False
)

# 12. RESULTADOS FINALES

print("\n" + "=" * 60)
print("ARCHIVOS GENERADOS")
print("=" * 60)

print("figuras/pca.png")
print("figuras/pca_3d.png")
print("figuras/coordenadas_pca.csv")

print("\nTotal de ventanas graficadas:", len(resultado))

print("\nPROCESO PCA TERMINADO CORRECTAMENTE")

plt.show()
