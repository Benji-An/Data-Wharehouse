"""
Script 2: Normalización y Creación de Features
Objetivo: Transformar variables categóricas y crear features para ML
Autor: Sistema ETL SkillProfiles
Fecha: 2025-11-17
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

class NormalizadorFeatures:
    """Clase para normalización y creación de features"""
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.df = None
        self.encoders = {}
        self.scalers = {}
        self.log_features = []
        
    def cargar_datos(self):
        """Cargar datos limpios"""
        print("📂 Cargando datos limpios...")
        self.df = pd.read_csv(self.input_file)
        print(f"✅ Datos cargados: {self.df.shape[0]} registros")
        self.log_features.append(f"Datos cargados: {self.df.shape}")
        
    def crear_features_demograficas(self):
        """Crear features demográficas derivadas"""
        print("\n👥 Creando features demográficas...")
        
        # 1. Rangos de Edad
        self.df['Rango_Edad'] = pd.cut(
            self.df['Edad'],
            bins=[0, 25, 30, 35, 40, 45, 100],
            labels=['18-25', '26-30', '31-35', '36-40', '41-45', '46+']
        )
        
        # 2. Generación laboral
        def categorizar_generacion(edad):
            if edad <= 27:
                return 'Gen_Z'
            elif edad <= 42:
                return 'Millennial'
            elif edad <= 57:
                return 'Gen_X'
            else:
                return 'Boomer'
        
        self.df['Generacion'] = self.df['Edad'].apply(categorizar_generacion)
        
        # 3. Región geográfica
        region_mapping = {
            'Estados Unidos': 'Norteamerica',
            'México': 'Latinoamerica',
            'Chile': 'Latinoamerica',
            'Argentina': 'Latinoamerica',
            'Colombia': 'Latinoamerica',
            'Perú': 'Latinoamerica',
            'España': 'Europa'
        }
        self.df['Region'] = self.df['País'].map(region_mapping)
        
        # 4. País de alto ingreso (basado en salarios promedio)
        paises_alto_ingreso = ['Estados Unidos', 'España']
        self.df['Pais_Alto_Ingreso'] = self.df['País'].isin(paises_alto_ingreso).astype(int)
        
        print(f"   ✓ Rango_Edad: {self.df['Rango_Edad'].nunique()} categorías")
        print(f"   ✓ Generación: {self.df['Generacion'].value_counts().to_dict()}")
        print(f"   ✓ Región: {self.df['Region'].value_counts().to_dict()}")
        
        self.log_features.append("Features demográficas: 4 nuevas variables")
        
    def crear_features_experiencia(self):
        """Crear features de experiencia profesional"""
        print("\n💼 Creando features de experiencia...")
        
        # 1. Nivel de seniority
        def categorizar_seniority(exp):
            if exp == 0:
                return 'Sin_Experiencia'
            elif exp <= 2:
                return 'Junior'
            elif exp <= 5:
                return 'Mid-Level'
            elif exp <= 8:
                return 'Senior'
            else:
                return 'Expert'
        
        self.df['Nivel_Seniority'] = self.df['Años_Experiencia'].apply(categorizar_seniority)
        
        # 2. Ratio experiencia/edad
        self.df['Ratio_Exp_Edad'] = self.df['Años_Experiencia'] / (self.df['Edad'] - 18)
        self.df['Ratio_Exp_Edad'] = self.df['Ratio_Exp_Edad'].fillna(0)
        self.df['Ratio_Exp_Edad'] = self.df['Ratio_Exp_Edad'].clip(0, 1)
        
        # 3. Inicio de carrera (edad estimada)
        self.df['Edad_Inicio_Carrera'] = self.df['Edad'] - self.df['Años_Experiencia']
        
        # 4. Carrera temprana vs tardía
        self.df['Carrera_Temprana'] = (self.df['Edad_Inicio_Carrera'] <= 22).astype(int)
        
        print(f"   ✓ Nivel_Seniority: {self.df['Nivel_Seniority'].value_counts().to_dict()}")
        print(f"   ✓ Ratio_Exp_Edad promedio: {self.df['Ratio_Exp_Edad'].mean():.2f}")
        print(f"   ✓ Edad inicio carrera promedio: {self.df['Edad_Inicio_Carrera'].mean():.1f} años")
        
        self.log_features.append("Features experiencia: 4 nuevas variables")
        
    def crear_features_educacion(self):
        """Crear features de educación"""
        print("\n🎓 Creando features de educación...")
        
        # 1. Nivel educativo numérico (ordinales)
        nivel_orden = {
            'Autodidacta': 1,
            'Técnico': 2,
            'Tecnólogo': 3,
            'Pregrado': 4,
            'Posgrado': 5
        }
        self.df['Nivel_Educativo_Num'] = self.df['Nivel_Educativo'].map(nivel_orden)
        
        # 2. Educación formal vs autodidacta
        self.df['Educacion_Formal'] = (self.df['Nivel_Educativo'] != 'Autodidacta').astype(int)
        
        # 3. Educación avanzada (posgrado)
        self.df['Educacion_Avanzada'] = (self.df['Nivel_Educativo'] == 'Posgrado').astype(int)
        
        print(f"   ✓ Distribución nivel educativo numérico:")
        print(f"      {self.df['Nivel_Educativo_Num'].value_counts().sort_index().to_dict()}")
        print(f"   ✓ Educación formal: {self.df['Educacion_Formal'].mean()*100:.1f}%")
        print(f"   ✓ Educación avanzada: {self.df['Educacion_Avanzada'].mean()*100:.1f}%")
        
        self.log_features.append("Features educación: 3 nuevas variables")
        
    def crear_features_salario(self):
        """Crear features de salario"""
        print("\n💰 Creando features de salario...")
        
        # 1. Rangos de salario (cuartiles)
        self.df['Rango_Salario'] = pd.qcut(
            self.df['Salario_Actual_USD'],
            q=4,
            labels=['Bajo', 'Medio-Bajo', 'Medio-Alto', 'Alto'],
            duplicates='drop'
        )
        
        # 2. Salario por región (Z-score dentro de cada región)
        self.df['Salario_Z_Score_Region'] = self.df.groupby('Region')['Salario_Actual_USD'].transform(
            lambda x: (x - x.mean()) / x.std()
        )
        
        # 3. Salario por área de trabajo (Z-score)
        self.df['Salario_Z_Score_Area'] = self.df.groupby('Área_Trabajo_Actual')['Salario_Actual_USD'].transform(
            lambda x: (x - x.mean()) / x.std()
        )
        
        # 4. Salario por año de experiencia
        self.df['Salario_Por_Exp'] = self.df['Salario_Actual_USD'] / (self.df['Años_Experiencia'] + 1)
        
        # 5. Categoría de salario competitivo
        mediana_salario = self.df.groupby(['País', 'Área_Trabajo_Actual'])['Salario_Actual_USD'].transform('median')
        self.df['Salario_Competitivo'] = (self.df['Salario_Actual_USD'] >= mediana_salario).astype(int)
        
        print(f"   ✓ Rangos de salario: {self.df['Rango_Salario'].value_counts().to_dict()}")
        print(f"   ✓ Salario por experiencia promedio: ${self.df['Salario_Por_Exp'].mean():,.0f}")
        print(f"   ✓ Salarios competitivos: {self.df['Salario_Competitivo'].mean()*100:.1f}%")
        
        self.log_features.append("Features salario: 5 nuevas variables")
        
    def extraer_features_tecnologicas(self):
        """Extraer features de tecnologías (lenguajes, frameworks, certificaciones)"""
        print("\n⚙️ Extrayendo features tecnológicas...")
        
        # === LENGUAJES ===
        # Contar lenguajes por persona
        self.df['Num_Lenguajes'] = self.df['Lenguajes_Dominio'].apply(
            lambda x: len(x.split('|')) if x else 0
        )
        
        # Extraer todos los lenguajes únicos
        all_languages = []
        for langs in self.df['Lenguajes_Dominio'].dropna():
            if langs:
                all_languages.extend(langs.split('|'))
        
        language_counts = Counter(all_languages)
        top_languages = [lang for lang, _ in language_counts.most_common(15)]
        
        # Crear columnas binarias para top lenguajes
        for lang in top_languages:
            col_name = f'Lang_{lang.title()}'
            self.df[col_name] = self.df['Lenguajes_Dominio'].apply(
                lambda x: 1 if x and lang in x else 0
            )
        
        print(f"   ✓ Top 15 lenguajes: {', '.join(top_languages)}")
        print(f"   ✓ Promedio lenguajes por persona: {self.df['Num_Lenguajes'].mean():.1f}")
        
        # === FRAMEWORKS ===
        self.df['Num_Frameworks'] = self.df['Frameworks_Dominio'].apply(
            lambda x: len(x.split('|')) if x else 0
        )
        
        all_frameworks = []
        for fws in self.df['Frameworks_Dominio'].dropna():
            if fws:
                all_frameworks.extend(fws.split('|'))
        
        framework_counts = Counter(all_frameworks)
        top_frameworks = [fw for fw, _ in framework_counts.most_common(10)]
        
        for fw in top_frameworks:
            col_name = f'FW_{fw.title()}'
            self.df[col_name] = self.df['Frameworks_Dominio'].apply(
                lambda x: 1 if x and fw in x else 0
            )
        
        print(f"   ✓ Top 10 frameworks: {', '.join(top_frameworks)}")
        print(f"   ✓ Promedio frameworks por persona: {self.df['Num_Frameworks'].mean():.1f}")
        
        # === CERTIFICACIONES ===
        self.df['Num_Certificaciones'] = self.df['Certificaciones'].apply(
    lambda x: len(str(x).split('|')) if pd.notna(x) and str(x).strip() and str(x) != 'nan' else 0
)

        self.df['Tiene_Certificacion'] = (self.df['Num_Certificaciones'] > 0).astype(int)

        # Certificaciones específicas importantes
        cert_importantes = ['aws ccp', 'azure fundamentals', 'gcp ace', 'scrum master', 'cisco ccna']

        # FIX 2: Aquí está el segundo error
        for cert in cert_importantes:
            col_name = f'Cert_{cert.replace(" ", "_").title()}'
            self.df[col_name] = self.df['Certificaciones'].apply(
                lambda x: 1 if pd.notna(x) and cert in str(x).lower() else 0  # ← CORRECCIÓN AQUÍ
            )

        print(f"   ✓ Personas con certificaciones: {self.df['Tiene_Certificacion'].mean()*100:.1f}%")
        print(f"   ✓ Promedio certificaciones: {self.df['Num_Certificaciones'].mean():.1f}")

        
        # === FEATURES COMPUESTAS ===
        # Índice de versatilidad tecnológica
        self.df['Versatilidad_Tech'] = self.df['Num_Lenguajes'] + self.df['Num_Frameworks']
        
        # Perfil especialista vs generalista
        def categorizar_perfil_tech(row):
            if row['Versatilidad_Tech'] <= 2:
                return 'Especialista'
            elif row['Versatilidad_Tech'] <= 4:
                return 'Balanceado'
            else:
                return 'Generalista'
        
        self.df['Perfil_Tech'] = self.df.apply(categorizar_perfil_tech, axis=1)
        
        # Stack completo (frontend + backend + base de datos)
        frontend_langs = ['javascript', 'typescript']
        backend_langs = ['python', 'java', 'c#', 'go', 'php']
        
        self.df['Es_Frontend'] = self.df['Lenguajes_Dominio'].apply(
            lambda x: any(lang in x for lang in frontend_langs) if x else False
        ).astype(int)
        
        self.df['Es_Backend'] = self.df['Lenguajes_Dominio'].apply(
            lambda x: any(lang in x for lang in backend_langs) if x else False
        ).astype(int)
        
        self.df['Es_Fullstack'] = ((self.df['Es_Frontend'] == 1) & (self.df['Es_Backend'] == 1)).astype(int)
        
        print(f"   ✓ Perfil tecnológico: {self.df['Perfil_Tech'].value_counts().to_dict()}")
        print(f"   ✓ Fullstack developers: {self.df['Es_Fullstack'].mean()*100:.1f}%")
        
        self.log_features.append(f"Features tecnológicas: {15 + 10 + 5 + 6} variables (lenguajes, frameworks, certs, compuestas)")
        
    def crear_features_area_trabajo(self):
        """Crear features del área de trabajo"""
        print("\n🔧 Creando features de área de trabajo...")
        
        # One-hot encoding de áreas
        areas = self.df['Área_Trabajo_Actual'].unique()
        
        for area in areas:
            col_name = f'Area_{area}'
            self.df[col_name] = (self.df['Área_Trabajo_Actual'] == area).astype(int)
        
        # Clasificación de áreas
        areas_data = ['Data_Science', 'BI_Analytics', 'IA']
        areas_dev = ['Backend', 'Frontend', 'DevOps']
        areas_infra = ['Cloud', 'Ciberseguridad', 'DevOps']
        
        self.df['Es_Rol_Data'] = self.df['Área_Trabajo_Actual'].isin(areas_data).astype(int)
        self.df['Es_Rol_Dev'] = self.df['Área_Trabajo_Actual'].isin(areas_dev).astype(int)
        self.df['Es_Rol_Infra'] = self.df['Área_Trabajo_Actual'].isin(areas_infra).astype(int)
        
        print(f"   ✓ Áreas únicas: {len(areas)}")
        print(f"   ✓ Roles Data: {self.df['Es_Rol_Data'].mean()*100:.1f}%")
        print(f"   ✓ Roles Dev: {self.df['Es_Rol_Dev'].mean()*100:.1f}%")
        print(f"   ✓ Roles Infra: {self.df['Es_Rol_Infra'].mean()*100:.1f}%")
        
        self.log_features.append(f"Features área trabajo: {len(areas) + 3} variables")
        
    def codificar_variables_categoricas(self):
        """Codificar variables categóricas para ML"""
        print("\n🏷️ Codificando variables categóricas...")
        
        # Label Encoding para variables ordinales
        cat_columns_label = ['Rango_Edad', 'Rango_Salario', 'Nivel_Seniority', 
                             'Generacion', 'Perfil_Tech']
        
        for col in cat_columns_label:
            if col in self.df.columns:
                le = LabelEncoder()
                self.df[f'{col}_Encoded'] = le.fit_transform(self.df[col].astype(str))
                self.encoders[col] = le
                print(f"   ✓ {col} codificado ({len(le.classes_)} clases)")
        
        self.log_features.append(f"Variables codificadas: {len(cat_columns_label)}")
        
    def escalar_variables_numericas(self):
        """Escalar variables numéricas"""
        print("\n📊 Escalando variables numéricas...")
        
        # Variables a escalar
        numeric_columns = ['Edad', 'Años_Experiencia', 'Salario_Actual_USD',
                          'Num_Lenguajes', 'Num_Frameworks', 'Num_Certificaciones',
                          'Versatilidad_Tech', 'Ratio_Exp_Edad', 'Salario_Por_Exp']
        
        # StandardScaler (media 0, std 1)
        scaler_std = StandardScaler()
        for col in numeric_columns:
            if col in self.df.columns:
                self.df[f'{col}_Scaled'] = scaler_std.fit_transform(self.df[[col]])
        
        # MinMaxScaler (rango 0-1)
        scaler_minmax = MinMaxScaler()
        for col in numeric_columns:
            if col in self.df.columns:
                self.df[f'{col}_Normalized'] = scaler_minmax.fit_transform(self.df[[col]])
        
        self.scalers['standard'] = scaler_std
        self.scalers['minmax'] = scaler_minmax
        
        print(f"   ✓ {len(numeric_columns)} variables escaladas (StandardScaler y MinMaxScaler)")
        self.log_features.append(f"Variables escaladas: {len(numeric_columns)}")
        
    def crear_features_interaccion(self):
        """Crear features de interacción"""
        print("\n🔗 Creando features de interacción...")
        
        # Interacciones importantes
        self.df['Exp_X_Educacion'] = self.df['Años_Experiencia'] * self.df['Nivel_Educativo_Num']
        self.df['Edad_X_Versatilidad'] = self.df['Edad'] * self.df['Versatilidad_Tech']
        self.df['Salario_X_Cert'] = self.df['Salario_Actual_USD'] * self.df['Num_Certificaciones']
        
        print(f"   ✓ 3 features de interacción creadas")
        self.log_features.append("Features interacción: 3 variables")
        
    def generar_resumen_features(self):
        """Generar resumen de todas las features creadas"""
        print("\n" + "="*80)
        print("📊 RESUMEN DE NORMALIZACIÓN Y FEATURES")
        print("="*80)
        
        print("\n📋 LOG DE TRANSFORMACIONES:")
        for log in self.log_features:
            print(f"   • {log}")
        
        print("\n✅ DATASET FINAL:")
        print(f"   • Registros: {len(self.df)}")
        print(f"   • Columnas totales: {len(self.df.columns)}")
        print(f"   • Columnas originales: 11")
        print(f"   • Nuevas features: {len(self.df.columns) - 11}")
        
        print("\n📈 TIPOS DE FEATURES CREADAS:")
        feature_types = {
            'Demográficas': 4,
            'Experiencia': 4,
            'Educación': 3,
            'Salario': 5,
            'Tecnológicas': 36,
            'Área trabajo': 11,
            'Codificadas': 5,
            'Escaladas': 18,
            'Interacción': 3
        }
        
        for tipo, cantidad in feature_types.items():
            print(f"   • {tipo}: {cantidad}")
        
        print(f"\n   TOTAL NUEVAS FEATURES: {sum(feature_types.values())}")
        
        print("\n🎯 FEATURES CLAVE PARA CLUSTERING:")
        features_ml = [
            'Edad', 'Años_Experiencia', 'Nivel_Educativo_Num',
            'Num_Lenguajes', 'Num_Frameworks', 'Num_Certificaciones',
            'Versatilidad_Tech', 'Salario_Actual_USD', 'Pais_Alto_Ingreso',
            'Es_Fullstack', 'Es_Rol_Data', 'Es_Rol_Dev', 'Es_Rol_Infra'
        ]
        print(f"   • Total features recomendadas: {len(features_ml)}")
        for feat in features_ml:
            if feat in self.df.columns:
                print(f"     ✓ {feat}")
        
        print("="*80)
        
    def guardar_datos(self, output_file='../data/skill_profiles_normalizado.csv'):
        """Guardar datos normalizados"""
        print(f"\n💾 Guardando datos normalizados en '{output_file}'...")
        self.df.to_csv(output_file, index=False)
        print("✅ Datos guardados exitosamente")
        
        # Guardar también info de features
        info_file = output_file.replace('.csv', '_features_info.txt')
        with open(info_file, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("INFORMACIÓN DE FEATURES\n")
            f.write("="*80 + "\n\n")
            f.write(f"Total columnas: {len(self.df.columns)}\n\n")
            f.write("COLUMNAS:\n")
            for i, col in enumerate(self.df.columns, 1):
                f.write(f"{i}. {col}\n")
        
        print(f"✅ Info de features guardada en '{info_file}'")
        
    def ejecutar_normalizacion_completa(self, output_file='../data/skill_profiles_normalizado.csv'):
        """Ejecutar normalización completa"""
        print("\n" + "="*80)
        print("🚀 INICIANDO NORMALIZACIÓN Y CREACIÓN DE FEATURES")
        print("="*80)
        
        self.cargar_datos()
        self.crear_features_demograficas()
        self.crear_features_experiencia()
        self.crear_features_educacion()
        self.crear_features_salario()
        self.extraer_features_tecnologicas()
        self.crear_features_area_trabajo()
        self.codificar_variables_categoricas()
        self.escalar_variables_numericas()
        self.crear_features_interaccion()
        self.generar_resumen_features()
        self.guardar_datos(output_file)
        
        print("\n✅ NORMALIZACIÓN COMPLETADA")
        print("="*80)
        
        return self.df

# === EJECUCIÓN PRINCIPAL ===
if __name__ == "__main__":
    # Crear instancia del normalizador
    normalizador = NormalizadorFeatures('../data/skill_profiles_limpio.csv')
    
    # Ejecutar normalización completa
    df_normalizado = normalizador.ejecutar_normalizacion_completa()
    
    print("\n✨ Archivos generados:")
    print("   📁 data/skill_profiles_normalizado.csv")
    print("   📁 data/skill_profiles_normalizado_features_info.txt")