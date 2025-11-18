# 📚 DOCUMENTACIÓN COMPLETA DEL PROYECTO
## Análisis de Talento Tecnológico y Mercado Laboral TI

**Autor:** Benji-An  
**Fecha:** Noviembre 2025  
**Universidad:** Universidad Cooperativa de Colombia

---

## 📋 TABLA DE CONTENIDOS

1. [Estructura General del Proyecto](#estructura-general)
2. [Carpeta: analisis_skill_profiles](#analisis_skill_profiles)
3. [Carpeta: analisis_tech_investment](#analisis_tech_investment)
4. [Carpeta: analisis_tech_jobs](#analisis_tech_jobs)
5. [Flujo de Ejecución](#flujo-de-ejecucion)
6. [Dependencias y Requisitos](#dependencias)

---

## 📁 ESTRUCTURA GENERAL {#estructura-general}

El proyecto consta de **3 carpetas principales**, cada una analizando un aspecto diferente del ecosistema tecnológico:

```
proyecto_final/
│
├── analisis_skill_profiles/     # Análisis de perfiles de profesionales
├── analisis_tech_investment/    # Análisis de inversiones en tecnología
└── analisis_tech_jobs/          # Análisis de demanda laboral
```

Cada carpeta sigue una estructura ETL (Extract, Transform, Load) con scripts numerados secuencialmente.

---

# 🎯 CARPETA 1: analisis_skill_profiles {#analisis_skill_profiles}

## 📖 Descripción General

Analiza **perfiles de profesionales tecnológicos** para identificar grupos con características similares, brechas de habilidades y oportunidades de capacitación.

## 📂 Estructura de Datos

### 📄 Archivos de Entrada
- **`skill_profiles.csv`**: Dataset original con perfiles de profesionales
- **`tech_jobs_limpio.csv`**: Dataset de demanda laboral (para análisis de brechas)

### 📄 Archivos de Salida
- **`skill_profiles_limpio.csv`**: Datos después de limpieza
- **`skill_profiles_normalizado.csv`**: Datos con features creadas
- **`skill_profiles_con_clusters.csv`**: Datos con clusters asignados
- **`caracteristicas_clusters.csv`**: Estadísticas de cada cluster
- **`brechas_completas_identificadas.csv`**: Brechas identificadas
- **`recomendaciones_estrategicas_completas.csv`**: Recomendaciones accionables

---

## 🔧 SCRIPTS Y FUNCIONES

### 📜 Script 1: `01_limpieza_avanzada.py`

**Objetivo:** Limpieza profunda del dataset, manejo de inconsistencias y valores atípicos.

#### Clase Principal: `LimpiadorSkillProfiles`

**Métodos:**

1. **`cargar_datos()`**
   - **Función:** Carga el archivo CSV original
   - **Input:** Ruta del archivo
   - **Output:** DataFrame cargado
   - **Log:** Cantidad de registros y columnas

2. **`limpiar_identificadores()`**
   - **Función:** Normaliza IDs de personas
   - **Acciones:** 
     - Convierte a string
     - Elimina espacios
     - Verifica unicidad

3. **`limpiar_edad()`**
   - **Función:** Corrige edades inválidas o atípicas
   - **Acciones:**
     - Convierte a numérico
     - Imputa valores faltantes con mediana
     - Corrige outliers (< 18 o > 70)
     - Ajusta a valores lógicos

4. **`limpiar_ubicacion()`**
   - **Función:** Normaliza ciudades y países
   - **Acciones:**
     - Normaliza formato (Title Case)
     - Elimina acentos
     - Mapea variantes de nombres de países
     - Ejemplo: "USA", "EEUU", "United States" → "Estados Unidos"

5. **`limpiar_salario()`**
   - **Función:** Limpia valores monetarios
   - **Acciones:**
     - Elimina símbolos ($, USD, comas)
     - Convierte a numérico
     - Identifica outliers con IQR
     - Imputa por estratos (País + Área de trabajo)
     - Imputa global si no hay datos del estrato

6. **`limpiar_experiencia()`**
   - **Función:** Valida años de experiencia
   - **Acciones:**
     - Convierte a numérico
     - Imputa con 0 (sin experiencia)
     - Valida consistencia: experiencia ≤ edad - 18

7. **`limpiar_nivel_educativo()`**
   - **Función:** Normaliza niveles educativos
   - **Mapeo:** Pregrado, Posgrado, Técnico, Tecnólogo, Autodidacta

8. **`limpiar_area_trabajo()`**
   - **Función:** Estandariza áreas de trabajo
   - **Mapeo:** Backend, Frontend, DevOps, Data_Science, BI_Analytics, Cloud, IA, Ciberseguridad

9. **`limpiar_tecnologias()`**
   - **Función:** Normaliza listas de tecnologías
   - **Acciones:**
     - Divide por separador `|`
     - Convierte a minúsculas
     - Elimina duplicados
     - Ordena alfabéticamente

10. **`eliminar_duplicados()`**
    - **Función:** Elimina registros duplicados por ID_Persona

11. **`generar_reporte()`**
    - **Función:** Genera reporte de limpieza con estadísticas

12. **`ejecutar_limpieza_completa()`**
    - **Función:** Ejecuta todo el pipeline de limpieza

---

### 📜 Script 2: `02_normalizacion_feactures.py`

**Objetivo:** Crear features derivadas y normalizar variables para machine learning.

#### Clase Principal: `NormalizadorFeatures`

**Métodos:**

1. **`crear_features_demograficas()`**
   - **Función:** Crea variables demográficas derivadas
   - **Features creadas:**
     - `Rango_Edad`: 18-25, 26-30, 31-35, 36-40, 41-45, 46+
     - `Generacion`: Gen_Z, Millennial, Gen_X, Boomer
     - `Region`: Norteamerica, Latinoamerica, Europa
     - `Pais_Alto_Ingreso`: Binaria (1/0)

2. **`crear_features_experiencia()`**
   - **Función:** Deriva métricas de experiencia
   - **Features creadas:**
     - `Nivel_Seniority`: Sin_Experiencia, Junior, Mid-Level, Senior, Expert
     - `Ratio_Exp_Edad`: Experiencia / (Edad - 18)
     - `Edad_Inicio_Carrera`: Edad - Años_Experiencia
     - `Carrera_Temprana`: Si inició ≤ 22 años

3. **`crear_features_educacion()`**
   - **Función:** Variables educativas
   - **Features creadas:**
     - `Nivel_Educativo_Num`: Ordinal (1-5)
     - `Educacion_Formal`: Binaria
     - `Educacion_Avanzada`: Si tiene Posgrado

4. **`crear_features_salario()`**
   - **Función:** Análisis salarial avanzado
   - **Features creadas:**
     - `Rango_Salario`: Bajo, Medio-Bajo, Medio-Alto, Alto (cuartiles)
     - `Salario_Z_Score_Region`: Z-score dentro de su región
     - `Salario_Z_Score_Area`: Z-score dentro de su área
     - `Salario_Por_Exp`: Salario / (Años_Exp + 1)
     - `Salario_Competitivo`: Si está sobre la mediana

5. **`extraer_features_tecnologicas()`**
   - **Función:** Analiza stack tecnológico
   - **Features creadas:**
     - `Num_Lenguajes`: Cantidad de lenguajes dominados
     - `Num_Frameworks`: Cantidad de frameworks
     - `Num_Certificaciones`: Cantidad de certificaciones
     - Columnas binarias para top 15 lenguajes (e.g., `Lang_Python`)
     - Columnas binarias para top 10 frameworks (e.g., `FW_React`)
     - Columnas binarias para certificaciones importantes
     - `Versatilidad_Tech`: Lenguajes + Frameworks
     - `Perfil_Tech`: Especialista, Balanceado, Generalista
     - `Es_Frontend`: Domina JavaScript/TypeScript
     - `Es_Backend`: Domina Python/Java/C#/Go/PHP
     - `Es_Fullstack`: Frontend + Backend

6. **`crear_features_area_trabajo()`**
   - **Función:** One-hot encoding de áreas
   - **Features creadas:**
     - Columna binaria por cada área (e.g., `Area_Backend`)
     - `Es_Rol_Data`: Si trabaja en Data Science/BI/IA
     - `Es_Rol_Dev`: Si trabaja en Backend/Frontend/DevOps
     - `Es_Rol_Infra`: Si trabaja en Cloud/DevOps/Ciberseguridad

7. **`codificar_variables_categoricas()`**
   - **Función:** Label Encoding para variables ordinales
   - **Variables codificadas:**
     - Rango_Edad, Rango_Salario, Nivel_Seniority, Generacion, Perfil_Tech

8. **`escalar_variables_numericas()`**
   - **Función:** Escalamiento de variables numéricas
   - **Técnicas aplicadas:**
     - StandardScaler: Media 0, Std 1
     - MinMaxScaler: Rango 0-1

9. **`crear_features_interaccion()`**
   - **Función:** Features de interacción entre variables
   - **Features creadas:**
     - `Exp_X_Educacion`: Experiencia × Nivel Educativo
     - `Edad_X_Versatilidad`: Edad × Versatilidad
     - `Salario_X_Cert`: Salario × Certificaciones

**Resultado Final:** ~89 features nuevas creadas desde las 11 originales.

---

### 📜 Script 3: `03_clustering_perfiles.py`

**Objetivo:** Identificar grupos de profesionales con características similares usando K-Means.

#### Clase Principal: `ClusteringPerfiles`

**Métodos:**

1. **`seleccionar_features_clustering()`**
   - **Función:** Selecciona features relevantes para clustering
   - **Features seleccionadas (16):**
     - Edad, Años_Experiencia, Nivel_Educativo_Num
     - Num_Lenguajes, Num_Frameworks, Num_Certificaciones
     - Versatilidad_Tech, Salario_Actual_USD
     - Es_Fullstack, Es_Rol_Data, Es_Rol_Dev, Es_Rol_Infra
     - Pais_Alto_Ingreso, Educacion_Formal, Educacion_Avanzada
     - Ratio_Exp_Edad

2. **`escalar_features()`**
   - **Función:** Normaliza features con StandardScaler

3. **`determinar_numero_clusters_optimo()`**
   - **Función:** Encuentra k óptimo usando múltiples métricas
   - **Métricas calculadas:**
     - Método del Codo (Elbow Method)
     - Silhouette Score (↑ mejor)
     - Davies-Bouldin Index (↓ mejor)
     - Calinski-Harabasz Score (↑ mejor)
   - **Output:** Gráficos de evaluación, k óptimo

4. **`aplicar_kmeans()`**
   - **Función:** Aplica K-Means con k óptimo
   - **Configuración:**
     - n_clusters: Determinado automáticamente
     - random_state: 42
     - n_init: 20
     - max_iter: 300

5. **`visualizar_clusters_pca()`**
   - **Función:** Visualiza clusters en 2D usando PCA
   - **Output:**
     - Scatter plot con clusters coloreados
     - Centroides marcados
     - Varianza explicada por componentes

6. **`analizar_caracteristicas_clusters()`**
   - **Función:** Calcula estadísticas de cada cluster
   - **Métricas por cluster:**
     - Tamaño y porcentaje
     - Edad media/mediana
     - Experiencia media/mediana
     - Nivel educativo modal
     - Tecnologías promedio
     - Salario medio/mediano/min/max
     - País y área principales
     - % con educación avanzada, fullstack, roles específicos

7. **`etiquetar_clusters()`**
   - **Función:** Asigna nombres descriptivos a clusters
   - **Lógica de etiquetado:**
     - Experiencia < 2 años: "Junior Especializado/Versátil"
     - 2-5 años: "Mid-Level Alto Potencial/En Desarrollo"
     - 5+ años: "Senior Elite/Académico/Experto en Data/Fullstack/Generalista"
   - **Criterios:** Experiencia, educación, salario, especialización

8. **`visualizar_perfiles_radar()`**
   - **Función:** Crea gráficos de radar por perfil
   - **Métricas visualizadas:**
     - Experiencia, Lenguajes, Frameworks
     - Certificaciones, Educación Avanzada, Salario

9. **`visualizar_distribucion_clusters()`**
   - **Función:** Múltiples gráficos de distribución
   - **Gráficos generados:**
     - Boxplots: Edad, Experiencia, Salario, Versatilidad
     - Barras: Tamaño de clusters
     - Stacked bar: Educación por cluster

---

### 📜 Script 4: `04_analisis_brechas.py`

**Objetivo:** Identificar brechas entre OFERTA (profesionales) y DEMANDA (ofertas laborales).

#### Clase Principal: `AnalisisBrechasCompleto`

**Métodos:**

1. **`analizar_demanda_tecnologias()`**
   - **Función:** Extrae tecnologías demandadas en ofertas laborales
   - **Acciones:**
     - Lee columnas de tecnologías en `tech_jobs_limpio.csv`
     - Cuenta frecuencia de cada tecnología
     - Calcula % de demanda

2. **`analizar_oferta_tecnologias()`**
   - **Función:** Extrae tecnologías disponibles en profesionales
   - **Acciones:**
     - Lee lenguajes y frameworks de profesionales
     - Cuenta frecuencia
     - Calcula % de oferta

3. **`identificar_brechas_tecnologicas()`**
   - **Función:** Compara demanda vs oferta
   - **Cálculo:** Brecha = % Demanda - % Oferta
   - **Clasificación de severidad:**
     - 🔴 **CRÍTICA:** Brecha > 20%
     - 🟠 **ALTA:** Brecha > 10%
     - 🟡 **MEDIA:** Brecha > 5%
     - 🟢 **BAJA:** Brecha ≤ 5%
   - **Output:** Top 15 tecnologías con mayor brecha

4. **`analizar_brechas_por_area()`**
   - **Función:** Compara demanda vs oferta por área de trabajo
   - **Métrica:** Cantidad de ofertas vs cantidad de profesionales

5. **`analizar_brechas_salariales()`**
   - **Función:** Compara salarios ofertados vs actuales
   - **Métricas:**
     - Diferencia de medias
     - Diferencia de medianas
     - % de brecha

6. **`analizar_brechas_geograficas()`**
   - **Función:** Compara distribución geográfica
   - **Análisis:** Demanda por país vs oferta de profesionales

7. **`generar_recomendaciones_estrategicas()`**
   - **Función:** Genera acciones basadas en brechas
   - **Categorías de recomendaciones:**
     - **Capacitación Tecnológica Urgente:**
       - Bootcamps en tecnologías críticas
       - Programas de upskilling
       - Certificaciones subsidiadas
     - **Atracción de Talento:**
       - Campañas de reclutamiento
       - Incentivos de relocation
       - Alianzas con universidades
     - **Ajuste de Compensación:**
       - Revisión de bandas salariales
       - Bonos por habilidades críticas
       - Esquemas de trabajo remoto

8. **`visualizar_brechas_completas()`**
   - **Función:** Dashboard visual de brechas
   - **Gráficos:**
     - Top 10 brechas tecnológicas (barras horizontales)
     - Brechas por tipo
     - Severidad (pie chart)
     - Comparación demanda vs oferta (barras agrupadas)

---

### 📜 Script 5: `05_visualizaciones.py`

**Objetivo:** Generar visualizaciones analíticas y dashboards interactivos.

#### Clase Principal: `VisualizacionesAvanzadas`

**Métodos:**

1. **`crear_dashboard_ejecutivo()`**
   - **Función:** Dashboard estático con KPIs y análisis
   - **Secciones:**
     - **Fila 1 - KPIs:**
       - Total profesionales
       - Experiencia promedio
       - Salario promedio
       - % con certificaciones
     - **Fila 2 - Distribuciones:**
       - Top 8 países (barras horizontales)
       - Áreas de trabajo (pie chart)
     - **Fila 3 - Perfiles:**
       - Clusters identificados
       - Nivel de seniority
     - **Fila 4 - Económico:**
       - Salario por región
       - Nivel educativo

2. **`crear_analisis_tecnologias()`**
   - **Función:** Análisis detallado de tecnologías
   - **Gráficos:**
     - Top 15 lenguajes (con % de adopción)
     - Top 15 frameworks (con % de adopción)
     - Versatilidad por perfil
     - Top 10 certificaciones

3. **`crear_analisis_salarial()`**
   - **Función:** Análisis salarial profundo
   - **Gráficos:**
     - Histograma de distribución salarial
     - Salario por área (barras agrupadas: media y mediana)
     - Scatter: Salario vs Experiencia (con línea de tendencia)
     - Boxplot: Salario por seniority

4. **`crear_mapa_geografico()`**
   - **Función:** Mapa interactivo con Plotly
   - **Tecnología:** Choropleth map
   - **Métricas mostradas:**
     - Cantidad de profesionales
     - Salario promedio
     - Experiencia promedio
     - Versatilidad promedio
   - **Output:** HTML interactivo

5. **`crear_dashboard_interactivo()`**
   - **Función:** Dashboard web interactivo con Plotly
   - **Tecnología:** Plotly Subplots
   - **6 visualizaciones:**
     - Histograma de salarios
     - Perfiles de cluster
     - Scatter: Experiencia vs Salario
     - Tecnologías por área
     - Pie chart: Nivel educativo
     - Boxplot: Versatilidad por perfil
   - **Output:** HTML interactivo

6. **`crear_heatmap_correlaciones()`**
   - **Función:** Matriz de correlaciones
   - **Variables analizadas:**
     - Edad, Experiencia, Salario
     - Lenguajes, Frameworks, Certificaciones
     - Versatilidad, Nivel Educativo
   - **Técnica:** Seaborn heatmap con máscara triangular

7. **`crear_resumen_visual_brechas()`**
   - **Función:** Resumen visual de brechas identificadas
   - **Gráficos:**
     - Brechas por tipo (barras)
     - Severidad (pie chart)

8. **`generar_reporte_visual_completo()`**
   - **Función:** Documento de texto con resumen completo
   - **Contenido:**
     - Métricas clave
     - Top países y áreas
     - Perfiles identificados
     - Lista de archivos generados

---

# 💼 CARPETA 2: analisis_tech_investment {#analisis_tech_investment}

## 📖 Descripción General

Analiza **inversiones en programas de capacitación tecnológica**, evalúa ROI educativo y predice participación y satisfacción.

## 📂 Estructura de Datos

### 📄 Archivos de Entrada
- **`tech_investment.csv`**: Dataset original de inversiones

### 📄 Archivos de Salida
- **`tech_investment_limpio.csv`**: Datos limpios
- **`tech_investment_metricas.csv`**: Con métricas derivadas
- **Modelos:** `rf_participantes.pkl`, `rf_satisfaccion.pkl`

---

## 🔧 SCRIPTS Y FUNCIONES

### 📜 Script 1: `01_carga_limpieza.py`

**Funciones principales:**

1. **`limpiar_inversion(valor)`**
   - **Función:** Limpia valores monetarios
   - **Acciones:**
     - Elimina $, USD, comas, puntos
     - Convierte a float
     - Maneja errores retornando NaN

2. **Limpieza de Ciudad:**
   - Normaliza a Title Case
   - Reemplaza `???` y vacíos con NaN

3. **Limpieza de País:**
   - Elimina espacios
   - Estandariza nombres

4. **Normalización de Área Tecnológica:**
   - Mapeo: "Inteligencia Artificial" → "IA"

5. **Imputación de Participantes:**
   - Con mediana si hay valores faltantes

6. **Validación:**
   - Identifica inversiones < $10,000 (posibles errores)
   - Valida satisfacción en rango [1-5]

7. **Creación de Features:**
   - `Costo_Por_Participante`: Inversión / Participantes

---

### 📜 Script 2: `02_metricas_derivadas.py`

**Métricas calculadas:**

1. **`Costo_Por_Participante`**
   - Fórmula: Inversión_USD / Participantes

2. **`Inversión_Por_Mes`**
   - Fórmula: Inversión_USD / Duración_Meses

3. **`Participantes_Por_Mes`**
   - Fórmula: Participantes / Duración_Meses

4. **`ROI_Educativo`**
   - Fórmula: (Satisfacción × Participantes) / (Inversión / 10000)
   - **Interpretación:** Mayor ROI = mejor relación costo-beneficio

5. **`Nivel_Inversión`**
   - **Función:** `clasificar_inversion(monto)`
   - **Categorías:**
     - Baja: < $50,000
     - Media: $50,000 - $100,000
     - Alta: > $100,000

6. **`Nivel_Satisfacción`**
   - **Función:** `clasificar_satisfaccion(score)`
   - **Categorías:**
     - Baja: < 3.5
     - Media: 3.5 - 4.2
     - Alta: > 4.2

**Análisis incluido:**
- Top 5 programas con mejor ROI
- Distribución por nivel de inversión y satisfacción

---

### 📜 Script 3: `03_analisis_inversion.py`

**Análisis realizados:**

1. **Inversión Total por Área Tecnológica**
   - Agregación: sum(Inversión), sum(Participantes), count(Programas)
   - Calcula: Costo promedio por participante
   - **Gráfico:** Barras horizontales de inversión por área

2. **Evolución de Participación por Año**
   - Agregación temporal
   - **Gráfico:** Doble eje Y
     - Eje izquierdo: Total participantes
     - Eje derecho: Inversión total

3. **Top 10 Organizaciones por Inversión**
   - Ranking de organizaciones
   - **Gráfico:** Barras horizontales

4. **Relación Inversión vs Participantes**
   - **Gráfico:** Scatter plot
   - **Interpretación:** Identifica eficiencia de programas

---

### 📜 Script 4: `04_regresion_prediccion.py`

**Modelos de Machine Learning:**

#### **MODELO 1: Predicción de Participantes**

**Features (X):**
- Inversión_USD
- Duración_Meses
- Año
- Organización (codificada)
- Área_Tecnológica (codificada)

**Target (y):** Participantes

**Algoritmos:**
1. **Regresión Lineal:**
   - Modelo baseline simple

2. **Random Forest Regressor:**
   - n_estimators: 100
   - max_depth: 10
   - random_state: 42

**Métricas evaluadas:**
- R² (Coeficiente de determinación)
- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)

**Análisis adicional:**
- Importancia de features (Random Forest)
- Gráficos de predicciones vs valores reales

#### **MODELO 2: Predicción de Satisfacción**

**Features (X):**
- Inversión_USD
- Participantes
- Duración_Meses
- Año
- Organización (codificada)
- Área_Tecnológica (codificada)

**Target (y):** Satisfacción_Promedio

**Configuración:** Igual que Modelo 1

**Output:** Modelos guardados en formato pickle (.pkl)

---

### 📜 Script 5: `05_visualizaciones.py`

**Visualizaciones generadas:**

1. **Heatmap de Correlación**
   - **Variables:** Inversión, Participantes, Duración, Satisfacción, Costo/Participante, ROI
   - **Técnica:** Seaborn heatmap con anotaciones
   - **Colormap:** coolwarm (centrado en 0)

2. **Boxplot: Satisfacción por Área**
   - Compara distribución de satisfacción entre áreas tecnológicas

3. **Violinplot: Inversión por Organización (Top 5)**
   - Muestra distribución completa de inversiones
   - Filtra top 5 organizaciones con más programas

4. **Scatterplot con Tendencia**
   - **X:** Inversión_USD
   - **Y:** Satisfacción_Promedio
   - **Línea:** Regresión lineal
   - **Interpretación:** ¿Mayor inversión = mayor satisfacción?

---

# 💻 CARPETA 3: analisis_tech_jobs {#analisis_tech_jobs}

## 📖 Descripción General

Analiza la **demanda laboral en tecnología**: lenguajes más buscados, salarios, modalidades y patrones de contratación.

## 📂 Estructura de Datos

### 📄 Archivos de Entrada
- **`tech_jobs.csv`**: Dataset original de ofertas laborales

### 📄 Archivos de Salida
- **`tech_jobs_limpio.csv`**: Datos limpios
- **`datos_con_clusters.csv`**: Ofertas con clusters asignados
- **`reglas_asociacion.csv`**: Reglas de asociación encontradas

---

## 🔧 SCRIPTS Y FUNCIONES

### 📜 Script 1: `01_cargar_datos.py`

**Funciones:**

1. **`limpiar_salario(salario)`**
   - **Función:** Limpia salarios en el dataset
   - **Acciones:**
     - Elimina $, USD, US$, comas, puntos, espacios
     - Convierte a float
     - Maneja errores retornando NaN

2. **Limpieza de Ciudad:**
   - Normaliza a Title Case
   - Elimina valores inválidos

3. **Análisis de valores nulos:**
   - Reporte por columna

**Output:** Dataset limpio guardado

---

### 📜 Script 2: `02_analisis_demanda.py`

**Análisis realizados:**

1. **Top 10 Lenguajes Más Demandados**
   - Conteo de frecuencia en ofertas
   - **Gráfico:** Barras horizontales
   - **Color:** steelblue

2. **Top 10 Cargos Más Solicitados**
   - Frecuencia de cargos
   - **Gráfico:** Barras horizontales
   - **Color:** coral

3. **Salario Promedio por Cargo**
   - Agregación: mean(Salario) group by Cargo
   - Top 10 mejor pagados

4. **Distribución por Modalidad de Trabajo**
   - Categorías: Remoto, Híbrido, Presencial
   - **Gráfico:** Pie chart con porcentajes

---

### 📜 Script 3: `03_clustering.py`

**Objetivo:** Agrupar ofertas laborales similares.

**Proceso:**

1. **Codificación de variables categóricas:**
   - LabelEncoder para:
     - Lenguaje
     - Cargo
     - Modalidad
     - Nivel_Seniority

2. **Selección de features:**
   - Lenguaje_enc
   - Cargo_enc
   - Modalidad_enc
   - Seniority_enc
   - Salario_Anual_USD

3. **Normalización:**
   - StandardScaler aplicado a todas las features

4. **Determinación de k óptimo:**
   - **Método del Codo (Elbow Method)**
   - Rango evaluado: k = 2 a 10
   - **Gráfico:** Inercia vs Número de Clusters

5. **Aplicación de K-Means:**
   - k sugerido: 5 (ajustable según gráfico)
   - random_state: 42
   - n_init: 10

6. **Análisis de clusters:**
   - Por cada cluster:
     - Salario promedio
     - Cargo más común
     - Lenguaje más común
     - Modalidad más común
     - Seniority más común

**Output:**
- CSV con cluster asignado a cada oferta
- Gráfico del método del codo

---

### 📜 Script 4: `04_asociaciones.py`

**Objetivo:** Encontrar patrones de asociación entre características de ofertas.

**Algoritmo:** Apriori + Association Rules

**Proceso:**

1. **Creación de transacciones:**
   - Cada oferta es una "canasta"
   - Items en la canasta:
     - `Lang_` + nombre del lenguaje
     - `Frame_` + nombre del framework
     - `Mod_` + modalidad
     - `Sen_` + nivel de seniority

2. **Codificación:**
   - TransactionEncoder para formato binario

3. **Apriori:**
   - min_support: 0.03 (3%)
   - **Output:** Combinaciones frecuentes de items

4. **Generación de reglas:**
   - metric: "confidence"
   - min_threshold: 0.5 (50%)

5. **Métricas de reglas:**
   - **Support:** Frecuencia del itemset
   - **Confidence:** P(Y|X) - Si aparece X, probabilidad de Y
   - **Lift:** Qué tan más probable es Y cuando aparece X
     - Lift > 1: Asociación positiva
     - Lift = 1: Independientes
     - Lift < 1: Asociación negativa

**Ejemplo de regla:**
```
Si Lenguaje = Python Y Modalidad = Remoto
→ Entonces Framework = Django
[Confidence: 0.75, Lift: 1.8]
```

**Output:**
- CSV con top reglas ordenadas por lift

---

# ▶️ FLUJO DE EJECUCIÓN {#flujo-de-ejecucion}

## 🎯 Orden recomendado de ejecución:

### Para analisis_skill_profiles:
```bash
cd analisis_skill_profiles/scripts
python 01_limpieza_avanzada.py
python 02_normalizacion_feactures.py
python 03_clustering_perfiles.py
python 04_analisis_brechas.py
python 05_visualizaciones.py
```

### Para analisis_tech_investment:
```bash
cd analisis_tech_investment/scripts
python 01_carga_limpieza.py
python 02_metricas_derivadas.py
python 03_analisis_inversion.py
python 04_regresion_prediccion.py
python 05_visualizaciones.py
```

### Para analisis_tech_jobs:
```bash
cd analisis_tech_jobs/scripts
python 01_cargar_datos.py
python 02_analisis_demanda.py
python 03_clustering.py
python 04_asociaciones.py
```

---

# 📦 DEPENDENCIAS Y REQUISITOS {#dependencias}

## Librerías necesarias:

### Para todos los proyectos:
```txt
pandas>=1.5.0
numpy>=1.23.0
matplotlib>=3.6.0
seaborn>=0.12.0
```

### Para analisis_skill_profiles:
```txt
scikit-learn>=1.2.0
plotly>=5.11.0
unidecode>=1.3.6
```

### Para analisis_tech_investment:
```txt
scikit-learn>=1.2.0
```

### Para analisis_tech_jobs:
```txt
scikit-learn>=1.2.0
mlxtend>=0.21.0
```

## Instalación:

```bash
# En cada carpeta
pip install -r requirements.txt
```

---

# 📊 RESULTADOS Y OUTPUTS

## Archivos generados por carpeta:

### analisis_skill_profiles/resultados/:
```
graficos/
  ├── dashboard_ejecutivo.png           # Dashboard con KPIs
  ├── analisis_tecnologias.png          # Top tecnologías
  ├── analisis_salarial.png             # Análisis salarial
  ├── mapa_geografico.html              # Mapa interactivo
  ├── dashboard_interactivo.html        # Dashboard web
  ├── metricas_clustering.png           # Evaluación de k
  ├── clusters_pca.png                  # Visualización PCA
  ├── perfiles_radar.png                # Radar charts
  ├── distribucion_clusters.png         # Distribuciones
  ├── heatmap_correlaciones.png         # Correlaciones
  ├── analisis_brechas_completo.png     # Brechas OFERTA-DEMANDA
  └── reporte_visual_completo.txt       # Resumen textual

perfiles/
  ├── skill_profiles_con_clusters.csv   # Dataset con clusters
  ├── caracteristicas_clusters.csv      # Estadísticas por cluster
  ├── etiquetas_clusters.csv            # Nombres de perfiles
  ├── resumen_clustering.json           # Resumen JSON
  ├── brechas_completas_identificadas.csv
  ├── recomendaciones_estrategicas_completas.csv
  └── reporte_brechas_completo.txt

modelos/
  └── modelo_kmeans.pkl                 # Modelo K-Means serializado
```

### analisis_tech_investment/resultados/:
```
graficos/
  ├── inversion_por_area.png
  ├── evolucion_anual.png
  ├── top_organizaciones.png
  ├── scatter_inversion_participantes.png
  ├── heatmap_correlacion.png
  ├── boxplot_satisfaccion.png
  ├── violin_inversion_org.png
  ├── scatter_inversion_satisfaccion.png
  └── prediccion_participantes.png

modelos/
  ├── rf_participantes.pkl
  └── rf_satisfaccion.pkl
```

### analisis_tech_jobs/resultados/:
```
├── top_lenguajes.png
├── top_cargos.png
├── modalidad_distribucion.png
├── metodo_codo.png
├── datos_con_clusters.csv
└── reglas_asociacion.csv
```

---

# 🎓 CONCEPTOS CLAVE

## Machine Learning:

### **K-Means Clustering**
- Algoritmo de clustering particional
- Busca k centroides que minimizan la distancia intra-cluster
- Requiere especificar k de antemano
- Sensible a inicialización (por eso n_init=20)

### **PCA (Principal Component Analysis)**
- Reducción de dimensionalidad
- Proyecta datos a componentes principales
- Útil para visualizar datos de alta dimensión

### **Random Forest Regressor**
- Ensemble de árboles de decisión
- Reduce overfitting vs un solo árbol
- Proporciona importancia de features

### **Reglas de Asociación (Apriori)**
- Encuentra patrones frecuentes en transacciones
- Útil para market basket analysis
- Métricas: Support, Confidence, Lift

## Métricas de Clustering:

### **Silhouette Score**
- Rango: [-1, 1]
- Mide qué tan similar es un objeto a su cluster vs otros clusters
- Valor alto = buen clustering

### **Davies-Bouldin Index**
- Rango: [0, ∞)
- Promedio de similitud entre cada cluster y su más similar
- Valor bajo = mejor separación

### **Calinski-Harabasz Score**
- Ratio de dispersión entre-clusters vs intra-cluster
- Valor alto = clusters densos y bien separados

---

# 👨‍💻 AUTOR Y CONTACTO

**Nombre:** Benji-An  
**Institución:** Universidad Cooperativa de Colombia  
**Fecha:** Noviembre 2025  
**Proyecto:** Análisis de Talento Tecnológico y Mercado Laboral TI

---

# 📝 NOTAS FINALES

## Consideraciones importantes:

1. **Orden de ejecución:** Los scripts están numerados secuencialmente y deben ejecutarse en orden.

2. **Rutas relativas:** Los scripts usan rutas relativas (`../data/`, `../resultados/`), asegúrate de ejecutarlos desde la carpeta `scripts/`.

3. **Archivos requeridos:** Cada script espera que el anterior haya generado sus outputs.

4. **Memoria:** El clustering puede requerir bastante RAM si el dataset es muy grande.

5. **Tiempo de ejecución:**
   - Limpieza: ~30 segundos
   - Normalización: ~1 minuto
   - Clustering: ~2-3 minutos
   - Visualizaciones: ~2 minutos

## Posibles mejoras futuras:

- [ ] Automatizar pipeline completo con Airflow
- [ ] Implementar cross-validation en modelos de regresión
- [ ] Agregar más algoritmos de clustering (DBSCAN, Hierarchical)
- [ ] Dashboard interactivo en tiempo real con Streamlit
- [ ] API REST para predicciones

---

**Fin de la documentación** 📚
