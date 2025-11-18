"""
Script 5: Visualizaciones Analíticas Avanzadas
Objetivo: Crear dashboard interactivo y visualizaciones ejecutivas
Autor: Sistema ETL SkillProfiles
Fecha: 2025-11-17
Usuario: Benji-An
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

class VisualizacionesAvanzadas:
    """Clase para generar visualizaciones analíticas avanzadas"""
    
    def __init__(self, file_data, file_brechas=None):
        self.file_data = file_data
        self.file_brechas = file_brechas
        self.df = None
        self.df_brechas = None
        
    def cargar_datos(self):
        """Cargar datos procesados"""
        print("📂 Cargando datos para visualización...")
        self.df = pd.read_csv(self.file_data)
        print(f"✅ Datos cargados: {len(self.df)} registros")
        
        if self.file_brechas:
            try:
                self.df_brechas = pd.read_csv(self.file_brechas)
                print(f"✅ Brechas cargadas: {len(self.df_brechas)} brechas identificadas")
            except FileNotFoundError:
                print("⚠️  Archivo de brechas no encontrado")
                self.df_brechas = None
    
    def crear_dashboard_ejecutivo(self):
        """Crear dashboard ejecutivo con métricas clave"""
        print("\n📊 Creando dashboard ejecutivo...")
        
        fig = plt.figure(figsize=(20, 14))
        gs = fig.add_gridspec(4, 4, hspace=0.4, wspace=0.4)
        
        # Título principal
        fig.suptitle('Dashboard Ejecutivo - Análisis de Talento Tecnológico', 
                     fontsize=20, fontweight='bold', y=0.98)
        
        # === FILA 1: KPIs PRINCIPALES ===
        
        # KPI 1: Total Profesionales
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.text(0.5, 0.6, f"{len(self.df):,}", 
                ha='center', va='center', fontsize=40, fontweight='bold', color='#2E86AB')
        ax1.text(0.5, 0.3, "Total Profesionales", 
                ha='center', va='center', fontsize=14, color='#555')
        ax1.axis('off')
        ax1.set_facecolor('#f0f0f0')
        
        # KPI 2: Experiencia Promedio
        ax2 = fig.add_subplot(gs[0, 1])
        exp_promedio = self.df['Años_Experiencia'].mean()
        ax2.text(0.5, 0.6, f"{exp_promedio:.1f}", 
                ha='center', va='center', fontsize=40, fontweight='bold', color='#A23B72')
        ax2.text(0.5, 0.3, "Años Experiencia Promedio", 
                ha='center', va='center', fontsize=14, color='#555')
        ax2.axis('off')
        ax2.set_facecolor('#f0f0f0')
        
        # KPI 3: Salario Promedio
        ax3 = fig.add_subplot(gs[0, 2])
        salario_promedio = self.df['Salario_Actual_USD'].mean()
        ax3.text(0.5, 0.6, f"${salario_promedio/1000:.0f}K", 
                ha='center', va='center', fontsize=40, fontweight='bold', color='#F18F01')
        ax3.text(0.5, 0.3, "Salario Promedio (USD)", 
                ha='center', va='center', fontsize=14, color='#555')
        ax3.axis('off')
        ax3.set_facecolor('#f0f0f0')
        
        # KPI 4: % Con Certificaciones
        ax4 = fig.add_subplot(gs[0, 3])
        pct_cert = (self.df['Tiene_Certificacion'].sum() / len(self.df)) * 100
        ax4.text(0.5, 0.6, f"{pct_cert:.0f}%", 
                ha='center', va='center', fontsize=40, fontweight='bold', color='#06A77D')
        ax4.text(0.5, 0.3, "Con Certificaciones", 
                ha='center', va='center', fontsize=14, color='#555')
        ax4.axis('off')
        ax4.set_facecolor('#f0f0f0')
        
        # === FILA 2: DISTRIBUCIONES ===
        
        # Distribución por país (Top 8)
        ax5 = fig.add_subplot(gs[1, :2])
        top_paises = self.df['País'].value_counts().head(8)
        colors_paises = plt.cm.Set3(range(len(top_paises)))
        ax5.barh(range(len(top_paises)), top_paises.values, color=colors_paises, edgecolor='black')
        ax5.set_yticks(range(len(top_paises)))
        ax5.set_yticklabels(top_paises.index, fontsize=11)
        ax5.set_xlabel('Número de Profesionales', fontsize=11, fontweight='bold')
        ax5.set_title('Top 8 Países con Más Talento', fontsize=13, fontweight='bold')
        ax5.grid(axis='x', alpha=0.3)
        # Añadir valores en las barras
        for i, v in enumerate(top_paises.values):
            ax5.text(v + 10, i, str(v), va='center', fontsize=10, fontweight='bold')
        
        # Distribución por área de trabajo
        ax6 = fig.add_subplot(gs[1, 2:])
        area_counts = self.df['Área_Trabajo_Actual'].value_counts()
        colors_areas = plt.cm.Pastel1(range(len(area_counts)))
        wedges, texts, autotexts = ax6.pie(area_counts.values, labels=area_counts.index, 
                                            autopct='%1.1f%%', colors=colors_areas,
                                            startangle=90, textprops={'fontsize': 10})
        ax6.set_title('Distribución por Área de Trabajo', fontsize=13, fontweight='bold')
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        # === FILA 3: ANÁLISIS DE PERFILES ===
        
        # Perfiles de cluster
        ax7 = fig.add_subplot(gs[2, :2])
        cluster_counts = self.df['Etiqueta_Cluster'].value_counts()
        colors_clusters = plt.cm.tab20(range(len(cluster_counts)))
        bars = ax7.bar(range(len(cluster_counts)), cluster_counts.values, 
                      color=colors_clusters, edgecolor='black', alpha=0.8)
        ax7.set_xticks(range(len(cluster_counts)))
        ax7.set_xticklabels(cluster_counts.index, rotation=45, ha='right', fontsize=9)
        ax7.set_ylabel('Número de Profesionales', fontsize=11, fontweight='bold')
        ax7.set_title('Distribución de Perfiles Identificados', fontsize=13, fontweight='bold')
        ax7.grid(axis='y', alpha=0.3)
        # Añadir valores en las barras
        for bar in bars:
            height = bar.get_height()
            ax7.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # Nivel de seniority
        ax8 = fig.add_subplot(gs[2, 2:])
        seniority_order = ['Sin_Experiencia', 'Junior', 'Mid-Level', 'Senior', 'Expert']
        seniority_counts = self.df['Nivel_Seniority'].value_counts()
        seniority_sorted = [seniority_counts.get(s, 0) for s in seniority_order]
        colors_seniority = ['#ff6b6b', '#feca57', '#48dbfb', '#1dd1a1', '#5f27cd']
        ax8.bar(range(len(seniority_order)), seniority_sorted, 
               color=colors_seniority, edgecolor='black', alpha=0.8)
        ax8.set_xticks(range(len(seniority_order)))
        ax8.set_xticklabels(seniority_order, rotation=45, ha='right', fontsize=10)
        ax8.set_ylabel('Número de Profesionales', fontsize=11, fontweight='bold')
        ax8.set_title('Distribución por Nivel de Seniority', fontsize=13, fontweight='bold')
        ax8.grid(axis='y', alpha=0.3)
        
        # === FILA 4: ANÁLISIS ECONÓMICO Y EDUCATIVO ===
        
        # Salario por región
        ax9 = fig.add_subplot(gs[3, :2])
        salario_region = self.df.groupby('Region')['Salario_Actual_USD'].mean().sort_values()
        colors_region = ['#e74c3c', '#3498db', '#2ecc71']
        ax9.barh(range(len(salario_region)), salario_region.values, 
                color=colors_region[:len(salario_region)], edgecolor='black', alpha=0.8)
        ax9.set_yticks(range(len(salario_region)))
        ax9.set_yticklabels(salario_region.index, fontsize=11)
        ax9.set_xlabel('Salario Promedio (USD)', fontsize=11, fontweight='bold')
        ax9.set_title('Salario Promedio por Región', fontsize=13, fontweight='bold')
        ax9.grid(axis='x', alpha=0.3)
        # Añadir valores
        for i, v in enumerate(salario_region.values):
            ax9.text(v + 1000, i, f'${v:,.0f}', va='center', fontsize=10, fontweight='bold')
        
        # Nivel educativo
        ax10 = fig.add_subplot(gs[3, 2:])
        edu_counts = self.df['Nivel_Educativo'].value_counts()
        colors_edu = plt.cm.Set2(range(len(edu_counts)))
        wedges, texts, autotexts = ax10.pie(edu_counts.values, labels=edu_counts.index,
                                             autopct='%1.1f%%', colors=colors_edu,
                                             startangle=90, textprops={'fontsize': 10})
        ax10.set_title('Distribución de Nivel Educativo', fontsize=13, fontweight='bold')
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        plt.savefig('../resultados/graficos/dashboard_ejecutivo.png', dpi=300, bbox_inches='tight')
        print("   ✓ Dashboard guardado: ../resultados/graficos/dashboard_ejecutivo.png")
        plt.close()
    
    def crear_analisis_tecnologias(self):
        """Crear visualización detallada de tecnologías"""
        print("\n⚙️ Creando análisis de tecnologías...")
        
        fig, axes = plt.subplots(2, 2, figsize=(18, 14))
        fig.suptitle('Análisis Detallado de Tecnologías', fontsize=18, fontweight='bold')
        
        # 1. Top lenguajes
        all_languages = []
        for langs in self.df['Lenguajes_Dominio'].dropna():
            if langs:
                all_languages.extend([l.strip() for l in langs.split('|')])
        
        lang_counts = Counter(all_languages).most_common(15)
        langs = [l[0].title() for l in lang_counts]
        counts = [l[1] for l in lang_counts]
        
        colors_lang = plt.cm.viridis(np.linspace(0, 1, len(langs)))
        axes[0, 0].barh(range(len(langs)), counts, color=colors_lang, edgecolor='black')
        axes[0, 0].set_yticks(range(len(langs)))
        axes[0, 0].set_yticklabels(langs, fontsize=11)
        axes[0, 0].set_xlabel('Número de Profesionales', fontsize=12, fontweight='bold')
        axes[0, 0].set_title('Top 15 Lenguajes de Programación', fontsize=14, fontweight='bold')
        axes[0, 0].invert_yaxis()
        axes[0, 0].grid(axis='x', alpha=0.3)
        
        # Añadir porcentajes
        total_profs = len(self.df)
        for i, (lang, count) in enumerate(zip(langs, counts)):
            pct = (count / total_profs) * 100
            axes[0, 0].text(count + 5, i, f'{pct:.1f}%', va='center', fontsize=9)
        
        # 2. Top frameworks
        all_frameworks = []
        for fws in self.df['Frameworks_Dominio'].dropna():
            if fws:
                all_frameworks.extend([f.strip() for f in fws.split('|')])
        
        fw_counts = Counter(all_frameworks).most_common(15)
        fws = [f[0].title() for f in fw_counts]
        fw_values = [f[1] for f in fw_counts]
        
        colors_fw = plt.cm.plasma(np.linspace(0, 1, len(fws)))
        axes[0, 1].barh(range(len(fws)), fw_values, color=colors_fw, edgecolor='black')
        axes[0, 1].set_yticks(range(len(fws)))
        axes[0, 1].set_yticklabels(fws, fontsize=11)
        axes[0, 1].set_xlabel('Número de Profesionales', fontsize=12, fontweight='bold')
        axes[0, 1].set_title('Top 15 Frameworks', fontsize=14, fontweight='bold')
        axes[0, 1].invert_yaxis()
        axes[0, 1].grid(axis='x', alpha=0.3)
        
        # Añadir porcentajes
        for i, (fw, count) in enumerate(zip(fws, fw_values)):
            pct = (count / total_profs) * 100
            axes[0, 1].text(count + 5, i, f'{pct:.1f}%', va='center', fontsize=9)
        
        # 3. Versatilidad tecnológica por perfil
        versatilidad_perfil = self.df.groupby('Etiqueta_Cluster')['Versatilidad_Tech'].mean().sort_values(ascending=False)
        
        colors_vers = plt.cm.coolwarm(np.linspace(0, 1, len(versatilidad_perfil)))
        axes[1, 0].bar(range(len(versatilidad_perfil)), versatilidad_perfil.values,
                      color=colors_vers, edgecolor='black', alpha=0.8)
        axes[1, 0].set_xticks(range(len(versatilidad_perfil)))
        axes[1, 0].set_xticklabels(versatilidad_perfil.index, rotation=45, ha='right', fontsize=9)
        axes[1, 0].set_ylabel('Versatilidad Promedio', fontsize=12, fontweight='bold')
        axes[1, 0].set_title('Versatilidad Tecnológica por Perfil', fontsize=14, fontweight='bold')
        axes[1, 0].grid(axis='y', alpha=0.3)
        
        # Añadir valores
        for i, v in enumerate(versatilidad_perfil.values):
            axes[1, 0].text(i, v + 0.1, f'{v:.1f}', ha='center', fontsize=9, fontweight='bold')
        
        # 4. Certificaciones más comunes
        all_certs = []
        for certs in self.df['Certificaciones'].dropna():
            if certs:
                all_certs.extend([c.strip() for c in certs.split('|')])
        
        cert_counts = Counter(all_certs).most_common(10)
        certs = [c[0].title() for c in cert_counts]
        cert_values = [c[1] for c in cert_counts]
        
        colors_cert = plt.cm.Spectral(np.linspace(0, 1, len(certs)))
        axes[1, 1].barh(range(len(certs)), cert_values, color=colors_cert, edgecolor='black')
        axes[1, 1].set_yticks(range(len(certs)))
        axes[1, 1].set_yticklabels(certs, fontsize=10)
        axes[1, 1].set_xlabel('Número de Profesionales', fontsize=12, fontweight='bold')
        axes[1, 1].set_title('Top 10 Certificaciones', fontsize=14, fontweight='bold')
        axes[1, 1].invert_yaxis()
        axes[1, 1].grid(axis='x', alpha=0.3)
        
        # Añadir porcentajes
        for i, (cert, count) in enumerate(zip(certs, cert_values)):
            pct = (count / total_profs) * 100
            axes[1, 1].text(count + 3, i, f'{pct:.1f}%', va='center', fontsize=9)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/analisis_tecnologias.png', dpi=300, bbox_inches='tight')
        print("   ✓ Análisis guardado: ../resultados/graficos/analisis_tecnologias.png")
        plt.close()
    
    def crear_analisis_salarial(self):
        """Crear visualización detallada de análisis salarial"""
        print("\n💰 Creando análisis salarial...")
        
        fig, axes = plt.subplots(2, 2, figsize=(18, 14))
        fig.suptitle('Análisis Salarial Detallado', fontsize=18, fontweight='bold')
        
        # 1. Distribución de salarios
        axes[0, 0].hist(self.df['Salario_Actual_USD'], bins=50, color='#3498db', 
                       edgecolor='black', alpha=0.7)
        axes[0, 0].axvline(self.df['Salario_Actual_USD'].mean(), color='red', 
                          linestyle='--', linewidth=2, label=f'Media: ${self.df["Salario_Actual_USD"].mean():,.0f}')
        axes[0, 0].axvline(self.df['Salario_Actual_USD'].median(), color='green', 
                          linestyle='--', linewidth=2, label=f'Mediana: ${self.df["Salario_Actual_USD"].median():,.0f}')
        axes[0, 0].set_xlabel('Salario (USD)', fontsize=12, fontweight='bold')
        axes[0, 0].set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
        axes[0, 0].set_title('Distribución de Salarios', fontsize=14, fontweight='bold')
        axes[0, 0].legend(fontsize=10)
        axes[0, 0].grid(alpha=0.3)
        
        # 2. Salario por área de trabajo
        salario_area = self.df.groupby('Área_Trabajo_Actual')['Salario_Actual_USD'].agg(['mean', 'median']).sort_values('mean', ascending=False)
        
        x = np.arange(len(salario_area))
        width = 0.35
        
        axes[0, 1].bar(x - width/2, salario_area['mean'], width, label='Media', 
                      color='#e74c3c', edgecolor='black', alpha=0.8)
        axes[0, 1].bar(x + width/2, salario_area['median'], width, label='Mediana', 
                      color='#3498db', edgecolor='black', alpha=0.8)
        axes[0, 1].set_xticks(x)
        axes[0, 1].set_xticklabels(salario_area.index, rotation=45, ha='right', fontsize=10)
        axes[0, 1].set_ylabel('Salario (USD)', fontsize=12, fontweight='bold')
        axes[0, 1].set_title('Salario por Área de Trabajo', fontsize=14, fontweight='bold')
        axes[0, 1].legend(fontsize=10)
        axes[0, 1].grid(axis='y', alpha=0.3)
        
        # 3. Salario vs Experiencia
        scatter = axes[1, 0].scatter(self.df['Años_Experiencia'], self.df['Salario_Actual_USD'],
                                    c=self.df['Cluster'], cmap='viridis', 
                                    alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
        
        # Línea de tendencia
        z = np.polyfit(self.df['Años_Experiencia'], self.df['Salario_Actual_USD'], 1)
        p = np.poly1d(z)
        axes[1, 0].plot(self.df['Años_Experiencia'].sort_values(), 
                       p(self.df['Años_Experiencia'].sort_values()),
                       "r--", linewidth=2, label='Tendencia')
        
        axes[1, 0].set_xlabel('Años de Experiencia', fontsize=12, fontweight='bold')
        axes[1, 0].set_ylabel('Salario (USD)', fontsize=12, fontweight='bold')
        axes[1, 0].set_title('Salario vs Experiencia', fontsize=14, fontweight='bold')
        axes[1, 0].legend(fontsize=10)
        axes[1, 0].grid(alpha=0.3)
        plt.colorbar(scatter, ax=axes[1, 0], label='Cluster')
        
        # 4. Boxplot: Salario por nivel de seniority
        seniority_order = ['Sin_Experiencia', 'Junior', 'Mid-Level', 'Senior', 'Expert']
        data_boxplot = [self.df[self.df['Nivel_Seniority'] == s]['Salario_Actual_USD'].values 
                        for s in seniority_order if s in self.df['Nivel_Seniority'].values]
        labels_boxplot = [s for s in seniority_order if s in self.df['Nivel_Seniority'].values]
        
        bp = axes[1, 1].boxplot(data_boxplot, labels=labels_boxplot, patch_artist=True,
                                medianprops=dict(color='red', linewidth=2),
                                boxprops=dict(facecolor='lightblue', edgecolor='black'))
        
        # Colorear cajas
        colors_box = ['#ff6b6b', '#feca57', '#48dbfb', '#1dd1a1', '#5f27cd']
        for patch, color in zip(bp['boxes'], colors_box[:len(bp['boxes'])]):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        axes[1, 1].set_xticklabels(labels_boxplot, rotation=45, ha='right', fontsize=10)
        axes[1, 1].set_ylabel('Salario (USD)', fontsize=12, fontweight='bold')
        axes[1, 1].set_title('Distribución Salarial por Seniority', fontsize=14, fontweight='bold')
        axes[1, 1].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/analisis_salarial.png', dpi=300, bbox_inches='tight')
        print("   ✓ Análisis guardado: ../resultados/graficos/analisis_salarial.png")
        plt.close()
    
    def crear_mapa_geografico(self):
        """Crear visualización geográfica con plotly"""
        print("\n🌍 Creando mapa geográfico interactivo...")
        
        # Preparar datos geográficos
        geo_data = self.df.groupby('País').agg({
            'ID_Persona': 'count',
            'Salario_Actual_USD': 'mean',
            'Años_Experiencia': 'mean',
            'Versatilidad_Tech': 'mean'
        }).reset_index()
        
        geo_data.columns = ['País', 'Cantidad', 'Salario_Promedio', 'Experiencia_Promedio', 'Versatilidad_Promedio']
        
        # Mapeo de nombres de países a códigos ISO
        country_mapping = {
            'Estados Unidos': 'USA',
            'España': 'ESP',
            'México': 'MEX',
            'Chile': 'CHL',
            'Argentina': 'ARG',
            'Colombia': 'COL',
            'Perú': 'PER'
        }
        
        geo_data['ISO'] = geo_data['País'].map(country_mapping)
        
        # Crear mapa choropleth
        fig = px.choropleth(geo_data,
                           locations='ISO',
                           color='Cantidad',
                           hover_name='País',
                           hover_data={
                               'Cantidad': ':,',
                               'Salario_Promedio': ':$,.0f',
                               'Experiencia_Promedio': ':.1f',
                               'Versatilidad_Promedio': ':.1f',
                               'ISO': False
                           },
                           color_continuous_scale='Viridis',
                           title='Distribución Geográfica de Talento Tecnológico')
        
        fig.update_layout(
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type='natural earth',
                center=dict(lat=5, lon=-75),
                projection_scale=1.5
            ),
            height=700,
            font=dict(size=12)
        )
        
        fig.write_html('../resultados/graficos/mapa_geografico.html')
        print("   ✓ Mapa interactivo guardado: ../resultados/graficos/mapa_geografico.html")
    
    def crear_dashboard_interactivo(self):
        """Crear dashboard interactivo con plotly"""
        print("\n📊 Creando dashboard interactivo...")
        
        # Crear subplots
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=('Distribución de Salarios', 'Perfiles de Cluster',
                          'Experiencia vs Salario', 'Tecnologías por Área',
                          'Nivel Educativo', 'Versatilidad Tecnológica'),
            specs=[[{'type': 'histogram'}, {'type': 'bar'}],
                   [{'type': 'scatter'}, {'type': 'bar'}],
                   [{'type': 'pie'}, {'type': 'box'}]],
            vertical_spacing=0.12,
            horizontal_spacing=0.1
        )
        
        # 1. Distribución de salarios
        fig.add_trace(
            go.Histogram(x=self.df['Salario_Actual_USD'], 
                        name='Salarios',
                        marker_color='lightblue',
                        showlegend=False),
            row=1, col=1
        )
        
        # 2. Perfiles de cluster
        cluster_counts = self.df['Etiqueta_Cluster'].value_counts()
        fig.add_trace(
            go.Bar(x=cluster_counts.index, 
                  y=cluster_counts.values,
                  marker_color='lightcoral',
                  showlegend=False),
            row=1, col=2
        )
        
        # 3. Experiencia vs Salario
        fig.add_trace(
            go.Scatter(x=self.df['Años_Experiencia'],
                      y=self.df['Salario_Actual_USD'],
                      mode='markers',
                      marker=dict(size=5, color=self.df['Cluster'], 
                                 colorscale='Viridis', showscale=True),
                      showlegend=False),
            row=2, col=1
        )
        
        # 4. Tecnologías por área
        tech_area = self.df.groupby('Área_Trabajo_Actual')['Versatilidad_Tech'].mean().sort_values()
        fig.add_trace(
            go.Bar(x=tech_area.values,
                  y=tech_area.index,
                  orientation='h',
                  marker_color='lightgreen',
                  showlegend=False),
            row=2, col=2
        )
        
        # 5. Nivel educativo
        edu_counts = self.df['Nivel_Educativo'].value_counts()
        fig.add_trace(
            go.Pie(labels=edu_counts.index,
                  values=edu_counts.values,
                  showlegend=False),
            row=3, col=1
        )
        
        # 6. Versatilidad tecnológica por perfil
        for perfil in self.df['Etiqueta_Cluster'].unique()[:5]:  # Limitar a 5 perfiles
            datos = self.df[self.df['Etiqueta_Cluster'] == perfil]['Versatilidad_Tech']
            fig.add_trace(
                go.Box(y=datos, name=perfil[:20]),
                row=3, col=2
            )
        
        # Actualizar layout
        fig.update_layout(
            title_text="Dashboard Interactivo - Análisis de Talento Tecnológico",
            title_font_size=20,
            showlegend=False,
            height=1200,
            template='plotly_white'
        )
        
        # Actualizar ejes
        fig.update_xaxes(title_text="Salario (USD)", row=1, col=1)
        fig.update_xaxes(title_text="Perfil", row=1, col=2)
        fig.update_xaxes(title_text="Años de Experiencia", row=2, col=1)
        fig.update_xaxes(title_text="Versatilidad Promedio", row=2, col=2)
        
        fig.update_yaxes(title_text="Frecuencia", row=1, col=1)
        fig.update_yaxes(title_text="Cantidad", row=1, col=2)
        fig.update_yaxes(title_text="Salario (USD)", row=2, col=1)
        fig.update_yaxes(title_text="Área", row=2, col=2)
        fig.update_yaxes(title_text="Versatilidad", row=3, col=2)
        
        fig.write_html('../resultados/graficos/dashboard_interactivo.html')
        print("   ✓ Dashboard interactivo guardado: ../resultados/graficos/dashboard_interactivo.html")
    
    def crear_heatmap_correlaciones(self):
        """Crear heatmap de correlaciones"""
        print("\n🔥 Creando heatmap de correlaciones...")
        
        # Seleccionar variables numéricas
        numeric_cols = ['Edad', 'Años_Experiencia', 'Salario_Actual_USD', 
                       'Num_Lenguajes', 'Num_Frameworks', 'Num_Certificaciones',
                       'Versatilidad_Tech', 'Nivel_Educativo_Num']
        
        # Calcular correlaciones
        corr_matrix = self.df[numeric_cols].corr()
        
        # Crear heatmap
        fig, ax = plt.subplots(figsize=(12, 10))
        
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
        
        sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', 
                   cmap='coolwarm', center=0, square=True,
                   linewidths=1, cbar_kws={"shrink": 0.8},
                   vmin=-1, vmax=1, ax=ax)
        
        ax.set_title('Matriz de Correlaciones - Variables Clave', 
                    fontsize=16, fontweight='bold', pad=20)
        
        # Rotar etiquetas
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=10)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=10)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/heatmap_correlaciones.png', dpi=300, bbox_inches='tight')
        print("   ✓ Heatmap guardado: ../resultados/graficos/heatmap_correlaciones.png")
        plt.close()
    
    def crear_resumen_visual_brechas(self):
        """Crear resumen visual de brechas"""
        if self.df_brechas is None:
            print("\n⚠️  No hay datos de brechas para visualizar")
            return
        
        print("\n🎯 Creando resumen visual de brechas...")
        
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        fig.suptitle('Resumen de Brechas Identificadas', fontsize=16, fontweight='bold')
        
        # 1. Brechas por tipo
        tipo_counts = self.df_brechas['tipo'].value_counts()
        colors1 = plt.cm.Set3(range(len(tipo_counts)))
        
        axes[0].bar(range(len(tipo_counts)), tipo_counts.values, 
                   color=colors1, edgecolor='black', alpha=0.8)
        axes[0].set_xticks(range(len(tipo_counts)))
        axes[0].set_xticklabels(tipo_counts.index, rotation=45, ha='right', fontsize=11)
        axes[0].set_ylabel('Número de Brechas', fontsize=12, fontweight='bold')
        axes[0].set_title('Brechas por Tipo', fontsize=14, fontweight='bold')
        axes[0].grid(axis='y', alpha=0.3)
        
        # Añadir valores
        for i, v in enumerate(tipo_counts.values):
            axes[0].text(i, v + 0.1, str(v), ha='center', fontsize=11, fontweight='bold')
        
        # 2. Brechas por severidad
        severidad_counts = self.df_brechas['severidad'].value_counts()
        colors_sev = {'Alta': '#e74c3c', 'Media': '#f39c12', 'Baja': '#f1c40f'}
        colors2 = [colors_sev.get(s, 'gray') for s in severidad_counts.index]
        
        wedges, texts, autotexts = axes[1].pie(severidad_counts.values, 
                                               labels=severidad_counts.index,
                                               autopct='%1.1f%%',
                                               colors=colors2,
                                               startangle=90,
                                               textprops={'fontsize': 12})
        
        axes[1].set_title('Distribución por Severidad', fontsize=14, fontweight='bold')
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(12)
        
        plt.tight_layout()
        plt.savefig('../resultados/graficos/resumen_brechas.png', dpi=300, bbox_inches='tight')
        print("   ✓ Resumen guardado: ../resultados/graficos/resumen_brechas.png")
        plt.close()
    
    def generar_reporte_visual_completo(self):
        """Generar reporte visual completo"""
        print("\n📄 Generando reporte visual completo...")
        
        # Crear documento con todas las visualizaciones
        report_text = f"""
{'='*80}
REPORTE VISUAL COMPLETO - ANÁLISIS DE TALENTO TECNOLÓGICO
{'='*80}

