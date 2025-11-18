# 🗺️ GUÍA VISUAL DE FLUJOS DE TRABAJO

## 🎯 FLUJO GENERAL DEL PROYECTO

```
┌─────────────────────────────────────────────────────────────────┐
│                    PROYECTO COMPLETO                             │
│          Análisis de Talento Tecnológico y Mercado TI           │
└─────────────────────────────────────────────────────────────────┘
                               │
           ┌───────────────────┼───────────────────┐
           ▼                   ▼                   ▼
    ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
    │   SKILL      │   │    TECH      │   │    TECH      │
    │  PROFILES    │   │ INVESTMENT   │   │    JOBS      │
    │              │   │              │   │              │
    │ Profesionales│   │  Inversiones │   │   Demanda    │
    └──────────────┘   └──────────────┘   └──────────────┘
           │                   │                   │
           ▼                   ▼                   ▼
      Clustering         Regresión ML         Clustering
      + Brechas          + ROI                + Asociaciones
```

---

## 📊 CARPETA 1: analisis_skill_profiles

### 🔄 Flujo de Datos

```
skill_profiles.csv (ENTRADA)
         │
         ▼
┌─────────────────────────┐
│  01_limpieza_avanzada   │
│                         │
│  • Edad: 18-70          │
│  • Salario: sin $       │
│  • Ubicación: Title Case│
│  • Tecnologías: |pipe|  │
└─────────────────────────┘
         │
         ▼
skill_profiles_limpio.csv
         │
         ▼
┌─────────────────────────┐
│ 02_normalizacion_feat   │
│                         │
│  • 89 features nuevas   │
│  • Encoding categóricas │
│  • Scaling numéricos    │
└─────────────────────────┘
         │
         ▼
skill_profiles_normalizado.csv
         │
         ▼
┌─────────────────────────┐
│  03_clustering_perfiles │
│                         │
│  • Método del codo      │
│  • K-Means (k óptimo)   │
│  • PCA visualización    │
│  • Etiquetado perfiles  │
└─────────────────────────┘
         │
         ▼
skill_profiles_con_clusters.csv
         │
         ├─────────────────────┐
         ▼                     ▼
┌─────────────────────┐  ┌─────────────────────┐
│ 04_analisis_brechas │  │  05_visualizaciones │
│                     │  │                     │
│ + tech_jobs_limpio  │  │  • Dashboard PNG    │
│                     │  │  • Mapa HTML        │
│ • Demanda vs Oferta │  │  • Dashboard HTML   │
│ • Brechas tech      │  │  • Heatmaps         │
│ • Recomendaciones   │  │  • Radar charts     │
└─────────────────────┘  └─────────────────────┘
         │                     │
         ▼                     ▼
  brechas_identificadas    10+ visualizaciones
  recomendaciones.csv      (PNG + HTML)
```

### 🎯 Script 01: Limpieza Avanzada

```
┌───────────────────────────────────────────────────────────┐
│              LimpiadorSkillProfiles                       │
├───────────────────────────────────────────────────────────┤
│                                                           │
│  cargar_datos()                                           │
│       │                                                   │
│       ▼                                                   │
│  limpiar_identificadores()  ──────────────┐              │
│       │                                    │              │
│       ▼                                    │              │
│  limpiar_edad()                            │              │
│       │  • Imputa con mediana              │              │
│       │  • Corrige outliers (18-70)        │              │
│       ▼                                    │              │
│  limpiar_ubicacion()                       │              │
│       │  • Normaliza países                │              │
│       │  • Title Case ciudades             │              │
│       ▼                                    │              │
│  limpiar_salario()                         │   LOG DE    │
│       │  • Elimina símbolos                ├─► LIMPIEZA  │
│       │  • Imputa estratificado            │              │
│       ▼                                    │              │
│  limpiar_experiencia()                     │              │
│       │  • Valida: exp ≤ edad-18           │              │
│       ▼                                    │              │
│  limpiar_nivel_educativo()                 │              │
│       │  • Mapeo estandarizado             │              │
│       ▼                                    │              │
│  limpiar_area_trabajo()                    │              │
│       │  • Normalización áreas             │              │
│       ▼                                    │              │
│  limpiar_tecnologias()                     │              │
│       │  • Split por |                     │              │
│       │  • Lowercase, deduplica            │              │
│       ▼                                    │              │
│  eliminar_duplicados()  ───────────────────┘              │
│       │                                                   │
│       ▼                                                   │
│  generar_reporte()                                        │
│       │                                                   │
│       ▼                                                   │
│  guardar_datos()                                          │
│                                                           │
└───────────────────────────────────────────────────────────┘
```

