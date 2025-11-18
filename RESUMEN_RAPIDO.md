# 🚀 RESUMEN RÁPIDO DEL PROYECTO

## 📊 Estructura General

```
proyecto_final/
├── 📁 analisis_skill_profiles/     → Análisis de PROFESIONALES
├── 📁 analisis_tech_investment/    → Análisis de INVERSIONES
└── 📁 analisis_tech_jobs/          → Análisis de DEMANDA LABORAL
```

---

## 🎯 CARPETA 1: analisis_skill_profiles

### ¿Qué hace?
Analiza perfiles de profesionales tecnológicos para identificar grupos, brechas de habilidades y oportunidades.

### Scripts (en orden):

| Script | Nombre | Función Principal |
|--------|--------|-------------------|
| 1️⃣ | `01_limpieza_avanzada.py` | Limpia datos: edad, salario, ubicación, tecnologías |
| 2️⃣ | `02_normalizacion_feactures.py` | Crea ~89 features derivadas |
| 3️⃣ | `03_clustering_perfiles.py` | K-Means para agrupar profesionales |
| 4️⃣ | `04_analisis_brechas.py` | Compara OFERTA vs DEMANDA |
| 5️⃣ | `05_visualizaciones.py` | Genera dashboards y mapas |

### Resultados clave:
- ✅ Identifica perfiles: Junior, Mid-Level, Senior, Experto Data, Fullstack
- ✅ Encuentra brechas tecnológicas (qué tecnologías faltan)
- ✅ Genera recomendaciones estratégicas
- ✅ Dashboard interactivo HTML + PNG

---

## 💰 CARPETA 2: analisis_tech_investment

### ¿Qué hace?
Analiza inversiones en programas de capacitación tecnológica y predice participación/satisfacción.

### Scripts (en orden):

| Script | Nombre | Función Principal |
|--------|--------|-------------------|
| 1️⃣ | `01_carga_limpieza.py` | Limpia inversiones, participantes, satisfacción |
| 2️⃣ | `02_metricas_derivadas.py` | Calcula ROI, costo/participante, niveles |
| 3️⃣ | `03_analisis_inversion.py` | Analiza inversión por área, año, organización |
| 4️⃣ | `04_regresion_prediccion.py` | Predice participantes y satisfacción (ML) |
| 5️⃣ | `05_visualizaciones.py` | Heatmaps, boxplots, violinplots |

### Resultados clave:
- ✅ Identifica áreas con mayor inversión
- ✅ Calcula ROI educativo
- ✅ Modelos predictivos (Random Forest)
- ✅ Evolución temporal de inversiones

---

## 💼 CARPETA 3: analisis_tech_jobs

### ¿Qué hace?
Analiza demanda laboral: lenguajes más buscados, salarios, modalidades, patrones.

### Scripts (en orden):

| Script | Nombre | Función Principal |
|--------|--------|-------------------|
| 1️⃣ | `01_cargar_datos.py` | Limpia salarios y datos básicos |
| 2️⃣ | `02_analisis_demanda.py` | Top lenguajes, cargos, salarios |
| 3️⃣ | `03_clustering.py` | Agrupa ofertas similares (K-Means) |
| 4️⃣ | `04_asociaciones.py` | Reglas de asociación (Apriori) |

### Resultados clave:
- ✅ Top 10 lenguajes más demandados
- ✅ Top 10 cargos más solicitados
- ✅ Distribución: Remoto vs Híbrido vs Presencial
- ✅ Patrones: "Si Python → entonces Django" (asociaciones)

---

## 🔑 FUNCIONES MÁS IMPORTANTES

### 📂 analisis_skill_profiles

#### Script 1: Limpieza
```python
LimpiadorSkillProfiles()
├── limpiar_edad()                 # Corrige edades 18-70
├── limpiar_salario()              # Elimina $, imputa valores
├── limpiar_ubicacion()            # Normaliza países/ciudades
└── limpiar_tecnologias()          # Normaliza listas de techs
```

#### Script 2: Features
```python
NormalizadorFeatures()
├── crear_features_demograficas()  # Rango edad, generación, región
├── crear_features_experiencia()   # Seniority, ratio exp/edad
├── crear_features_salario()       # Rangos, Z-scores, competitividad
└── extraer_features_tecnologicas() # Num lenguajes, fullstack, etc.
```

#### Script 3: Clustering
```python
ClusteringPerfiles()
├── determinar_numero_clusters_optimo()  # Método del codo
├── aplicar_kmeans()                     # Clustering
├── etiquetar_clusters()                 # Nombres descriptivos
└── visualizar_clusters_pca()            # Gráficos PCA
```

#### Script 4: Brechas
```python
AnalisisBrechasCompleto()
├── analizar_demanda_tecnologias()       # Techs demandadas
├── analizar_oferta_tecnologias()        # Techs disponibles
├── identificar_brechas_tecnologicas()   # Brecha = Demanda - Oferta
└── generar_recomendaciones_estrategicas() # Acciones
```

#### Script 5: Visualizaciones
```python
VisualizacionesAvanzadas()
├── crear_dashboard_ejecutivo()          # Dashboard PNG
├── crear_mapa_geografico()             # Mapa HTML interactivo
├── crear_dashboard_interactivo()        # Dashboard HTML
└── crear_heatmap_correlaciones()        # Matriz correlación
```

---

### 📂 analisis_tech_investment