Fecha de generación: 2025-11-17 18:13:52 UTC
Usuario: Benji-An
Total de profesionales: {len(self.df):,}

VISUALIZACIONES GENERADAS:
{'='*80}

1. Dashboard Ejecutivo
   - KPIs principales
   - Distribuciones geográficas
   - Perfiles identificados
   - Análisis económico
   Archivo: dashboard_ejecutivo.png

2. Análisis de Tecnologías
   - Top 15 lenguajes de programación
   - Top 15 frameworks
   - Versatilidad por perfil
   - Certificaciones más comunes
   Archivo: analisis_tecnologias.png

3. Análisis Salarial
   - Distribución de salarios
   - Salario por área de trabajo
   - Relación salario-experiencia
   - Distribución por seniority
   Archivo: analisis_salarial.png

4. Mapa Geográfico Interactivo
   - Distribución mundial de talento
   - Métricas por país
   Archivo: mapa_geografico.html

5. Dashboard Interactivo
   - Visualizaciones dinámicas
   - Filtros interactivos
   Archivo: dashboard_interactivo.html

6. Heatmap de Correlaciones
   - Relaciones entre variables clave
   Archivo: heatmap_correlaciones.png

7. Resumen de Brechas
   - Brechas por tipo y severidad
   Archivo: resumen_brechas.png