### 🎯 Script 02: Normalización Features

```
┌───────────────────────────────────────────────────────────┐
│            NormalizadorFeatures                           │
├───────────────────────────────────────────────────────────┤
│                                                           │
│  crear_features_demograficas()                            │
│       │  ✓ Rango_Edad                                     │
│       │  ✓ Generacion (Gen_Z, Millennial...)             │
│       │  ✓ Region (Latinoamerica, Europa...)             │
│       │  ✓ Pais_Alto_Ingreso (binaria)                   │
│       ▼                                                   │
│  crear_features_experiencia()                             │
│       │  ✓ Nivel_Seniority                               │
│       │  ✓ Ratio_Exp_Edad                                │
│       │  ✓ Edad_Inicio_Carrera                           │
│       │  ✓ Carrera_Temprana (binaria)                    │
│       ▼                                                   │
│  crear_features_educacion()                               │
│       │  ✓ Nivel_Educativo_Num (ordinal)                 │
│       │  ✓ Educacion_Formal (binaria)                    │
│       │  ✓ Educacion_Avanzada (binaria)                  │
│       ▼                                                   │
│  crear_features_salario()                                 │
│       │  ✓ Rango_Salario (cuartiles)                     │
│       │  ✓ Salario_Z_Score_Region                        │
│       │  ✓ Salario_Z_Score_Area                          │
│       │  ✓ Salario_Por_Exp                               │
│       │  ✓ Salario_Competitivo                           │
│       ▼                                                   │
│  extraer_features_tecnologicas()                          │
│       │  ✓ Num_Lenguajes, Num_Frameworks, Num_Certs     │
│       │  ✓ Lang_Python, Lang_Javascript... (15 cols)     │
│       │  ✓ FW_React, FW_Django... (10 cols)              │
│       │  ✓ Versatilidad_Tech                             │
│       │  ✓ Perfil_Tech (Especialista/Generalista)        │
│       │  ✓ Es_Frontend, Es_Backend, Es_Fullstack         │
│       ▼                                                   │
│  crear_features_area_trabajo()                            │
│       │  ✓ Area_Backend, Area_Frontend... (one-hot)      │
│       │  ✓ Es_Rol_Data, Es_Rol_Dev, Es_Rol_Infra        │
│       ▼                                                   │
│  codificar_variables_categoricas()                        │
│       │  • LabelEncoder                                   │
│       ▼                                                   │
│  escalar_variables_numericas()                            │
│       │  • StandardScaler (μ=0, σ=1)                     │
│       │  • MinMaxScaler (0-1)                            │
│       ▼                                                   │
│  crear_features_interaccion()                             │
│       │  ✓ Exp_X_Educacion                               │
│       │  ✓ Edad_X_Versatilidad                           │
│       │  ✓ Salario_X_Cert                                │
│       ▼                                                   │
│                                                           │
│  RESULTADO: 11 columnas → 100 columnas                   │
│                                                           │
└───────────────────────────────────────────────────────────┘
```

### 🎯 Script 03: Clustering Perfiles

