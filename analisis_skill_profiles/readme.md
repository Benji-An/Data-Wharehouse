# 🚀 Análisis de Talento Tecnológico - Pipeline ETL Completo

## 📌 Descripción del Proyecto

Proyecto completo de ETL + Data Warehouse + Minería de Datos + Visualización para identificar oportunidades estratégicas en el ecosistema de talento tecnológico.

**Autor:** Benji-An  
**Fecha:** 2025-11-17

## 📁 Estructura del Proyecto

```
analisis_skill_profiles/
│
├── venv/                          # Entorno virtual
├── data/                          # Datos
│   ├── skill_profiles.csv         # Datos originales
│   ├── skill_profiles_limpio.csv  # Datos limpios
│   ├── skill_profiles_normalizado.csv  # Datos normalizados
│   └── tech_jobs.csv              # Dataset de demanda (opcional)
│
├── resultados/                    # Resultados del análisis
│   ├── graficos/                  # Visualizaciones
│   │   ├── dashboard_ejecutivo.png
│   │   ├── analisis_tecnologias.png
│   │   ├── analisis_salarial.png
│   │   ├── mapa_geografico.html
│   │   └── dashboard_interactivo.html
│   │
│   ├── perfiles/                  # Análisis de perfiles
│   │   ├── skill_profiles_con_clusters.csv
│   │   ├── caracteristicas_clusters.csv
│   │   ├── brechas_identificadas.csv
│   │   └── recomendaciones_estrategicas.csv
│   │
│   └── modelos/                   # Modelos ML
│       └── modelo_kmeans.pkl
│
└── scripts/                       # Scripts del pipeline
    ├── 01_limpieza_avanzada.py
    ├── 02_normalizacion_features.py
    ├── 03_clustering_perfiles.py
    ├── 04_analisis_brechas.py
    └── 05_visualizaciones.py
```

## 🚀 Instalación y Uso

### 1. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar scripts individuales

```bash
cd scripts

# Paso 1: Limpieza
python 01_limpieza_avanzada.py

# Paso 2: Normalización
python 02_normalizacion_features.py

# Paso 3: Clustering
python 03_clustering_perfiles.py

# Paso 4: Análisis de brechas
python 04_analisis_brechas.py

# Paso 5: Visualizaciones
python 05_visualizaciones.py
```

### 4. Ejecutar pipeline completo

```bash
python main.py
```

## 📊 Resultados del Análisis

### Perfiles Identificados
- **Junior Especializado**: Profesionales con < 2 años de experiencia
- **Mid-Level en Desarrollo**: Experiencia media, en crecimiento
- **Senior Elite**: Alto nivel técnico y salarial
- **Experto en Data**: Especialistas en ciencia de datos
- **Experto Fullstack**: Dominio completo del stack tecnológico

### Brechas Identificadas
1. **Tecnológicas**: Bajo dominio de lenguajes emergentes
2. **Certificaciones**: Baja adopción de certificaciones cloud
3. **Experiencia**: Escasez de talento senior
4. **Salariales**: Disparidad regional significativa

## 📈 Visualizaciones Generadas

- Dashboard ejecutivo con KPIs
- Análisis detallado de tecnologías
- Análisis salarial por región y área
- Mapa geográfico interactivo
- Dashboard interactivo con Plotly
- Heatmap de correlaciones

## 🎯 Próximos Pasos

1. Cruzar con Dataset A (demanda de empleos)
2. Implementar modelos predictivos
3. Crear sistema de recomendaciones
4. Automatizar pipeline con Airflow

## 👤 Autor

**Benji-An**  
Fecha: 2025-11-17

## 📄 Licencia

Este proyecto es de uso educativo y analítico.