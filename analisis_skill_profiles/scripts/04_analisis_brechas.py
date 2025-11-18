"""
Script 4: Análisis de Brechas de Talento (OFERTA vs DEMANDA)
Objetivo: Identificar brechas entre oferta (profesionales) y demanda (ofertas laborales)
Autor: Benji-An
Fecha: 2025-11-17
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

class AnalisisBrechasCompleto:
    """Clase para análisis completo de brechas con cruce OFERTA-DEMANDA"""
    
    def __init__(self, file_oferta, file_demanda):
        self.file_oferta = file_oferta  # skill_profiles_con_clusters.csv
        self.file_demanda = file_demanda  # tech_jobs_limpio.csv
        self.df_oferta = None
        self.df_demanda = None
        self.brechas_identificadas = []
        self.recomendaciones = []
        self.metricas_cruce = {}
        
    def cargar_datos(self):
        """Cargar datos de oferta y demanda"""
        print("📂 Cargando datos...")
        
        # Cargar oferta
        self.df_oferta = pd.read_csv(self.file_oferta)
        print(f"✅ Datos de OFERTA cargados: {len(self.df_oferta)} profesionales")
        
        # Cargar demanda
        try:
            self.df_demanda = pd.read_csv(self.file_demanda)
            print(f"✅ Datos de DEMANDA cargados: {len(self.df_demanda)} ofertas laborales")
        except FileNotFoundError:
            print("❌ ERROR: No se encontró tech_jobs_limpio.csv")
            print("   Por favor asegúrate de que el archivo existe en: ../data/tech_jobs_limpio.csv")
            exit(1)
    
    def analizar_demanda_tecnologias(self):
        """Analizar tecnologías más demandadas en ofertas laborales"""
        print("\n🔍 ANALIZANDO DEMANDA DE TECNOLOGÍAS...")
        
        # Identificar columnas de tecnologías en demanda
        tech_columns_demanda = [col for col in self.df_demanda.columns 
                               if any(keyword in col.lower() 
                               for keyword in ['lenguaje', 'tecnolog', 'skill', 'framework', 'herramienta'])]
        
        print(f"\n   📋 Columnas de tecnologías en demanda: {tech_columns_demanda}")
        
        if len(tech_columns_demanda) == 0:
            print("   ⚠️  No se encontraron columnas de tecnologías en tech_jobs")
            print("   💡 Asumiendo columnas estándar...")
            tech_columns_demanda = ['Lenguajes_Requeridos', 'Frameworks_Requeridos', 'Tecnologias']
        
        # Extraer todas las tecnologías demandadas
        all_tech_demanda = []
        
        for col in tech_columns_demanda:
            if col in self.df_demanda.columns:
                for tech_list in self.df_demanda[col].dropna():
                    if tech_list and str(tech_list) != 'nan':
                        techs = str(tech_list).split('|')
                        all_tech_demanda.extend([t.strip().lower() for t in techs if t.strip()])
        
        self.tech_demanda_counts = Counter(all_tech_demanda)
        
        print(f"\n   📊 Top 20 Tecnologías MÁS DEMANDADAS:")
        for tech, count in self.tech_demanda_counts.most_common(20):
            pct_demanda = (count / len(self.df_demanda)) * 100
            print(f"      {tech.title()}: {count} ofertas ({pct_demanda:.1f}%)")
        
        return self.tech_demanda_counts
    
    def analizar_oferta_tecnologias(self):
        """Analizar tecnologías disponibles en profesionales"""
        print("\n💼 ANALIZANDO OFERTA DE TECNOLOGÍAS...")
        
        # Extraer lenguajes de oferta
        all_tech_oferta = []
        
        for langs in self.df_oferta['Lenguajes_Dominio'].dropna():
            if langs:
                all_tech_oferta.extend([l.strip().lower() for l in str(langs).split('|')])
        
        for fws in self.df_oferta['Frameworks_Dominio'].dropna():
            if fws:
                all_tech_oferta.extend([f.strip().lower() for f in str(fws).split('|')])
        
        self.tech_oferta_counts = Counter(all_tech_oferta)
        
        print(f"\n   📊 Top 20 Tecnologías DISPONIBLES en profesionales:")
        for tech, count in self.tech_oferta_counts.most_common(20):
            pct_oferta = (count / len(self.df_oferta)) * 100
            print(f"      {tech.title()}: {count} profesionales ({pct_oferta:.1f}%)")
        
        return self.tech_oferta_counts
    
    def identificar_brechas_tecnologicas(self):
        """Identificar brechas entre demanda y oferta de tecnologías"""
        print("\n⚠️  IDENTIFICANDO BRECHAS TECNOLÓGICAS (DEMANDA vs OFERTA)...")
        print("="*80)
        
        # Obtener todas las tecnologías únicas
        all_techs = set(list(self.tech_demanda_counts.keys()) + list(self.tech_oferta_counts.keys()))
        
        brechas_tech = []
        
        for tech in all_techs:
            demanda_count = self.tech_demanda_counts.get(tech, 0)
            oferta_count = self.tech_oferta_counts.get(tech, 0)
            
            pct_demanda = (demanda_count / len(self.df_demanda)) * 100 if demanda_count > 0 else 0
            pct_oferta = (oferta_count / len(self.df_oferta)) * 100 if oferta_count > 0 else 0
            
            brecha_pct = pct_demanda - pct_oferta
            
            # Solo considerar tecnologías con demanda significativa
            if demanda_count >= 5:  # Al menos 5 ofertas lo requieren
                brechas_tech.append({
                    'tecnologia': tech,
                    'demanda_count': demanda_count,
                    'oferta_count': oferta_count,
                    'pct_demanda': pct_demanda,
                    'pct_oferta': pct_oferta,
                    'brecha_pct': brecha_pct,
                    'ratio': pct_demanda / pct_oferta if pct_oferta > 0 else float('inf')
                })
        
        # Ordenar por brecha (mayor brecha primero)
        brechas_tech_sorted = sorted(brechas_tech, key=lambda x: x['brecha_pct'], reverse=True)
        
        print("\n🔴 TOP 15 TECNOLOGÍAS CON MAYOR BRECHA (Demanda > Oferta):")
        print("-"*80)
        print(f"{'Tecnología':<20} {'Demanda':<12} {'Oferta':<12} {'Brecha':<12} {'Severidad'}")
        print("-"*80)
        
        for i, brecha in enumerate(brechas_tech_sorted[:15], 1):
            tech = brecha['tecnologia'].title()
            demanda = f"{brecha['pct_demanda']:.1f}%"
            oferta = f"{brecha['pct_oferta']:.1f}%"
            gap = f"{brecha['brecha_pct']:+.1f}%"
            
            # Determinar severidad
            if brecha['brecha_pct'] > 20:
                severidad = "🔴 CRÍTICA"
                sev_label = "Crítica"
            elif brecha['brecha_pct'] > 10:
                severidad = "🟠 ALTA"
                sev_label = "Alta"
            elif brecha['brecha_pct'] > 5:
                severidad = "🟡 MEDIA"
                sev_label = "Media"
            else:
                severidad = "🟢 BAJA"
                sev_label = "Baja"
            
            print(f"{tech:<20} {demanda:<12} {oferta:<12} {gap:<12} {severidad}")
            
            # Registrar brecha
            if brecha['brecha_pct'] > 5:
                self.brechas_identificadas.append({
                    'tipo': 'Tecnológica',
                    'descripcion': f'Déficit de {tech} ({brecha["brecha_pct"]:.1f}% gap)',
                    'severidad': sev_label,
                    'area_afectada': f'{tech} - {brecha["demanda_count"]} ofertas requieren',
                    'demanda': brecha['pct_demanda'],
                    'oferta': brecha['pct_oferta'],
                    'brecha': brecha['brecha_pct']
                })
        
        self.metricas_cruce['brechas_tecnologicas'] = brechas_tech_sorted[:15]
        
        return brechas_tech_sorted
    
    def analizar_brechas_por_area(self):
        """Analizar brechas por área de trabajo"""
        print("\n\n🎯 ANALIZANDO BRECHAS POR ÁREA DE TRABAJO...")
        print("="*80)
        
        # Identificar columna de área en demanda
        area_col_demanda = None
        for col in self.df_demanda.columns:
            if any(keyword in col.lower() for keyword in ['area', 'rol', 'posicion', 'puesto', 'cargo']):
                area_col_demanda = col
                break
        
        if area_col_demanda is None:
            print("   ⚠️  No se encontró columna de área en tech_jobs")
            return
        
        print(f"   📋 Usando columna: {area_col_demanda}")
        
        # Normalizar áreas en demanda
        area_mapping_demanda = {
            'backend': 'Backend',
            'front-end': 'Frontend',
            'frontend': 'Frontend',
            'fullstack': 'Fullstack',
            'full stack': 'Fullstack',
            'data science': 'Data_Science',
            'data': 'Data_Science',
            'bi': 'BI_Analytics',
            'analytics': 'BI_Analytics',
            'devops': 'DevOps',
            'cloud': 'Cloud',
            'ia': 'IA',
            'ml': 'IA',
            'machine learning': 'IA',
            'ciberseguridad': 'Ciberseguridad',
            'seguridad': 'Ciberseguridad',
            'security': 'Ciberseguridad'
        }
        
        # Contar áreas demandadas
        demanda_areas = {}
        for area in self.df_demanda[area_col_demanda].dropna():
            area_lower = str(area).lower().strip()
            area_norm = area_mapping_demanda.get(area_lower, area)
            demanda_areas[area_norm] = demanda_areas.get(area_norm, 0) + 1
        
        # Contar áreas ofertadas
        oferta_areas = self.df_oferta['Área_Trabajo_Actual'].value_counts().to_dict()
        
        # Calcular brechas
        print(f"\n   📊 DEMANDA vs OFERTA por Área:")
        print("   " + "-"*76)
        print(f"   {'Área':<20} {'Demanda':<15} {'Oferta':<15} {'Brecha':<15} {'Gap %'}")
        print("   " + "-"*76)
        
        all_areas = set(list(demanda_areas.keys()) + list(oferta_areas.keys()))
        
        for area in sorted(all_areas):
            demanda = demanda_areas.get(area, 0)
            oferta = oferta_areas.get(area, 0)
            brecha = demanda - oferta
            gap_pct = (brecha / demanda * 100) if demanda > 0 else 0
            
            print(f"   {area:<20} {demanda:<15} {oferta:<15} {brecha:<15} {gap_pct:+.1f}%")
            
            if brecha > 10:
                self.brechas_identificadas.append({
                    'tipo': 'Área_Trabajo',
                    'descripcion': f'Déficit de profesionales en {area}',
                    'severidad': 'Alta' if brecha > 20 else 'Media',
                    'area_afectada': area,
                    'demanda': demanda,
                    'oferta': oferta,
                    'brecha': brecha
                })
    
    def analizar_brechas_salariales(self):
        """Analizar brechas salariales entre demanda y oferta"""
        print("\n\n💰 ANALIZANDO BRECHAS SALARIALES...")
        print("="*80)
        
        # Buscar columna de salario en demanda
        salary_col_demanda = None
        for col in self.df_demanda.columns:
            if any(keyword in col.lower() for keyword in ['salario', 'salary', 'sueldo', 'remuneracion']):
                salary_col_demanda = col
                break
        
        if salary_col_demanda is None:
            print("   ⚠️  No se encontró columna de salario en tech_jobs")
            return
        
        print(f"   📋 Usando columna: {salary_col_demanda}")
        
        # Estadísticas salariales
        salario_oferta_mean = self.df_oferta['Salario_Actual_USD'].mean()
        salario_oferta_median = self.df_oferta['Salario_Actual_USD'].median()
        
        salario_demanda_mean = self.df_demanda[salary_col_demanda].mean()
        salario_demanda_median = self.df_demanda[salary_col_demanda].median()
        
        brecha_mean = salario_demanda_mean - salario_oferta_mean
        brecha_median = salario_demanda_median - salario_oferta_median
        
        print(f"\n   📊 COMPARACIÓN SALARIAL:")
        print(f"      Salario OFERTADO (empresas):")
        print(f"         Media: ${salario_demanda_mean:,.0f}")
        print(f"         Mediana: ${salario_demanda_median:,.0f}")
        
        print(f"\n      Salario ACTUAL (profesionales):")
        print(f"         Media: ${salario_oferta_mean:,.0f}")
        print(f"         Mediana: ${salario_oferta_median:,.0f}")
        
        print(f"\n      BRECHA SALARIAL:")
        print(f"         Diferencia Media: ${brecha_mean:,.0f} ({(brecha_mean/salario_oferta_mean*100):+.1f}%)")
        print(f"         Diferencia Mediana: ${brecha_median:,.0f} ({(brecha_median/salario_oferta_median*100):+.1f}%)")
        
        if abs(brecha_mean) > 5000:
            self.brechas_identificadas.append({
                'tipo': 'Salarial',
                'descripcion': f'Brecha salarial de ${abs(brecha_mean):,.0f}',
                'severidad': 'Alta' if abs(brecha_mean) > 10000 else 'Media',
                'area_afectada': 'Global',
                'brecha': brecha_mean
            })
    
    def analizar_brechas_geograficas(self):
        """Analizar distribución geográfica de demanda vs oferta"""
        print("\n\n🌍 ANALIZANDO BRECHAS GEOGRÁFICAS...")
        print("="*80)
        
        # Buscar columna de ubicación en demanda
        location_cols = [col for col in self.df_demanda.columns 
                        if any(keyword in col.lower() for keyword in ['pais', 'ciudad', 'ubicacion', 'location'])]
        
        if len(location_cols) == 0:
            print("   ⚠️  No se encontraron columnas de ubicación en tech_jobs")
            return
        
        # Usar primera columna de país
        pais_col = [col for col in location_cols if 'pais' in col.lower() or 'country' in col.lower()]
        pais_col = pais_col[0] if pais_col else location_cols[0]
        
        print(f"   📋 Usando columna: {pais_col}")
        
        # Contar demanda por país
        demanda_paises = self.df_demanda[pais_col].value_counts().to_dict()
        oferta_paises = self.df_oferta['País'].value_counts().to_dict()
        
        print(f"\n   📊 DEMANDA vs OFERTA por País:")
        print("   " + "-"*76)
        print(f"   {'País':<20} {'Demanda':<15} {'Oferta':<15} {'Brecha':<15} {'Gap %'}")
        print("   " + "-"*76)
        
        all_paises = set(list(demanda_paises.keys()) + list(oferta_paises.keys()))
        
        for pais in sorted(all_paises):
            demanda = demanda_paises.get(pais, 0)
            oferta = oferta_paises.get(pais, 0)
            brecha = demanda - oferta
            gap_pct = (brecha / demanda * 100) if demanda > 0 else 0
            
            print(f"   {pais:<20} {demanda:<15} {oferta:<15} {brecha:<15} {gap_pct:+.1f}%")
    
    def generar_recomendaciones_estrategicas(self):
        """Generar recomendaciones basadas en brechas identificadas"""
        print("\n\n💡 GENERANDO RECOMENDACIONES ESTRATÉGICAS...")
        print("="*80)
        
        # Agrupar brechas por tipo
        brechas_por_tipo = {}
        for brecha in self.brechas_identificadas:
            tipo = brecha['tipo']
            if tipo not in brechas_por_tipo:
                brechas_por_tipo[tipo] = []
            brechas_por_tipo[tipo].append(brecha)
        
        # Recomendaciones por tipo
        if 'Tecnológica' in brechas_por_tipo:
            techs_criticas = [b['area_afectada'].split(' - ')[0] for b in brechas_por_tipo['Tecnológica'][:5]]
            self.recomendaciones.append({
                'categoria': 'Capacitación Tecnológica Urgente',
                'prioridad': 'CRÍTICA',
                'acciones': [
                    f'Implementar bootcamps intensivos en: {", ".join(techs_criticas)}',
                    'Crear programa de upskilling para profesionales actuales',
                    'Establecer partnerships con plataformas de aprendizaje (Coursera, Udemy, Platzi)',
                    'Ofrecer certificaciones subsidiadas en tecnologías demandadas',
                    'Crear rutas de aprendizaje personalizadas por área'
                ],
                'impacto': 'ALTO',
                'tiempo': '3-6 meses'
            })
        
        if 'Área_Trabajo' in brechas_por_tipo:
            self.recomendaciones.append({
                'categoria': 'Atracción de Talento Especializado',
                'prioridad': 'ALTA',
                'acciones': [
                    'Diseñar campañas de reclutamiento para áreas críticas',
                    'Ofrecer incentivos de relocation para talento extranjero',
                    'Crear programas de formación específicos por área',
                    'Establecer alianzas con universidades para pipelines de talento'
                ],
                'impacto': 'ALTO',
                'tiempo': '6-12 meses'
            })
        
        if 'Salarial' in brechas_por_tipo:
            self.recomendaciones.append({
                'categoria': 'Ajuste de Compensación',
                'prioridad': 'ALTA',
                'acciones': [
                    'Revisar bandas salariales vs mercado',
                    'Implementar bonos por habilidades críticas',
                    'Ofrecer paquetes de beneficios atractivos',
                    'Considerar esquemas de trabajo remoto para competir globalmente'
                ],
                'impacto': 'MEDIO',
                'tiempo': 'Inmediato'
            })
        
        # Imprimir recomendaciones
        for i, rec in enumerate(self.recomendaciones, 1):
            print(f"\n   {i}. {rec['categoria']} [{rec['prioridad']}]")
            print(f"      Impacto: {rec['impacto']} | Tiempo: {rec['tiempo']}")
            print(f"      Acciones:")
            for j, accion in enumerate(rec['acciones'], 1):
                print(f"         {j}. {accion}")
    
    def visualizar_brechas_completas(self):
        """Crear visualizaciones completas de brechas"""
        print("\n\n📊 GENERANDO VISUALIZACIONES...")
        
        fig = plt.figure(figsize=(20, 12))
        gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.3)
        fig.suptitle('Análisis Completo de Brechas - OFERTA vs DEMANDA', 
                     fontsize=18, fontweight='bold')
        
        # 1. Top brechas tecnológicas
        ax1 = fig.add_subplot(gs[0, :])
        if 'brechas_tecnologicas' in self.metricas_cruce:
            top_brechas = self.metricas_cruce['brechas_tecnologicas'][:10]
            techs = [b['tecnologia'].title() for b in top_brechas]
            brechas = [b['brecha_pct'] for b in top_brechas]
            
            colors = ['red' if b > 20 else 'orange' if b > 10 else 'yellow' for b in brechas]
            bars = ax1.barh(range(len(techs)), brechas, color=colors, edgecolor='black', alpha=0.8)
            ax1.set_yticks(range(len(techs)))
            ax1.set_yticklabels(techs, fontsize=10)
            ax1.set_xlabel('Brecha (Demanda - Oferta) %', fontsize=12, fontweight='bold')
            ax1.set_title('Top 10 Brechas Tecnológicas Críticas', fontsize=14, fontweight='bold')
            ax1.invert_yaxis()
            ax1.grid(axis='x', alpha=0.3)
            
            for i, (bar, val) in enumerate(zip(bars, brechas)):
                ax1.text(val + 0.5, i, f'+{val:.1f}%', va='center', fontsize=9, fontweight='bold')
        
        # 2. Brechas por tipo
        ax2 = fig.add_subplot(gs[1, 0])
        tipos = [b['tipo'] for b in self.brechas_identificadas]
        tipo_counts = pd.Series(tipos).value_counts()
        ax2.bar(range(len(tipo_counts)), tipo_counts.values, color='coral', edgecolor='black')
        ax2.set_xticks(range(len(tipo_counts)))
        ax2.set_xticklabels(tipo_counts.index, rotation=45, ha='right', fontsize=9)
        ax2.set_ylabel('Número de Brechas', fontsize=11, fontweight='bold')
        ax2.set_title('Brechas por Tipo', fontsize=12, fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        
        # 3. Severidad de brechas
        ax3 = fig.add_subplot(gs[1, 1])
        severidades = [b['severidad'] for b in self.brechas_identificadas]
        sev_counts = pd.Series(severidades).value_counts()
        colors_sev = {'Crítica': 'red', 'Alta': 'orange', 'Media': 'yellow', 'Baja': 'lightgreen'}
        ax3.pie(sev_counts.values, labels=sev_counts.index, autopct='%1.1f%%',
               colors=[colors_sev.get(s, 'gray') for s in sev_counts.index], startangle=90)
        ax3.set_title('Distribución por Severidad', fontsize=12, fontweight='bold')
        
        # 4. Total brechas identificadas
        ax4 = fig.add_subplot(gs[1, 2])
        ax4.text(0.5, 0.6, f"{len(self.brechas_identificadas)}", 
                ha='center', va='center', fontsize=60, fontweight='bold', color='red')
        ax4.text(0.5, 0.3, "Brechas Identificadas", 
                ha='center', va='center', fontsize=14, color='#555')
        ax4.axis('off')
        ax4.set_facecolor('#f0f0f0')
        
        # 5-7. Demanda vs Oferta (Top tecnologías)
        ax5 = fig.add_subplot(gs[2, :])
        if hasattr(self, 'tech_demanda_counts') and hasattr(self, 'tech_oferta_counts'):
            top_techs = [t[0] for t in self.tech_demanda_counts.most_common(15)]
            
            demanda_values = [self.tech_demanda_counts.get(t, 0) for t in top_techs]
            oferta_values = [self.tech_oferta_counts.get(t, 0) for t in top_techs]
            
            x = np.arange(len(top_techs))
            width = 0.35
            
            ax5.bar(x - width/2, demanda_values, width, label='Demanda (Ofertas)', 
                   color='#e74c3c', edgecolor='black', alpha=0.8)
            ax5.bar(x + width/2, oferta_values, width, label='Oferta (Profesionales)', 
                   color='#3498db', edgecolor='black', alpha=0.8)
            
            ax5.set_xticks(x)
            ax5.set_xticklabels([t.title() for t in top_techs], rotation=45, ha='right', fontsize=9)
            ax5.set_ylabel('Cantidad', fontsize=12, fontweight='bold')
            ax5.set_title('Comparación DEMANDA vs OFERTA - Top 15 Tecnologías', 
                         fontsize=14, fontweight='bold')
            ax5.legend(fontsize=11)
            ax5.grid(axis='y', alpha=0.3)
        
        plt.savefig('../resultados/graficos/analisis_brechas_completo.png', dpi=300, bbox_inches='tight')
        print("   ✓ Gráfico guardado: ../resultados/graficos/analisis_brechas_completo.png")
        plt.close()
    
    def guardar_resultados(self):
        """Guardar resultados del análisis"""
        print("\n\n💾 GUARDANDO RESULTADOS...")
        
        # 1. Brechas identificadas
        df_brechas = pd.DataFrame(self.brechas_identificadas)
        df_brechas = df_brechas.sort_values(['severidad', 'tipo'], ascending=[False, True])
        df_brechas.to_csv('../resultados/perfiles/brechas_completas_identificadas.csv', index=False)
        print("   ✓ Brechas guardadas: brechas_completas_identificadas.csv")
        
        # 2. Recomendaciones
        recomendaciones_flat = []
        for rec in self.recomendaciones:
            for accion in rec['acciones']:
                recomendaciones_flat.append({
                    'Categoria': rec['categoria'],
                    'Prioridad': rec['prioridad'],
                    'Accion': accion,
                    'Impacto': rec['impacto'],
                    'Tiempo': rec['tiempo']
                })
        
        df_recomendaciones = pd.DataFrame(recomendaciones_flat)
        df_recomendaciones.to_csv('../resultados/perfiles/recomendaciones_estrategicas_completas.csv', index=False)
        print("   ✓ Recomendaciones guardadas: recomendaciones_estrategicas_completas.csv")
        
        # 3. Reporte ejecutivo
        with open('../resultados/perfiles/reporte_brechas_completo.txt', 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("REPORTE EJECUTIVO - ANÁLISIS DE BRECHAS COMPLETO\n")
            f.write("OFERTA (Profesionales) vs DEMANDA (Ofertas Laborales)\n")
            f.write("="*80 + "\n\n")
            f.write(f"Fecha: 2025-11-17 18:43:10 UTC\n")
            f.write(f"Analista: Benji-An\n\n")
            
            f.write(f"DATOS ANALIZADOS:\n")
            f.write(f"  • Profesionales (Oferta): {len(self.df_oferta):,}\n")
            f.write(f"  • Ofertas Laborales (Demanda): {len(self.df_demanda):,}\n")
            f.write(f"  • Brechas Identificadas: {len(self.brechas_identificadas)}\n\n")
            
            f.write(f"BRECHAS POR SEVERIDAD:\n")
            severidades = {}
            for b in self.brechas_identificadas:
                sev = b['severidad']
                severidades[sev] = severidades.get(sev, 0) + 1
            
            for sev in ['Crítica', 'Alta', 'Media', 'Baja']:
                if sev in severidades:
                    f.write(f"  • {sev}: {severidades[sev]}\n")
            
            f.write(f"\n" + "="*80 + "\n")
            f.write(f"TOP 10 BRECHAS CRÍTICAS\n")
            f.write("="*80 + "\n\n")
            
            for i, brecha in enumerate(self.brechas_identificadas[:10], 1):
                f.write(f"{i}. [{brecha['severidad']}] {brecha['descripcion']}\n")
                f.write(f"   Tipo: {brecha['tipo']}\n")
                f.write(f"   Área: {brecha['area_afectada']}\n\n")
            
            f.write("\n" + "="*80 + "\n")
            f.write("RECOMENDACIONES ESTRATÉGICAS\n")
            f.write("="*80 + "\n\n")
            
            for i, rec in enumerate(self.recomendaciones, 1):
                f.write(f"{i}. {rec['categoria']} [Prioridad: {rec['prioridad']}]\n")
                f.write(f"   Impacto: {rec['impacto']} | Plazo: {rec['tiempo']}\n")
                f.write(f"   Acciones:\n")
                for j, accion in enumerate(rec['acciones'], 1):
                    f.write(f"      {j}. {accion}\n")
                f.write("\n")
            
            f.write("="*80 + "\n")
        
        print("   ✓ Reporte guardado: reporte_brechas_completo.txt")
    
    def ejecutar_analisis_completo(self):
        """Ejecutar análisis completo con cruce OFERTA-DEMANDA"""
        print("\n" + "="*80)
        print("🚀 ANÁLISIS COMPLETO DE BRECHAS - OFERTA vs DEMANDA")
        print("="*80)
        print(f"Fecha: 2025-11-17 18:43:10 UTC")
        print(f"Analista: Benji-An")
        print("="*80)
        
        self.cargar_datos()
        self.analizar_demanda_tecnologias()
        self.analizar_oferta_tecnologias()
        self.identificar_brechas_tecnologicas()
        self.analizar_brechas_por_area()
        self.analizar_brechas_salariales()
        self.analizar_brechas_geograficas()
        self.generar_recomendaciones_estrategicas()
        self.visualizar_brechas_completas()
        self.guardar_resultados()
        
        print("\n" + "="*80)
        print("✅ ANÁLISIS COMPLETO FINALIZADO")
        print("="*80)
        print("\n📁 Archivos generados:")
        print("   • resultados/graficos/analisis_brechas_completo.png")
        print("   • resultados/perfiles/brechas_completas_identificadas.csv")
        print("   • resultados/perfiles/recomendaciones_estrategicas_completas.csv")
        print("   • resultados/perfiles/reporte_brechas_completo.txt")
        
        return self.brechas_identificadas, self.recomendaciones

# === EJECUCIÓN PRINCIPAL ===
if __name__ == "__main__":
    # Crear instancia con AMBOS archivos
    analisis = AnalisisBrechasCompleto(
        file_oferta='../resultados/perfiles/skill_profiles_con_clusters.csv',
        file_demanda='../data/tech_jobs_limpio.csv'  # ← Tu archivo limpio
    )
    
    # Ejecutar análisis completo
    brechas, recomendaciones = analisis.ejecutar_analisis_completo()
    
    print("\n✨ ¡Análisis completo finalizado con éxito!")
    print(f"   📊 {len(brechas)} brechas identificadas")
    print(f"   💡 {len(recomendaciones)} categorías de recomendaciones")