MÉTRICAS CLAVE:
{'='*80}
• Edad promedio: {self.df['Edad'].mean():.1f} años
• Experiencia promedio: {self.df['Años_Experiencia'].mean():.1f} años
• Salario promedio: ${self.df['Salario_Actual_USD'].mean():,.0f} USD
• Con certificaciones: {(self.df['Tiene_Certificacion'].sum() / len(self.df) * 100):.1f}%
• Versatilidad promedio: {self.df['Versatilidad_Tech'].mean():.1f} tecnologías

TOP 5 PAÍSES:
{'='*80}
"""
        top_paises = self.df['País'].value_counts().head(5)
        for i, (pais, count) in enumerate(top_paises.items(), 1):
            pct = (count / len(self.df)) * 100
            report_text += f"{i}. {pais}: {count} ({pct:.1f}%)\n"
        
        report_text += f"""
TOP 5 ÁREAS DE TRABAJO:
{'='*80}
"""
        top_areas = self.df['Área_Trabajo_Actual'].value_counts().head(5)
        for i, (area, count) in enumerate(top_areas.items(), 1):
            pct = (count / len(self.df)) * 100
            report_text += f"{i}. {area}: {count} ({pct:.1f}%)\n"
        
        report_text += f"""
{'='*80}
PERFILES IDENTIFICADOS:
{'='*80}
"""
        cluster_counts = self.df['Etiqueta_Cluster'].value_counts()
        for perfil, count in cluster_counts.items():
            pct = (count / len(self.df)) * 100
            report_text += f"• {perfil}: {count} ({pct:.1f}%)\n"
        
        report_text += f"""
{'='*80}
FIN DEL REPORTE VISUAL
{'='*80}
"""
        
        # Guardar reporte
        with open('../resultados/graficos/reporte_visual_completo.txt', 'w', encoding='utf-8') as f:
            f.write(report_text)
        
        print("   ✓ Reporte guardado: ../resultados/graficos/reporte_visual_completo.txt")
    
    def ejecutar_visualizaciones_completas(self):
        """Ejecutar todas las visualizaciones"""
        print("\n" + "="*80)
        print("🚀 INICIANDO GENERACIÓN DE VISUALIZACIONES")
        print("="*80)
        
        self.cargar_datos()
        self.crear_dashboard_ejecutivo()
        self.crear_analisis_tecnologias()
        self.crear_analisis_salarial()
        self.crear_mapa_geografico()
        self.crear_dashboard_interactivo()
        self.crear_heatmap_correlaciones()
        self.crear_resumen_visual_brechas()
        self.generar_reporte_visual_completo()
        
        print("\n✅ VISUALIZACIONES COMPLETADAS")
        print("="*80)
        print("\n📁 Archivos generados en resultados/graficos/:")
        print("   • dashboard_ejecutivo.png")
        print("   • analisis_tecnologias.png")
        print("   • analisis_salarial.png")
        print("   • mapa_geografico.html (interactivo)")
        print("   • dashboard_interactivo.html (interactivo)")
        print("   • heatmap_correlaciones.png")
        print("   • resumen_brechas.png")
        print("   • reporte_visual_completo.txt")
        print("\n✨ ¡Todas las visualizaciones han sido generadas exitosamente!")

# === EJECUCIÓN PRINCIPAL ===
if __name__ == "__main__":
    # Crear instancia de visualizaciones
    viz = VisualizacionesAvanzadas(
        file_data='../resultados/perfiles/skill_profiles_con_clusters.csv',
        file_brechas='../resultados/perfiles/brechas_identificadas.csv'
    )
    
    # Ejecutar visualizaciones completas
    viz.ejecutar_visualizaciones_completas()
    
    print("\n" + "="*80)
    print("🎉 PROYECTO COMPLETADO EXITOSAMENTE")
    print("="*80)
    print("\n📊 Resumen del proyecto:")
    print("   ✓ Limpieza de datos completada")
    print("   ✓ Normalización y features creadas")
    print("   ✓ Clustering de perfiles realizado")
    print("   ✓ Análisis de brechas ejecutado")
    print("   ✓ Visualizaciones generadas")
    print("\n🎯 Siguiente paso: Revisar los archivos en:")
    print("   📁 data/ - Datos procesados")
    print("   📁 resultados/graficos/ - Visualizaciones")
    print("   📁 resultados/perfiles/ - Análisis y reportes")