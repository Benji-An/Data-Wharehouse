"""
Script 1: Limpieza Avanzada de SkillProfiles
Objetivo: Limpieza profunda de datos con manejo de inconsistencias
Autor: Sistema ETL SkillProfiles
Fecha: 2025-11-17
"""

import pandas as pd
import numpy as np
import re
from unidecode import unidecode
import warnings
warnings.filterwarnings('ignore')

class LimpiadorSkillProfiles:
    """Clase para limpieza avanzada del dataset"""
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.df = None
        self.log_limpieza = []
        
    def cargar_datos(self):
        """Cargar datos desde CSV"""
        print("📂 Cargando datos...")
        self.df = pd.read_csv(self.input_file)
        print(f"✅ Datos cargados: {self.df.shape[0]} registros, {self.df.shape[1]} columnas")
        self.log_limpieza.append(f"Datos originales: {self.df.shape}")
        
    def limpiar_identificadores(self):
        """Limpiar ID_Persona"""
        print("\n🔑 Limpiando identificadores...")
        # Asegurar formato consistente
        self.df['ID_Persona'] = self.df['ID_Persona'].astype(str).str.strip()
        print(f"   ✓ {self.df['ID_Persona'].nunique()} IDs únicos")
        
    def limpiar_edad(self):
        """Limpieza avanzada de edad"""
        print("\n👤 Limpiando Edad...")
        inicial = self.df['Edad'].isnull().sum()
        
        # Convertir a numérico
        self.df['Edad'] = pd.to_numeric(self.df['Edad'], errors='coerce')
        
        # Estadísticas antes de corrección
        edad_media = self.df['Edad'].mean()
        edad_mediana = self.df['Edad'].median()
        
        # Imputar valores faltantes con mediana
        self.df['Edad'].fillna(edad_mediana, inplace=True)
        
        # Corregir valores atípicos (< 18 o > 70)
        outliers_bajos = (self.df['Edad'] < 18).sum()
        outliers_altos = (self.df['Edad'] > 70).sum()
        
        self.df.loc[self.df['Edad'] < 18, 'Edad'] = 18
        self.df.loc[self.df['Edad'] > 70, 'Edad'] = 70
        
        print(f"   ✓ Valores faltantes imputados: {inicial}")
        print(f"   ✓ Outliers corregidos: {outliers_bajos + outliers_altos}")
        print(f"   ✓ Rango final: {self.df['Edad'].min():.0f} - {self.df['Edad'].max():.0f} años")
        
        self.log_limpieza.append(f"Edad: {inicial} faltantes, {outliers_bajos + outliers_altos} outliers corregidos")
        
    def limpiar_ubicacion(self):
        """Limpieza avanzada de Ciudad y País"""
        print("\n🌍 Limpiando ubicaciones...")
        
        # === LIMPIEZA DE CIUDAD ===
        inicial_ciudad = self.df['Ciudad'].isnull().sum()
        
        # Normalizar formato
        self.df['Ciudad'] = self.df['Ciudad'].astype(str).str.strip()
        
        # Reemplazar valores inválidos
        valores_invalidos = ['???', 'nan', 'None', '']
        self.df.loc[self.df['Ciudad'].isin(valores_invalidos), 'Ciudad'] = np.nan
        
        # Normalizar mayúsculas/minúsculas (Title Case)
        self.df['Ciudad'] = self.df['Ciudad'].str.title()
        
        # Eliminar acentos para normalización
        self.df['Ciudad_Normalizada'] = self.df['Ciudad'].apply(
            lambda x: unidecode(x) if pd.notna(x) else np.nan
        )
        
        ciudades_limpias = self.df['Ciudad'].nunique()
        
        # === LIMPIEZA DE PAÍS ===
        # Diccionario de normalización de países
        pais_mapping = {
            # Estados Unidos
            'USA': 'Estados Unidos',
            'usa': 'Estados Unidos',
            'EEUU': 'Estados Unidos',
            'United States': 'Estados Unidos',
            'Estados Unidos': 'Estados Unidos',
            
            # España
            'España': 'España',
            'españa': 'España',
            'Spain': 'España',
            'ESPAÑA': 'España',
            
            # México
            'México': 'México',
            'mexico': 'México',
            'MÉXICO': 'México',
            'Mexico': 'México',
            
            # Chile
            'Chile': 'Chile',
            'chile': 'Chile',
            'CHILE': 'Chile',
            
            # Argentina
            'Argentina': 'Argentina',
            'argentina': 'Argentina',
            'ARGENTINA': 'Argentina',
            
            # Colombia
            'Colombia': 'Colombia',
            'colombia': 'Colombia',
            'COLOMBIA': 'Colombia',
            
            # Perú
            'Perú': 'Perú',
            'Peru': 'Perú',
            'peru': 'Perú',
            'PERÚ': 'Perú'
        }
        
        self.df['País'] = self.df['País'].str.strip()
        self.df['País'] = self.df['País'].map(pais_mapping).fillna(self.df['País'])
        
        paises_unicos = self.df['País'].nunique()
        
        print(f"   ✓ Ciudades normalizadas: {ciudades_limpias} únicas")
        print(f"   ✓ Países normalizados: {paises_unicos} únicos")
        print(f"   ✓ Distribución de países:")
        print(self.df['País'].value_counts().head(10).to_string())
        
        self.log_limpieza.append(f"Ubicación: {ciudades_limpias} ciudades, {paises_unicos} países")
        
    def limpiar_salario(self):
        """Limpieza avanzada de salarios"""
        print("\n💰 Limpiando salarios...")
        
        inicial_nulos = self.df['Salario_Actual_USD'].isnull().sum()
        
        # Función de limpieza de salario
        def limpiar_salario_valor(val):
            if pd.isna(val):
                return np.nan
            
            # Convertir a string y limpiar
            val = str(val).upper()
            
            # Remover textos comunes
            val = val.replace('USD', '').replace('US$', '').replace('$', '')
            val = val.replace(',', '').replace('.', '').replace(' ', '')
            
            # Extraer solo números
            numeros = re.findall(r'\d+', val)
            if numeros:
                try:
                    return float(''.join(numeros))
                except:
                    return np.nan
            return np.nan
        
        # Aplicar limpieza
        self.df['Salario_Actual_USD'] = self.df['Salario_Actual_USD'].apply(limpiar_salario_valor)
        
        # Identificar outliers extremos
        Q1 = self.df['Salario_Actual_USD'].quantile(0.25)
        Q3 = self.df['Salario_Actual_USD'].quantile(0.75)
        IQR = Q3 - Q1
        
        limite_inferior = Q1 - 3 * IQR
        limite_superior = Q3 + 3 * IQR
        
        outliers = ((self.df['Salario_Actual_USD'] < limite_inferior) | 
                    (self.df['Salario_Actual_USD'] > limite_superior)).sum()
        
        # Imputación estratificada por País y Área de trabajo
        for pais in self.df['País'].unique():
            for area in self.df['Área_Trabajo_Actual'].unique():
                mask = (self.df['País'] == pais) & (self.df['Área_Trabajo_Actual'] == area)
                mediana_grupo = self.df.loc[mask, 'Salario_Actual_USD'].median()
                
                if pd.notna(mediana_grupo):
                    self.df.loc[mask & self.df['Salario_Actual_USD'].isna(), 
                               'Salario_Actual_USD'] = mediana_grupo
        
        # Imputación global para faltantes restantes
        mediana_global = self.df['Salario_Actual_USD'].median()
        self.df['Salario_Actual_USD'].fillna(mediana_global, inplace=True)
        
        final_nulos = self.df['Salario_Actual_USD'].isnull().sum()
        
        print(f"   ✓ Valores limpiados: {len(self.df) - inicial_nulos}")
        print(f"   ✓ Outliers identificados: {outliers}")
        print(f"   ✓ Rango final: ${self.df['Salario_Actual_USD'].min():,.0f} - ${self.df['Salario_Actual_USD'].max():,.0f}")
        print(f"   ✓ Mediana: ${self.df['Salario_Actual_USD'].median():,.0f}")
        
        self.log_limpieza.append(f"Salario: {inicial_nulos} imputados, {outliers} outliers detectados")
        
    def limpiar_experiencia(self):
        """Limpieza de años de experiencia"""
        print("\n💼 Limpiando años de experiencia...")
        
        inicial = self.df['Años_Experiencia'].isnull().sum()
        
        # Convertir a numérico
        self.df['Años_Experiencia'] = pd.to_numeric(self.df['Años_Experiencia'], errors='coerce')
        
        # Imputar con 0 (sin experiencia)
        self.df['Años_Experiencia'].fillna(0, inplace=True)
        
        # Validar consistencia: experiencia <= edad - 18
        inconsistencias = 0
        for idx, row in self.df.iterrows():
            max_exp = row['Edad'] - 18
            if row['Años_Experiencia'] > max_exp:
                self.df.at[idx, 'Años_Experiencia'] = max(0, max_exp)
                inconsistencias += 1
        
        print(f"   ✓ Valores imputados: {inicial}")
        print(f"   ✓ Inconsistencias corregidas: {inconsistencias}")
        print(f"   ✓ Rango: {self.df['Años_Experiencia'].min():.0f} - {self.df['Años_Experiencia'].max():.0f} años")
        
        self.log_limpieza.append(f"Experiencia: {inicial} imputados, {inconsistencias} inconsistencias")
        
    def limpiar_nivel_educativo(self):
        """Normalizar nivel educativo"""
        print("\n🎓 Limpiando nivel educativo...")
        
        # Normalizar formato
        self.df['Nivel_Educativo'] = self.df['Nivel_Educativo'].str.strip().str.title()
        
        # Mapeo de equivalencias
        nivel_mapping = {
            'Pregrado': 'Pregrado',
            'Posgrado': 'Posgrado',
            'Técnico': 'Técnico',
            'Tecnólogo': 'Tecnólogo',
            'Autodidacta': 'Autodidacta'
        }
        
        self.df['Nivel_Educativo'] = self.df['Nivel_Educativo'].map(nivel_mapping).fillna(self.df['Nivel_Educativo'])
        
        print(f"   ✓ Niveles únicos: {self.df['Nivel_Educativo'].nunique()}")
        print(f"   ✓ Distribución:")
        print(self.df['Nivel_Educativo'].value_counts().to_string())
        
    def limpiar_area_trabajo(self):
        """Normalizar área de trabajo"""
        print("\n🔧 Limpiando área de trabajo...")
        
        area_mapping = {
            'BI/Analytics': 'BI_Analytics',
            'Data Science': 'Data_Science',
            'DevOps': 'DevOps',
            'Backend': 'Backend',
            'Frontend': 'Frontend',
            'Cloud': 'Cloud',
            'IA': 'IA',
            'Ciberseguridad': 'Ciberseguridad'
        }
        
        self.df['Área_Trabajo_Actual'] = self.df['Área_Trabajo_Actual'].str.strip()
        self.df['Área_Trabajo_Actual'] = self.df['Área_Trabajo_Actual'].map(area_mapping).fillna(
            self.df['Área_Trabajo_Actual']
        )
        
        print(f"   ✓ Áreas únicas: {self.df['Área_Trabajo_Actual'].nunique()}")
        print(f"   ✓ Distribución:")
        print(self.df['Área_Trabajo_Actual'].value_counts().to_string())
        
    def limpiar_tecnologias(self):
        """Limpieza de lenguajes, frameworks y certificaciones"""
        print("\n⚙️ Limpiando tecnologías...")
        
        def normalizar_lista(val):
            """Normalizar listas separadas por |"""
            if pd.isna(val) or val in ['None', 'none', '']:
                return ''
            
            # Dividir por pipe
            items = str(val).split('|')
            # Limpiar espacios y convertir a minúsculas
            items = [item.strip().lower() for item in items if item.strip()]
            # Eliminar duplicados y ordenar
            items = sorted(set(items))
            
            return '|'.join(items)
        
        # Aplicar a cada columna de tecnologías
        self.df['Lenguajes_Dominio'] = self.df['Lenguajes_Dominio'].apply(normalizar_lista)
        self.df['Frameworks_Dominio'] = self.df['Frameworks_Dominio'].apply(normalizar_lista)
        self.df['Certificaciones'] = self.df['Certificaciones'].apply(normalizar_lista)
        
        # Estadísticas
        total_lenguajes = sum([len(x.split('|')) if x else 0 for x in self.df['Lenguajes_Dominio']])
        total_frameworks = sum([len(x.split('|')) if x else 0 for x in self.df['Frameworks_Dominio']])
        total_certs = sum([len(x.split('|')) if x else 0 for x in self.df['Certificaciones']])
        
        print(f"   ✓ Lenguajes normalizados: {total_lenguajes} menciones")
        print(f"   ✓ Frameworks normalizados: {total_frameworks} menciones")
        print(f"   ✓ Certificaciones normalizadas: {total_certs} menciones")
        
        self.log_limpieza.append(f"Tecnologías: {total_lenguajes} lenguajes, {total_frameworks} frameworks, {total_certs} certificaciones")
        
    def eliminar_duplicados(self):
        """Eliminar registros duplicados"""
        print("\n🔍 Buscando duplicados...")
        
        inicial = len(self.df)
        self.df.drop_duplicates(subset=['ID_Persona'], keep='first', inplace=True)
        eliminados = inicial - len(self.df)
        
        print(f"   ✓ Duplicados eliminados: {eliminados}")
        self.log_limpieza.append(f"Duplicados eliminados: {eliminados}")
        
    def generar_reporte(self):
        """Generar reporte de limpieza"""
        print("\n" + "="*80)
        print("📊 REPORTE DE LIMPIEZA")
        print("="*80)
        
        print("\n📋 RESUMEN:")
        for log in self.log_limpieza:
            print(f"   • {log}")
        
        print("\n✅ CALIDAD DE DATOS FINAL:")
        print(f"   • Registros: {len(self.df)}")
        print(f"   • Columnas: {len(self.df.columns)}")
        print(f"   • Valores faltantes totales: {self.df.isnull().sum().sum()}")
        print(f"   • Completitud: {(1 - self.df.isnull().sum().sum() / (len(self.df) * len(self.df.columns))) * 100:.2f}%")
        
        print("\n🔢 VALORES FALTANTES POR COLUMNA:")
        faltantes = self.df.isnull().sum()
        faltantes = faltantes[faltantes > 0].sort_values(ascending=False)
        if len(faltantes) > 0:
            for col, cant in faltantes.items():
                pct = (cant / len(self.df)) * 100
                print(f"   • {col}: {cant} ({pct:.2f}%)")
        else:
            print("   ✓ No hay valores faltantes")
        
        print("="*80)
        
    def guardar_datos(self, output_file='../data/skill_profiles_limpio.csv'):
        """Guardar datos limpios"""
        print(f"\n💾 Guardando datos limpios en '{output_file}'...")
        self.df.to_csv(output_file, index=False)
        print("✅ Datos guardados exitosamente")
        
    def ejecutar_limpieza_completa(self, output_file='../data/skill_profiles_limpio.csv'):
        """Ejecutar todas las limpiezas"""
        print("\n" + "="*80)
        print("🚀 INICIANDO LIMPIEZA AVANZADA")
        print("="*80)
        
        self.cargar_datos()
        self.limpiar_identificadores()
        self.limpiar_edad()
        self.limpiar_ubicacion()
        self.limpiar_salario()
        self.limpiar_experiencia()
        self.limpiar_nivel_educativo()
        self.limpiar_area_trabajo()
        self.limpiar_tecnologias()
        self.eliminar_duplicados()
        self.generar_reporte()
        self.guardar_datos(output_file)
        
        print("\n✅ LIMPIEZA COMPLETADA")
        print("="*80)
        
        return self.df

# === EJECUCIÓN PRINCIPAL ===
if __name__ == "__main__":
    # Crear instancia del limpiador
    limpiador = LimpiadorSkillProfiles('../data/skill_profiles.csv')
    
    # Ejecutar limpieza completa
    df_limpio = limpiador.ejecutar_limpieza_completa()
    
    print("\n✨ Archivo generado: skill_profiles_limpio.csv")
    print("📁 Ubicación: data/skill_profiles_limpio.csv")