```
┌─────────────────────────────────────────────────────────────┐
│              ClusteringPerfiles                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  seleccionar_features_clustering()                          │
│       │  • 16 features principales                         │
│       ▼                                                     │
│  escalar_features()                                         │
│       │  • StandardScaler                                  │
│       ▼                                                     │
│  determinar_numero_clusters_optimo()                        │
│       │                                                     │
│       ├──► K=2 ─┐                                           │
│       ├──► K=3  │                                           │
│       ├──► K=4  ├─► Calcular métricas:                     │
│       ├──► K=5  │   • Silhouette Score                     │
│       ├──► ...  │   • Davies-Bouldin                       │
│       └──► K=10─┘   • Calinski-Harabasz                    │
│                     • Inercia (Elbow)                       │
│       ▼                                                     │
│  Selecciona K óptimo (mayor Silhouette)                    │
│       │                                                     │
│       ▼                                                     │
│  aplicar_kmeans(k=óptimo)                                   │
│       │  • n_init=20                                       │
│       │  • random_state=42                                 │
│       ▼                                                     │
│  df['Cluster'] = labels                                     │
│       │                                                     │
│       ├─────────────┬──────────────┬────────────────┐      │
│       ▼             ▼              ▼                ▼      │
│  visualizar_   analizar_     etiquetar_    visualizar_    │
│  clusters_pca  caracterist   clusters      perfiles_radar │
│                                                             │
│  [PCA 2D]      [Stats por    [Nombres      [Radar         │
│  [Centroides]   cluster]      descriptivos] charts]       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
        ┌─────────────────────────────────┐
        │   PERFILES IDENTIFICADOS        │
        ├─────────────────────────────────┤
        │  • Junior Especializado         │
        │  • Mid-Level en Desarrollo      │
        │  • Senior Elite                 │
        │  • Experto en Data              │
        │  • Experto Fullstack            │
        └─────────────────────────────────┘
```

### 🎯 Script 04: Análisis Brechas

```
┌─────────────────────────────────────────────────────────────┐
│           AnalisisBrechasCompleto                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  cargar_datos()                                             │
│       │                                                     │
│       ├─► skill_profiles_con_clusters.csv (OFERTA)         │
│       └─► tech_jobs_limpio.csv (DEMANDA)                   │
│                                                             │
│       ▼                                                     │
│  analizar_demanda_tecnologias()                             │
│       │  • Extrae techs de ofertas                         │
│       │  • Cuenta frecuencia                               │
│       ▼                                                     │
│  analizar_oferta_tecnologias()                              │
│       │  • Extrae techs de profesionales                   │
│       │  • Cuenta frecuencia                               │
│       ▼                                                     │
│  identificar_brechas_tecnologicas()                         │
│       │                                                     │
│       │  Brecha = % Demanda - % Oferta                     │
│       │                                                     │
│       ├─► 🔴 CRÍTICA (>20%)                                │
│       ├─► 🟠 ALTA (>10%)                                   │
│       ├─► 🟡 MEDIA (>5%)                                   │
│       └─► 🟢 BAJA (≤5%)                                    │
│       ▼                                                     │
│  analizar_brechas_por_area()                                │
│       │  • Demanda vs Oferta por área                      │
│       ▼                                                     │
│  analizar_brechas_salariales()                              │
│       │  • Salarios ofertados vs actuales                  │
│       ▼                                                     │
│  analizar_brechas_geograficas()                             │
│       │  • Distribución por país                           │
│       ▼                                                     │
│  generar_recomendaciones_estrategicas()                     │
│       │                                                     │
│       ├─► Capacitación Tecnológica Urgente                 │
│       │   • Bootcamps                                      │
│       │   • Upskilling                                     │
│       │   • Certificaciones                                │
│       │                                                     │
│       ├─► Atracción de Talento                             │
│       │   • Reclutamiento                                  │
│       │   • Relocation                                     │
│       │   • Alianzas universidades                         │
│       │                                                     │
│       └─► Ajuste de Compensación                           │
│           • Bandas salariales                              │
│           • Bonos por skills                               │
│           • Trabajo remoto                                 │
│       ▼                                                     │
│  visualizar_brechas_completas()                             │
│       │                                                     │
│       └─► análisis_brechas_completo.png                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 💰 CARPETA 2: analisis_tech_investment

### 🔄 Flujo de Datos

```
tech_investment.csv
         │
         ▼
┌──────────────────────┐
│ 01_carga_limpieza    │
│                      │
│ • Limpia $ y símbolos│
│ • Normaliza ciudades │
│ • Valida rangos      │
└──────────────────────┘
         │
         ▼