#### Scripts principales:
```python
# Script 1: limpiar_inversion(valor)
# Script 2: Calcula ROI = (Satisfacción × Participantes) / (Inversión/10000)
# Script 4: Random Forest para predecir:
#   - Participantes (R², MAE, RMSE)
#   - Satisfacción (R², MAE)
```

---

### 📂 analisis_tech_jobs

#### Scripts principales:
```python
# Script 1: limpiar_salario(salario)
# Script 3: K-Means con features:
#   - Lenguaje, Cargo, Modalidad, Seniority, Salario
# Script 4: Apriori para reglas:
#   - Support, Confidence, Lift
```

---

## 📊 MÉTRICAS IMPORTANTES

### Clustering:
- **Silhouette Score:** [-1, 1] → Más alto = mejor
- **Davies-Bouldin:** [0, ∞) → Más bajo = mejor
- **Calinski-Harabasz:** Mayor = mejor separación

### Regresión:
- **R²:** [0, 1] → Más cercano a 1 = mejor ajuste
- **MAE:** Error absoluto medio
- **RMSE:** Raíz del error cuadrático medio

### Asociaciones:
- **Support:** Frecuencia del itemset
- **Confidence:** P(Y|X) - Probabilidad condicional
- **Lift > 1:** Asociación positiva

---

## 🎨 VISUALIZACIONES GENERADAS

### analisis_skill_profiles (10 archivos):
1. ✅ Dashboard ejecutivo (PNG)
2. ✅ Análisis tecnologías (PNG)
3. ✅ Análisis salarial (PNG)
4. ✅ Mapa geográfico (HTML interactivo)
5. ✅ Dashboard interactivo (HTML)
6. ✅ Métricas clustering (PNG)
7. ✅ Clusters PCA (PNG)
8. ✅ Perfiles radar (PNG)
9. ✅ Distribución clusters (PNG)
10. ✅ Heatmap correlaciones (PNG)
11. ✅ Análisis brechas completo (PNG)

### analisis_tech_investment (9 archivos):
1. ✅ Inversión por área
2. ✅ Evolución anual
3. ✅ Top organizaciones
4. ✅ Scatter inversión-participantes
5. ✅ Heatmap correlación
6. ✅ Boxplot satisfacción
7. ✅ Violinplot inversión
8. ✅ Scatter inversión-satisfacción
9. ✅ Predicción participantes

### analisis_tech_jobs (4 archivos):
1. ✅ Top lenguajes
2. ✅ Top cargos
3. ✅ Distribución modalidad
4. ✅ Método del codo

---

## ⚙️ CONFIGURACIÓN RÁPIDA

### Instalación:
```bash
cd analisis_skill_profiles
pip install -r requirements.txt
```

### Ejecución:
```bash
cd scripts
python 01_limpieza_avanzada.py
python 02_normalizacion_feactures.py
python 03_clustering_perfiles.py
python 04_analisis_brechas.py
python 05_visualizaciones.py
```

---

## 🔥 CONCEPTOS TÉCNICOS CLAVE

### K-Means:
- Algoritmo de clustering
- Requiere definir k (número de clusters)
- Método del codo para encontrar k óptimo

### PCA:
- Reducción de dimensionalidad
- Visualiza datos de alta dimensión en 2D/3D

### Random Forest:
- Ensemble de árboles de decisión
- Reduce overfitting
- Proporciona importancia de features

### Apriori:
- Encuentra patrones frecuentes
- Genera reglas de asociación
- Útil para market basket analysis

### Label Encoding:
- Convierte categorías a números
- Ejemplo: "Junior" → 0, "Mid" → 1, "Senior" → 2

### StandardScaler:
- Normaliza: media=0, std=1
- Importante para algoritmos de distancia

---

## 📝 NOTAS IMPORTANTES

### ⚠️ Ejecutar en orden:
Los scripts están numerados secuencialmente (01, 02, 03...) y deben ejecutarse en ese orden.

### ⚠️ Rutas relativas:
Ejecutar scripts desde la carpeta `scripts/` para que las rutas `../data/` funcionen.

### ⚠️ Dependencias entre carpetas:
- `analisis_brechas.py` necesita `tech_jobs_limpio.csv` de la carpeta `analisis_tech_jobs`

### ⏱️ Tiempo estimado:
- Limpieza: ~30 segundos
- Normalización: ~1 minuto  
- Clustering: ~2-3 minutos
- Visualizaciones: ~2 minutos

---

## 🎯 RESULTADOS FINALES

### analisis_skill_profiles:
- ✅ **5-7 perfiles** de profesionales identificados
- ✅ **Top 15 brechas** tecnológicas críticas
- ✅ **Recomendaciones estratégicas** por categoría
- ✅ **Dashboard interactivo** para exploración

### analisis_tech_investment:
- ✅ **ROI educativo** por programa
- ✅ **Modelos predictivos** (R² > 0.7)
- ✅ **Evolución temporal** de inversiones
- ✅ **Top organizaciones** inversionistas

### analisis_tech_jobs:
- ✅ **Top 10 lenguajes** más demandados
- ✅ **Patrones de asociación** (reglas)
- ✅ **Clusters de ofertas** similares
- ✅ **Distribución modalidades** (Remoto/Híbrido/Presencial)

---

## 📚 DOCUMENTACIÓN COMPLETA

Para ver todos los detalles de cada función, consulta:
- **`DOCUMENTACION_COMPLETA.md`** (archivo principal)

---

**Proyecto creado por:** Benji-An  
**Universidad:** Universidad Cooperativa de Colombia  
**Fecha:** Noviembre 2025
