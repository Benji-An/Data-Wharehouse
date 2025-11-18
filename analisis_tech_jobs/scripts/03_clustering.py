import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder, StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datos
df = pd.read_csv('../data/tech_jobs_limpio.csv')

# Eliminar filas con salario nulo
df_cluster = df.dropna(subset=['Salario_Anual_USD']).copy()

print("=" * 50)
print("ANÁLISIS DE CLUSTERING")
print("=" * 50)

# Codificar variables categóricas
le_lenguaje = LabelEncoder()
le_cargo = LabelEncoder()
le_modalidad = LabelEncoder()
le_seniority = LabelEncoder()

df_cluster['Lenguaje_enc'] = le_lenguaje.fit_transform(df_cluster['Lenguaje'])
df_cluster['Cargo_enc'] = le_cargo.fit_transform(df_cluster['Cargo'])
df_cluster['Modalidad_enc'] = le_modalidad.fit_transform(df_cluster['Modalidad'])
df_cluster['Seniority_enc'] = le_seniority.fit_transform(df_cluster['Nivel_Seniority'])

# Seleccionar features
features = df_cluster[['Lenguaje_enc', 'Cargo_enc', 'Modalidad_enc', 'Seniority_enc', 'Salario_Anual_USD']]

# Normalizar datos
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

# Encontrar número óptimo de clusters (método del codo)
inertias = []
K_range = range(2, 11)

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(features_scaled)
    inertias.append(kmeans.inertia_)

plt.figure()
plt.plot(K_range, inertias, 'bo-')
plt.xlabel('Número de Clusters')
plt.ylabel('Inercia')
plt.title('Método del Codo para K-Means')
plt.grid(True)
plt.savefig('../resultados/metodo_codo.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/metodo_codo.png")

# Aplicar K-Means con k=5 (ajusta según el gráfico)
k_optimo = 5
kmeans = KMeans(n_clusters=k_optimo, random_state=42, n_init=10)
df_cluster['Cluster'] = kmeans.fit_predict(features_scaled)

# Analizar clusters
print(f"\n📌 CARACTERÍSTICAS DE LOS {k_optimo} CLUSTERS:\n")
for i in range(k_optimo):
    cluster_data = df_cluster[df_cluster['Cluster'] == i]
    print(f"--- CLUSTER {i} ({len(cluster_data)} ofertas) ---")
    print(f"  Salario promedio: ${cluster_data['Salario_Anual_USD'].mean():,.0f}")
    print(f"  Cargo más común: {cluster_data['Cargo'].mode()[0]}")
    print(f"  Lenguaje más común: {cluster_data['Lenguaje'].mode()[0]}")
    print(f"  Modalidad más común: {cluster_data['Modalidad'].mode()[0]}")
    print(f"  Seniority más común: {cluster_data['Nivel_Seniority'].mode()[0]}")
    print()

# Guardar resultados
df_cluster.to_csv('../resultados/datos_con_clusters.csv', index=False)
print("✅ Datos con clusters guardados: resultados/datos_con_clusters.csv")

plt.show()