tech_investment_limpio.csv
         │
         ▼
┌──────────────────────┐
│ 02_metricas_deriv    │
│                      │
│ • Costo/Participante │
│ • Inversión/Mes      │
│ • ROI Educativo      │
│ • Niveles (clasif)   │
└──────────────────────┘
         │
         ▼
tech_investment_metricas.csv
         │
         ├─────────────────┬────────────────────┐
         ▼                 ▼                    ▼
┌──────────────┐  ┌──────────────────┐  ┌──────────────┐
│03_analisis   │  │04_regresion_pred │  │05_visualiz   │
│  inversion   │  │                  │  │              │
│              │  │ • RandomForest   │  │ • Heatmaps   │
│ • Por área   │  │ • Participantes  │  │ • Boxplots   │
│ • Por año    │  │ • Satisfacción   │  │ • Violinplots│
│ • Por org    │  │                  │  │ • Scatters   │
└──────────────┘  └──────────────────┘  └──────────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  MODELOS (.pkl) │
                  ├─────────────────┤
                  │ rf_participantes│
                  │ rf_satisfaccion │
                  └─────────────────┘
```

### 🎯 Modelo de Regresión

```
┌─────────────────────────────────────────────────────────────┐
│         Random Forest - Predicción Participantes            │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  FEATURES (X):                                              │
│  ┌────────────────────────────────────────────┐            │
│  │ • Inversión_USD                             │            │
│  │ • Duración_Meses                            │            │
│  │ • Año                                       │            │
│  │ • Organización (LabelEncoded)               │            │
│  │ • Área_Tecnológica (LabelEncoded)           │            │
│  └────────────────────────────────────────────┘            │
│                          │                                  │
│                          ▼                                  │
│  ┌──────────────────────────────────────┐                  │
│  │   Train/Test Split (80/20)            │                  │
│  └──────────────────────────────────────┘                  │
│         │                     │                             │
│         ▼                     ▼                             │
│    TRAIN (80%)           TEST (20%)                         │
│         │                     │                             │
│         ▼                     │                             │
│  ┌───────────────┐            │                             │
│  │ Random Forest │            │                             │
│  │ n_estimators=│            │                             │
│  │    100       │            │                             │
│  │ max_depth=10 │            │                             │
│  └───────────────┘            │                             │
│         │                     │                             │
│         └──────┬──────────────┘                             │
│                ▼                                            │
│         PREDICCIONES                                        │
│                │                                            │
│                ▼                                            │
│  ┌────────────────────────────┐                            │
│  │  MÉTRICAS:                  │                            │
│  │  • R² Score                 │                            │
│  │  • MAE (Error Absoluto)     │                            │
│  │  • RMSE (Error Cuadrático)  │                            │
│  └────────────────────────────┘                            │
│                │                                            │
│                ▼                                            │
│  ┌────────────────────────────┐                            │
│  │ IMPORTANCIA DE FEATURES     │                            │
│  │ (Ranking de variables)      │                            │
│  └────────────────────────────┘                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 💼 CARPETA 3: analisis_tech_jobs

### 🔄 Flujo de Datos

```
tech_jobs.csv
         │
         ▼
┌──────────────────────┐
│ 01_cargar_datos      │
│                      │
│ • Limpia salarios    │
│ • Normaliza básicos  │
└──────────────────────┘
         │
         ▼
tech_jobs_limpio.csv
         │
         ├─────────────────┬────────────────────┐
         ▼                 ▼                    ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────────┐
│02_analisis   │  │03_clustering │  │04_asociaciones   │
│  demanda     │  │              │  │                  │
│              │  │ • K-Means    │  │ • Apriori        │
│ • Top langs  │  │ • 5 clusters │  │ • Reglas         │
│ • Top cargos │  │              │  │ • Lift>1         │
│ • Salarios   │  │              │  │                  │
│ • Modalidad  │  │              │  │                  │
└──────────────┘  └──────────────┘  └──────────────────┘
                           │                  │
                           ▼                  ▼
                  datos_con_clusters   reglas_asociacion
                        .csv                 .csv
```

