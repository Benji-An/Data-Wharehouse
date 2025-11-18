"""
Script 3: Clustering de Perfiles Tecnológicos
Objetivo: Identificar grupos de profesionales con características similares
Autor: Sistema ETL SkillProfiles
Fecha: 2025-11-17
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from scipy.cluster.hierarchy import dendrogram, linkage
import warnings
warnings.filterwarnings('ignore')

class ClusteringPerfiles:
    """Clase para clustering y análisis de perfiles tecnológicos"""
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.df = None
        self.X = None
        self.X_scaled = None
        self.features_clustering = []
        self.modelo_kmeans = None
        self.labels = None
        self.n_clusters_optimo = None
        self.resultados_metricas = {}
        
    def cargar_datos(self):
        """Cargar datos normalizados"""
        print("📂 Cargando datos normalizados...")
        self.df = pd.read_csv(self.input_file)
        print(f"✅ Datos cargados: {self.df.shape[0]} registros, {self.df.shape[1]} columnas")
        
    def seleccionar_features_clustering(self):
        """Seleccionar features relevantes para clustering"""
        print("\n🎯 Seleccionando features para clustering...")
        
        # Features principales para clustering
        self.features_clustering = [
            # Demográficas y experiencia
            'Edad',
            'Años_Experiencia',
            'Nivel_Educativo_Num',
            
            # Ubicación
            'Pais_Alto_Ingreso',
            
            # Tecnológicas
            'Num_Lenguajes',
            'Num_Frameworks',
            'Num_Certificaciones',
            'Versatilidad_Tech',
            
            # Especializaciones
            'Es_Fullstack',
            'Es_Rol_Data',
            'Es_Rol_Dev',
            'Es_Rol_Infra',
            
            # Económicas
            'Salario_Actual_USD',
            
            # Educación
            'Educacion_Formal',
            'Educacion_Avanzada',
            
            # Perfil
            'Ratio_Exp_Edad'
        ]
        
        # Verificar que todas las features existen
        features_disponibles = [f for f in self.features_clustering if f in self.df.columns]
        features_faltantes = [f for f in self.features_clustering if f not in self.df.columns]
        
        if features_faltantes:
            print(f"   ⚠️  Features no encontradas: {features_faltantes}")
        
        self.features_clustering = features_disponibles
        
        print(f"   ✓ Features seleccionadas: {len(self.features_clustering)}")
        for feat in self.features_clustering:
            print(f"     • {feat}")
        
        # Crear matriz de features
        self.X = self.df[self.features_clustering].copy()
        
        # Manejar valores faltantes
        self.X = self.X.fillna(self.X.median())
        
        print(f"\n   ✓ Matriz de features: {self.X.shape}")
        
    def escalar_features(self):
        """Escalar features para clustering"""
        print("\n📊 Escalando features...")
        
        scaler = StandardScaler()
        self.X_scaled = scaler.fit_transform(self.X)
        
        print(f"   ✓ Features escaladas: {self.X_scaled.shape}")
        print(f"   ✓ Media: ~0, Std: ~1")
        
    def determinar_numero_clusters_optimo(self):
        """Determinar número óptimo de clusters usando método del codo y silhouette"""
        print("\n🔍 Determinando número óptimo de clusters...")
        
        # Rango de clusters a probar
        range_clusters = range(2, 11)
        
        # Métricas
        inertias = []
        silhouette_scores = []
        davies_bouldin_scores = []
        calinski_harabasz_scores = []
        
        print("\n   Evaluando diferentes números de clusters...")
        for k in range_clusters:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(self.X_scaled)
            
            inertias.append(kmeans.inertia_)
            silhouette_scores.append(silhouette_score(self.X_scaled, labels))
            davies_bouldin_scores.append(davies_bouldin_score(self.X_scaled, labels))
            calinski_harabasz_scores.append(calinski_harabasz_score(self.X_scaled, labels))
            
            print(f"   k={k}: Silhouette={silhouette_scores[-1]:.3f}, DB={davies_bouldin_scores[-1]:.3f}")
        
        # Guardar métricas
        self.resultados_metricas = {
            'k': list(range_clusters),
            'inertia': inertias,
            'silhouette': silhouette_scores,
            'davies_bouldin': davies_bouldin_scores,
            'calinski_harabasz': calinski_harabasz_scores
        }
        
        # Determinar óptimo (mayor silhouette score)
        idx_optimo = np.argmax(silhouette_scores)
        self.n_clusters_optimo = range_clusters[idx_optimo]
        
        print(f"\n   ✓ Número óptimo de clusters: {self.n_clusters_optimo}")
        print(f"   ✓ Silhouette Score: {silhouette_scores[idx_optimo]:.3f}")
        
        # Visualizar métricas
        self._visualizar_metricas_clustering()
        
    def _visualizar_metricas_clustering(self):
        """Visualizar métricas de evaluación de clustering"""
        print("\n   📊 Generando gráficos de evaluación...")
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Evaluación de Número Óptimo de Clusters', fontsize=16, fontweight='bold')
        
        # 1. Método del Codo (Elbow Method)
        axes[0, 0].plot(self.resultados_metricas['k'], 
                       self.resultados_metricas['inertia'], 
                       'bo-', linewidth=2, markersize=8)
        axes[0, 0].set_xlabel('Número de Clusters (k)', fontsize=12)
        axes[0, 0].set_ylabel('Inercia (Within-Cluster Sum of Squares)', fontsize=12)
        axes[0, 0].set_title('Método del Codo', fontsize=14, fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].axvline(x=self.n_clusters_optimo, color='r', linestyle='--', 
                          label=f'Óptimo: k={self.n_clusters_optimo}')
        axes[0, 0].legend()
        
        # 2. Silhouette Score (mayor es mejor)
        axes[0, 1].plot(self.resultados_metricas['k'], 
                       self.resultados_metricas['silhouette'], 
                       'go-', linewidth=2, markersize=8)
        axes[0, 1].set_xlabel('Número de Clusters (k)', fontsize=12)
        axes[0, 1].set_ylabel('Silhouette Score', fontsize=12)
        axes[0, 1].set_title('Silhouette Score (↑ mejor)', fontsize=14, fontweight='bold')
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].axvline(x=self.n_clusters_optimo, color='r', linestyle='--',
                          label=f'Óptimo: k={self.n_clusters_optimo}')
        axes[0, 1].legend()
        
        # 3. Davies-Bouldin Index (menor es mejor)
        axes[1, 0].plot(self.resultados_metricas['k'], 
                       self.resultados_metricas['davies_bouldin'], 
                       'ro-', linewidth=2, markersize=8)
        axes[1, 0].set_xlabel('Número de Clusters (k)', fontsize=12)
        axes[1, 0].set_ylabel('Davies-Bouldin Index', fontsize=12)
        axes[1, 0].set_title('Davies-Bouldin Index (↓ mejor)', fontsize=14, fontweight='bold')
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].axvline(x=self.n_clusters_optimo, color='r', linestyle='--',
                          label=f'Óptimo: k={self.n_clusters_optimo}')
        axes[1, 0].legend()
        
        # 4. Calinski-Harabasz Index (mayor es mejor)
        axes[1, 1].plot(self.resultados_metricas['k'], 
                       self.resultados_metricas['calinski_harabasz'], 
                       'mo-', linewidth=2, markersize=8)
        axes[1, 1].set_xlabel('Número de Clusters (k)', fontsize=12)
        axes[1, 1].set_ylabel('Calinski-Harabasz Score', fontsize=12)
        axes[1, 1].set_title('Calinski-Harabasz Score (↑ mejor)', fontsize=14, fontweight='bold')
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].axvline(x=self.n_clusters_optimo, color='r', linestyle='--',
                          label=f'Óptimo: k={self.n_clusters_optimo}')
        axes[1, 1].legend()
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/metricas_clustering.png', dpi=300, bbox_inches='tight')
        print(f"   ✓ Gráfico guardado: ../resultados/graficos/metricas_clustering.png")
        plt.close()
        
    def aplicar_kmeans(self):
        """Aplicar K-Means con número óptimo de clusters"""
        print(f"\n🎯 Aplicando K-Means con k={self.n_clusters_optimo}...")
        
        self.modelo_kmeans = KMeans(
            n_clusters=self.n_clusters_optimo,
            random_state=42,
            n_init=20,
            max_iter=300
        )
        
        self.labels = self.modelo_kmeans.fit_predict(self.X_scaled)
        self.df['Cluster'] = self.labels
        
        # Calcular métricas finales
        silhouette = silhouette_score(self.X_scaled, self.labels)
        davies_bouldin = davies_bouldin_score(self.X_scaled, self.labels)
        calinski = calinski_harabasz_score(self.X_scaled, self.labels)
        
        print(f"\n   ✓ Clustering completado")
        print(f"   ✓ Silhouette Score: {silhouette:.3f}")
        print(f"   ✓ Davies-Bouldin Index: {davies_bouldin:.3f}")
        print(f"   ✓ Calinski-Harabasz Score: {calinski:.3f}")
        
        # Distribución de clusters
        print(f"\n   📊 Distribución de clusters:")
        cluster_counts = pd.Series(self.labels).value_counts().sort_index()
        for cluster, count in cluster_counts.items():
            pct = (count / len(self.labels)) * 100
            print(f"      Cluster {cluster}: {count} personas ({pct:.1f}%)")
        
    def visualizar_clusters_pca(self):
        """Visualizar clusters usando PCA"""
        print("\n📊 Visualizando clusters con PCA...")
        
        # Aplicar PCA para reducir a 2D
        pca = PCA(n_components=2, random_state=42)
        X_pca = pca.fit_transform(self.X_scaled)
        
        # Varianza explicada
        varianza_explicada = pca.explained_variance_ratio_
        print(f"   ✓ Varianza explicada por PC1: {varianza_explicada[0]:.2%}")
        print(f"   ✓ Varianza explicada por PC2: {varianza_explicada[1]:.2%}")
        print(f"   ✓ Varianza total explicada: {sum(varianza_explicada):.2%}")
        
        # Crear visualización
        fig, axes = plt.subplots(1, 2, figsize=(18, 7))
        fig.suptitle('Visualización de Clusters - Análisis de Componentes Principales (PCA)', 
                     fontsize=16, fontweight='bold')
        
        # Gráfico 1: Scatter plot de clusters
        scatter = axes[0].scatter(X_pca[:, 0], X_pca[:, 1], 
                                 c=self.labels, 
                                 cmap='viridis', 
                                 s=50, 
                                 alpha=0.6,
                                 edgecolors='black',
                                 linewidth=0.5)
        
        # Centroides en espacio PCA
        centroides_scaled = self.modelo_kmeans.cluster_centers_
        centroides_pca = pca.transform(centroides_scaled)
        axes[0].scatter(centroides_pca[:, 0], centroides_pca[:, 1],
                       c='red', 
                       marker='X', 
                       s=300, 
                       edgecolors='black',
                       linewidth=2,
                       label='Centroides')
        
        axes[0].set_xlabel(f'PC1 ({varianza_explicada[0]:.1%} varianza)', fontsize=12)
        axes[0].set_ylabel(f'PC2 ({varianza_explicada[1]:.1%} varianza)', fontsize=12)
        axes[0].set_title('Clusters en Espacio PCA', fontsize=14, fontweight='bold')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        # Colorbar
        cbar = plt.colorbar(scatter, ax=axes[0])
        cbar.set_label('Cluster', fontsize=12)
        
        # Gráfico 2: Densidad de clusters
        for cluster in range(self.n_clusters_optimo):
            mask = self.labels == cluster
            axes[1].scatter(X_pca[mask, 0], X_pca[mask, 1],
                          label=f'Cluster {cluster}',
                          alpha=0.6,
                          s=50,
                          edgecolors='black',
                          linewidth=0.5)
        
        axes[1].scatter(centroides_pca[:, 0], centroides_pca[:, 1],
                       c='red', 
                       marker='X', 
                       s=300, 
                       edgecolors='black',
                       linewidth=2,
                       label='Centroides')
        
        axes[1].set_xlabel(f'PC1 ({varianza_explicada[0]:.1%} varianza)', fontsize=12)
        axes[1].set_ylabel(f'PC2 ({varianza_explicada[1]:.1%} varianza)', fontsize=12)
        axes[1].set_title('Clusters Separados', fontsize=14, fontweight='bold')
        axes[1].legend(loc='best')
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/clusters_pca.png', dpi=300, bbox_inches='tight')
        print(f"   ✓ Gráfico guardado: ../resultados/graficos/clusters_pca.png")
        plt.close()
        
    def analizar_caracteristicas_clusters(self):
        """Analizar características de cada cluster"""
        print("\n🔬 Analizando características de cada cluster...")
        
        # Añadir información de clusters al dataframe
        resultados = []
        
        for cluster in range(self.n_clusters_optimo):
            mask = self.df['Cluster'] == cluster
            df_cluster = self.df[mask]
            
            # Calcular estadísticas
            stats = {
                'Cluster': cluster,
                'Tamaño': len(df_cluster),
                'Porcentaje': (len(df_cluster) / len(self.df)) * 100,
                
                # Demográficas
                'Edad_Media': df_cluster['Edad'].mean(),
                'Edad_Mediana': df_cluster['Edad'].median(),
                
                # Experiencia
                'Experiencia_Media': df_cluster['Años_Experiencia'].mean(),
                'Experiencia_Mediana': df_cluster['Años_Experiencia'].median(),
                
                # Educación
                'Nivel_Educativo_Moda': df_cluster['Nivel_Educativo'].mode()[0] if len(df_cluster) > 0 else 'N/A',
                'Pct_Educacion_Avanzada': (df_cluster['Educacion_Avanzada'].sum() / len(df_cluster)) * 100 if len(df_cluster) > 0 else 0,
                
                # Tecnologías
                'Lenguajes_Promedio': df_cluster['Num_Lenguajes'].mean(),
                'Frameworks_Promedio': df_cluster['Num_Frameworks'].mean(),
                'Certificaciones_Promedio': df_cluster['Num_Certificaciones'].mean(),
                'Versatilidad_Promedio': df_cluster['Versatilidad_Tech'].mean(),
                
                # Especialización
                'Pct_Fullstack': (df_cluster['Es_Fullstack'].sum() / len(df_cluster)) * 100 if len(df_cluster) > 0 else 0,
                'Pct_Rol_Data': (df_cluster['Es_Rol_Data'].sum() / len(df_cluster)) * 100 if len(df_cluster) > 0 else 0,
                'Pct_Rol_Dev': (df_cluster['Es_Rol_Dev'].sum() / len(df_cluster)) * 100 if len(df_cluster) > 0 else 0,
                
                # Económicas
                'Salario_Medio': df_cluster['Salario_Actual_USD'].mean(),
                'Salario_Mediano': df_cluster['Salario_Actual_USD'].median(),
                'Salario_Min': df_cluster['Salario_Actual_USD'].min(),
                'Salario_Max': df_cluster['Salario_Actual_USD'].max(),
                
                # Ubicación
                'Pais_Principal': df_cluster['País'].mode()[0] if len(df_cluster) > 0 else 'N/A',
                'Area_Principal': df_cluster['Área_Trabajo_Actual'].mode()[0] if len(df_cluster) > 0 else 'N/A',
            }
            
            resultados.append(stats)
        
        # Crear DataFrame de resultados
        df_stats = pd.DataFrame(resultados)
        
        # Guardar análisis
        df_stats.to_csv('../resultados/perfiles/caracteristicas_clusters.csv', index=False)
        print(f"   ✓ Análisis guardado: ../resultados/perfiles/caracteristicas_clusters.csv")
        
        # Mostrar resumen
        print("\n   📊 RESUMEN DE CLUSTERS:")
        print("   " + "="*75)
        
        for _, row in df_stats.iterrows():
            print(f"\n   🎯 CLUSTER {int(row['Cluster'])} ({row['Porcentaje']:.1f}% del total)")
            print(f"   {'─'*75}")
            print(f"      👥 Tamaño: {int(row['Tamaño'])} personas")
            print(f"      📊 Edad: {row['Edad_Media']:.1f} años (mediana: {row['Edad_Mediana']:.1f})")
            print(f"      💼 Experiencia: {row['Experiencia_Media']:.1f} años (mediana: {row['Experiencia_Mediana']:.1f})")
            print(f"      🎓 Educación dominante: {row['Nivel_Educativo_Moda']}")
            print(f"      ⚙️  Tecnologías: {row['Lenguajes_Promedio']:.1f} lenguajes, {row['Frameworks_Promedio']:.1f} frameworks")
            print(f"      💰 Salario: ${row['Salario_Medio']:,.0f} (mediana: ${row['Salario_Mediano']:,.0f})")
            print(f"      🌍 País principal: {row['Pais_Principal']}")
            print(f"      🔧 Área principal: {row['Area_Principal']}")
        
        return df_stats
        
    def etiquetar_clusters(self, df_stats):
        """Etiquetar clusters con nombres descriptivos"""
        print("\n🏷️ Etiquetando clusters...")
        
        etiquetas = {}
        
        for _, row in df_stats.iterrows():
            cluster_id = int(row['Cluster'])
            
            # Lógica de etiquetado basada en características
            if row['Experiencia_Media'] < 2:
                if row['Versatilidad_Promedio'] < 3:
                    etiqueta = "Junior Especializado"
                else:
                    etiqueta = "Junior Versátil"
            elif row['Experiencia_Media'] < 5:
                if row['Salario_Medio'] > df_stats['Salario_Medio'].median():
                    etiqueta = "Mid-Level Alto Potencial"
                else:
                    etiqueta = "Mid-Level en Desarrollo"
            else:
                if row['Pct_Educacion_Avanzada'] > 40:
                    etiqueta = "Senior Académico"
                elif row['Salario_Medio'] > df_stats['Salario_Medio'].quantile(0.75):
                    etiqueta = "Senior Elite"
                elif row['Pct_Rol_Data'] > 50:
                    etiqueta = "Experto en Data"
                elif row['Pct_Fullstack'] > 30:
                    etiqueta = "Experto Fullstack"
                else:
                    etiqueta = "Senior Generalista"
            
            etiquetas[cluster_id] = etiqueta
            print(f"   ✓ Cluster {cluster_id}: '{etiqueta}'")
        
        # Añadir etiquetas al dataframe
        self.df['Etiqueta_Cluster'] = self.df['Cluster'].map(etiquetas)
        
        # Guardar mapeo
        df_etiquetas = pd.DataFrame(list(etiquetas.items()), columns=['Cluster', 'Etiqueta'])
        df_etiquetas.to_csv('../resultados/perfiles/etiquetas_clusters.csv', index=False)
        print(f"   ✓ Etiquetas guardadas: ../resultados/perfiles/etiquetas_clusters.csv")
        
        return etiquetas
        
    def visualizar_perfiles_radar(self, df_stats, etiquetas):
        """Crear gráficos de radar para cada perfil"""
        print("\n📊 Generando gráficos de radar de perfiles...")
        
        # Normalizar métricas para el radar (0-1)
        metricas = ['Experiencia_Media', 'Lenguajes_Promedio', 'Frameworks_Promedio', 
                   'Certificaciones_Promedio', 'Pct_Educacion_Avanzada', 'Salario_Medio']
        
        df_radar = df_stats[['Cluster'] + metricas].copy()
        
        # Normalizar cada métrica
        for metrica in metricas:
            max_val = df_radar[metrica].max()
            if max_val > 0:
                df_radar[metrica] = df_radar[metrica] / max_val
        
        # Crear radar charts
        num_clusters = len(df_stats)
        num_vars = len(metricas)
        
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        angles += angles[:1]
        
        fig, axes = plt.subplots(2, (num_clusters + 1) // 2, 
                                figsize=(15, 10), 
                                subplot_kw=dict(projection='polar'))
        fig.suptitle('Perfiles de Clusters - Características Normalizadas', 
                     fontsize=16, fontweight='bold')
        
        axes = axes.flatten() if num_clusters > 1 else [axes]
        
        etiquetas_cortas = ['Exp', 'Lenguajes', 'Frameworks', 'Certs', 'Educ.Avanz', 'Salario']
        
        for idx, row in df_radar.iterrows():
            cluster_id = int(row['Cluster'])
            valores = row[metricas].values.tolist()
            valores += valores[:1]
            
            ax = axes[idx]
            ax.plot(angles, valores, 'o-', linewidth=2, label=etiquetas[cluster_id])
            ax.fill(angles, valores, alpha=0.25)
            ax.set_xticks(angles[:-1])
            ax.set_xticklabels(etiquetas_cortas, fontsize=10)
            ax.set_ylim(0, 1)
            ax.set_title(f'Cluster {cluster_id}: {etiquetas[cluster_id]}', 
                        fontsize=12, fontweight='bold', pad=20)
            ax.grid(True)
        
        # Ocultar ejes sobrantes si los hay
        for idx in range(len(df_radar), len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/perfiles_radar.png', dpi=300, bbox_inches='tight')
        print(f"   ✓ Gráfico guardado: ../resultados/graficos/perfiles_radar.png")
        plt.close()
        
    def visualizar_distribucion_clusters(self):
        """Visualizar distribución de características por cluster"""
        print("\n📊 Generando visualizaciones de distribución...")
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Distribución de Características por Cluster', fontsize=16, fontweight='bold')
        
        # 1. Edad por cluster
        self.df.boxplot(column='Edad', by='Etiqueta_Cluster', ax=axes[0, 0])
        axes[0, 0].set_title('Edad por Cluster')
        axes[0, 0].set_xlabel('')
        axes[0, 0].set_ylabel('Edad (años)')
        plt.sca(axes[0, 0])
        plt.xticks(rotation=45, ha='right')
        
        # 2. Experiencia por cluster
        self.df.boxplot(column='Años_Experiencia', by='Etiqueta_Cluster', ax=axes[0, 1])
        axes[0, 1].set_title('Años de Experiencia por Cluster')
        axes[0, 1].set_xlabel('')
        axes[0, 1].set_ylabel('Años')
        plt.sca(axes[0, 1])
        plt.xticks(rotation=45, ha='right')
        
        # 3. Salario por cluster
        self.df.boxplot(column='Salario_Actual_USD', by='Etiqueta_Cluster', ax=axes[0, 2])
        axes[0, 2].set_title('Salario por Cluster')
        axes[0, 2].set_xlabel('')
        axes[0, 2].set_ylabel('Salario (USD)')
        plt.sca(axes[0, 2])
        plt.xticks(rotation=45, ha='right')
        
        # 4. Versatilidad tecnológica
        self.df.boxplot(column='Versatilidad_Tech', by='Etiqueta_Cluster', ax=axes[1, 0])
        axes[1, 0].set_title('Versatilidad Tecnológica por Cluster')
        axes[1, 0].set_xlabel('')
        axes[1, 0].set_ylabel('# Tecnologías')
        plt.sca(axes[1, 0])
        plt.xticks(rotation=45, ha='right')
        
        # 5. Distribución de clusters
        cluster_counts = self.df['Etiqueta_Cluster'].value_counts()
        axes[1, 1].bar(range(len(cluster_counts)), cluster_counts.values, color='skyblue', edgecolor='black')
        axes[1, 1].set_xticks(range(len(cluster_counts)))
        axes[1, 1].set_xticklabels(cluster_counts.index, rotation=45, ha='right')
        axes[1, 1].set_title('Tamaño de Clusters')
        axes[1, 1].set_ylabel('Número de Personas')
        axes[1, 1].grid(axis='y', alpha=0.3)
        
        # 6. Educación por cluster
        edu_cluster = pd.crosstab(self.df['Etiqueta_Cluster'], self.df['Nivel_Educativo'], normalize='index') * 100
        edu_cluster.plot(kind='bar', stacked=True, ax=axes[1, 2], colormap='tab10')
        axes[1, 2].set_title('Distribución de Nivel Educativo por Cluster')
        axes[1, 2].set_xlabel('')
        axes[1, 2].set_ylabel('Porcentaje (%)')
        axes[1, 2].legend(title='Nivel Educativo', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.sca(axes[1, 2])
        plt.xticks(rotation=45, ha='right')
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/distribucion_clusters.png', dpi=300, bbox_inches='tight')
        print(f"   ✓ Gráfico guardado: ../resultados/graficos/distribucion_clusters.png")
        plt.close()
        
    def guardar_resultados(self):
        """Guardar dataset con clusters asignados"""
        print("\n💾 Guardando resultados finales...")
        
        output_file = '../resultados/perfiles/skill_profiles_con_clusters.csv'
        self.df.to_csv(output_file, index=False)
        print(f"   ✓ Dataset con clusters guardado: {output_file}")
        
        # Guardar resumen
        resumen = {
            'fecha_analisis': '2025-11-17',
            'total_registros': len(self.df),
            'numero_clusters': self.n_clusters_optimo,
            'features_utilizadas': self.features_clustering,
            'silhouette_score': silhouette_score(self.X_scaled, self.labels),
            'distribucion_clusters': self.df['Etiqueta_Cluster'].value_counts().to_dict()
        }
        
        import json
        with open('../resultados/perfiles/resumen_clustering.json', 'w', encoding='utf-8') as f:
            json.dump(resumen, f, indent=4, ensure_ascii=False)
        print(f"   ✓ Resumen guardado: ../resultados/perfiles/resumen_clustering.json")
        
    def ejecutar_clustering_completo(self):
        """Ejecutar análisis completo de clustering"""
        print("\n" + "="*80)
        print("🚀 INICIANDO ANÁLISIS DE CLUSTERING")
        print("="*80)
        
        self.cargar_datos()
        self.seleccionar_features_clustering()
        self.escalar_features()
        self.determinar_numero_clusters_optimo()
        self.aplicar_kmeans()
        self.visualizar_clusters_pca()
        df_stats = self.analizar_caracteristicas_clusters()
        etiquetas = self.etiquetar_clusters(df_stats)
        self.visualizar_perfiles_radar(df_stats, etiquetas)
        self.visualizar_distribucion_clusters()
        self.guardar_resultados()
        
        print("\n✅ CLUSTERING COMPLETADO")
        print("="*80)
        print("\n📁 Archivos generados:")
        print("   • resultados/graficos/metricas_clustering.png")
        print("   • resultados/graficos/clusters_pca.png")
        print("   • resultados/graficos/perfiles_radar.png")
        print("   • resultados/graficos/distribucion_clusters.png")
        print("   • resultados/perfiles/caracteristicas_clusters.csv")
        print("   • resultados/perfiles/etiquetas_clusters.csv")
        print("   • resultados/perfiles/skill_profiles_con_clusters.csv")
        print("   • resultados/perfiles/resumen_clustering.json")
        
        return self.df

# === EJECUCIÓN PRINCIPAL ===
if __name__ == "__main__":
    # Crear instancia del clustering
    clustering = ClusteringPerfiles('../data/skill_profiles_normalizado.csv')
    
    # Ejecutar clustering completo
    df_con_clusters = clustering.ejecutar_clustering_completo()
    
    print("\n✨ ¡Análisis de clustering completado exitosamente!")