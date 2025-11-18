import pandas as pd
import numpy as np
import re

# Cargar dataset
df = pd.read_csv('../data/tech_investment.csv')

print("="*60)
print("LIMPIEZA DE DATOS - TECH INVESTMENT")
print("="*60)

# Información básica
print(f"\nTotal de registros: {len(df)}")
print(f"Columnas: {df.columns.tolist()}")

# Verificar duplicados
duplicados = df.duplicated(subset=['ID_Programa']).sum()
print(f"\nRegistros duplicados: {duplicados}")

# Eliminar duplicados si existen
df = df.drop_duplicates(subset=['ID_Programa'], keep='first')

# 1. LIMPIAR INVERSIÓN (quitar símbolos $, USD, comas, puntos)
def limpiar_inversion(valor):
    if pd.isna(valor):
        return np.nan
    valor_str = str(valor)
    # Quitar símbolos y texto
    valor_limpio = re.sub(r'[^\d.]', '', valor_str)
    try:
        return float(valor_limpio)
    except:
        return np.nan

df['Inversión_USD'] = df['Inversión_USD'].apply(limpiar_inversion)

# 2. LIMPIAR CIUDAD (normalizar mayúsculas/minúsculas)
df['Ciudad'] = df['Ciudad'].str.strip().str.title()
df['Ciudad'] = df['Ciudad'].replace({'???': np.nan, '': np.nan})

# 3. LIMPIAR PAÍS
df['País'] = df['País'].str.strip()
df['País'] = df['País'].replace({'???': np.nan, '': np.nan})

# 4. NORMALIZAR ÁREA TECNOLÓGICA
# "IA" e "Inteligencia Artificial" son lo mismo
df['Área_Tecnológica'] = df['Área_Tecnológica'].replace({
    'Inteligencia Artificial': 'IA'
})

# 5. VALORES NULOS
print("\n📊 ANÁLISIS DE VALORES NULOS:")
print(df.isnull().sum())

# Imputar participantes con la mediana si hay valores faltantes
if df['Participantes'].isnull().sum() > 0:
    mediana_participantes = df['Participantes'].median()
    df['Participantes'].fillna(mediana_participantes, inplace=True)
    print(f"\n✅ Participantes faltantes imputados con mediana: {mediana_participantes}")

# 6. VALIDAR RANGOS LÓGICOS
print("\n🔍 VALIDACIÓN DE DATOS:")

# Inversiones anormalmente bajas (posibles errores)
inversiones_bajas = df[df['Inversión_USD'] < 10000]
print(f"  - Inversiones < $10,000: {len(inversiones_bajas)} registros")
print(inversiones_bajas[['ID_Programa', 'Organización', 'Inversión_USD', 'Participantes']])

# Satisfacción fuera de rango (debe estar entre 1-5)
satisfaccion_invalida = df[(df['Satisfacción_Promedio'] < 1) | (df['Satisfacción_Promedio'] > 5)]
print(f"  - Satisfacción fuera de rango [1-5]: {len(satisfaccion_invalida)} registros")

# 7. CREAR COLUMNAS ADICIONALES
df['Costo_Por_Participante'] = df['Inversión_USD'] / df['Participantes']

# Guardar dataset limpio
df.to_csv('../data/tech_investment_limpio.csv', index=False)
print("\n✅ Dataset limpio guardado en: data/tech_investment_limpio.csv")

# Resumen final
print("\n" + "="*60)
print("RESUMEN FINAL")
print("="*60)
print(f"Total de registros después de limpieza: {len(df)}")
print(f"\nEstadísticas de inversión:")
print(df['Inversión_USD'].describe())