### 🎯 Reglas de Asociación (Apriori)

```
┌─────────────────────────────────────────────────────────────┐
│                  Análisis de Asociaciones                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  TRANSACCIONES (cada fila de ofertas):                      │
│  ┌─────────────────────────────────────────┐               │
│  │ Oferta 1: [Lang_Python, Frame_Django,   │               │
│  │            Mod_Remoto, Sen_Senior]      │               │
│  │ Oferta 2: [Lang_Javascript, Frame_React,│               │
│  │            Mod_Hibrido, Sen_Junior]     │               │
│  │ Oferta 3: [Lang_Python, Frame_Flask,    │               │
│  │            Mod_Remoto, Sen_Mid]         │               │
│  └─────────────────────────────────────────┘               │
│                          │                                  │
│                          ▼                                  │
│  ┌─────────────────────────────────────────┐               │
│  │    TransactionEncoder                    │               │
│  │    (Formato binario)                     │               │
│  └─────────────────────────────────────────┘               │
│                          │                                  │
│                          ▼                                  │
│  ┌─────────────────────────────────────────┐               │
│  │  Apriori (min_support=0.03)             │               │
│  │  Encuentra itemsets frecuentes          │               │
│  └─────────────────────────────────────────┘               │
│                          │                                  │
│                          ▼                                  │
│  ┌─────────────────────────────────────────┐               │
│  │  Association Rules                       │               │
│  │  (min_confidence=0.5)                    │               │
│  └─────────────────────────────────────────┘               │
│                          │                                  │
│                          ▼                                  │
│  ┌─────────────────────────────────────────┐               │
│  │  REGLAS ENCONTRADAS:                     │               │
│  │                                          │               │
│  │  {Lang_Python} → {Frame_Django}         │               │
│  │  Support: 0.15                           │               │
│  │  Confidence: 0.75                        │               │
│  │  Lift: 1.8  (asociación positiva)       │               │
│  │                                          │               │
│  │  {Mod_Remoto} → {Sen_Senior}            │               │
│  │  Support: 0.12                           │               │
│  │  Confidence: 0.68                        │               │
│  │  Lift: 1.5                               │               │
│  └─────────────────────────────────────────┘               │
│                          │                                  │
│                          ▼                                  │
│  Ordenar por LIFT (descendente)                            │
│                          │                                  │
│                          ▼                                  │
│           reglas_asociacion.csv                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘

INTERPRETACIÓN:
├─► Lift > 1: Cuando aparece X, Y es más probable
├─► Lift = 1: X e Y son independientes
└─► Lift < 1: Cuando aparece X, Y es menos probable
```

---

## 📊 MÉTRICAS Y EVALUACIÓN

### Clustering (K-Means)

```
┌──────────────────────────────────────────────────────┐
│         EVALUACIÓN DE CLUSTERING                     │
├──────────────────────────────────────────────────────┤
│                                                      │
│  1️⃣  MÉTODO DEL CODO (Elbow Method)                │
│     ┌─────────────────────────────┐                │
│     │ Inercia                      │                │
│     │    ↑                         │                │
│     │ 1000│\                       │                │
│     │  800│ \                      │                │
│     │  600│  \_____                │                │
│     │  400│       \____            │                │
│     │  200│            \___        │                │
│     │    └───────────────────►    │                │
│     │      2  3  4  5  6  7  8     │                │
│     │           k clusters          │                │
│     └─────────────────────────────┘                │
│            "Codo" óptimo en k=5                     │
│                                                      │
│  2️⃣  SILHOUETTE SCORE (Mayor = Mejor)              │
│     Rango: [-1, 1]                                  │
│     • > 0.5: Buen clustering                        │
│     • 0.2-0.5: Aceptable                            │
│     • < 0.2: Débil                                  │
│                                                      │
│  3️⃣  DAVIES-BOULDIN INDEX (Menor = Mejor)          │
│     Rango: [0, ∞)                                   │
│     • < 1: Excelente separación                     │
│     • 1-2: Buena separación                         │
│     • > 2: Pobre separación                         │
│                                                      │
│  4️⃣  CALINSKI-HARABASZ (Mayor = Mejor)             │
│     • Mayor valor = clusters más densos             │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### Regresión (Random Forest)

```
┌──────────────────────────────────────────────────────┐
│         EVALUACIÓN DE REGRESIÓN                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│  1️⃣  R² SCORE (Coeficiente de Determinación)       │
│     Rango: [0, 1]                                   │
│     • > 0.9: Excelente                              │
│     • 0.7-0.9: Bueno                                │
│     • 0.5-0.7: Aceptable                            │
│     • < 0.5: Pobre                                  │
│                                                      │
│  2️⃣  MAE (Mean Absolute Error)                     │
│     Promedio de errores absolutos                   │
│     • Valor en unidades del target                  │
│     • Menor = mejor                                 │
│                                                      │
│  3️⃣  RMSE (Root Mean Squared Error)                │
│     Raíz del error cuadrático medio                 │
│     • Penaliza errores grandes                      │
│     • Menor = mejor                                 │
│                                                      │
│  EJEMPLO:                                            │
│  ┌────────────────────────────────┐                │
│  │ Target: Participantes           │                │
│  │ R²: 0.85                        │                │
│  │ MAE: 12.5 personas              │                │
│  │ RMSE: 18.3 personas             │                │
│  │                                 │                │
│  │ Interpretación:                 │                │
│  │ El modelo explica el 85% de    │                │
│  │ la varianza. Error promedio     │                │
│  │ de ±12.5 participantes          │                │
│  └────────────────────────────────┘                │
│                                                      │
└──────────────────────────────────────────────────────┘
```

---

## 🎨 EJEMPLO DE PIPELINE COMPLETO

```
┌─────────────────────────────────────────────────────────────┐
│     EJEMPLO: Pipeline de analisis_skill_profiles            │
└─────────────────────────────────────────────────────────────┘

DATOS ENTRADA:
├─ 1000 profesionales
├─ 11 columnas
└─ Datos sin limpiar

        ↓ [01_limpieza_avanzada.py]

DESPUÉS DE LIMPIEZA:
├─ 985 profesionales (15 duplicados eliminados)
├─ 11 columnas limpias
└─ 0 valores nulos

        ↓ [02_normalizacion_feactures.py]

DESPUÉS DE NORMALIZACIÓN:
├─ 985 profesionales
├─ 100 columnas (89 nuevas features)
└─ Variables escaladas y codificadas

        ↓ [03_clustering_perfiles.py]

DESPUÉS DE CLUSTERING:
├─ 985 profesionales
├─ 5 clusters identificados
├─ Perfiles etiquetados:
│   • Cluster 0: "Junior Especializado" (180 personas)
│   • Cluster 1: "Mid-Level en Desarrollo" (220 personas)
│   • Cluster 2: "Senior Elite" (150 personas)
│   • Cluster 3: "Experto en Data" (200 personas)
│   • Cluster 4: "Experto Fullstack" (235 personas)
└─ Silhouette Score: 0.68 (Bueno)

        ↓ [04_analisis_brechas.py]

BRECHAS IDENTIFICADAS:
├─ 25 brechas tecnológicas
│   • 8 CRÍTICAS (>20%)
│   • 10 ALTAS (>10%)
│   • 7 MEDIAS (>5%)
├─ Top 3 brechas:
│   1. Rust: +35% demanda vs oferta
│   2. Go: +28% demanda vs oferta
│   3. Kubernetes: +25% demanda vs oferta
└─ Recomendaciones generadas: 3 categorías

        ↓ [05_visualizaciones.py]

VISUALIZACIONES:
├─ 10 gráficos PNG generados
├─ 2 dashboards HTML interactivos
└─ 1 reporte textual completo

TIEMPO TOTAL: ~8 minutos
```

---

**Creado por:** Benji-An  
**Universidad:** Universidad Cooperativa de Colombia  
**Fecha:** Noviembre 2025
