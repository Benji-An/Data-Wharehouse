import pandas as pd
import numpy as np

# Cargar datos limpios
df = pd.read_csv('../data/tech_investment_limpio.csv')

print("="*60)
print("CÁLCULO DE MÉTRICAS DERIVADAS")
print("="*60)

# 1. COSTO POR PARTICIPANTE
df['Costo_Por_Participante'] = df['Inversión_USD'] / df['Participantes']

# 2. INVERSIÓN POR MES DE DURACIÓN
df['Inversión_Por_Mes'] = df['Inversión_USD'] / df['Duración_Meses']

# 3. PARTICIPANTES POR MES
df['Participantes_Por_Mes'] = df['Participantes'] / df['Duración_Meses']

# 4. ROI EDUCATIVO (Fórmula: Satisfacción * Participantes / Inversión)
# Asume que mayor satisfacción y más participantes = mejor ROI
df['ROI_Educativo'] = (df['Satisfacción_Promedio'] * df['Participantes']) / (df['Inversión_USD'] / 10000)

# 5. CLASIFICACIÓN DE INVERSIÓN
def clasificar_inversion(monto):
    if monto < 50000:
        return 'Baja'
    elif monto < 100000:
        return 'Media'
    else:
        return 'Alta'

df['Nivel_Inversión'] = df['Inversión_USD'].apply(clasificar_inversion)

# 6. CLASIFICACIÓN DE SATISFACCIÓN
def clasificar_satisfaccion(score):
    if score < 3.5:
        return 'Baja'
    elif score < 4.2:
        return 'Media'
    else:
        return 'Alta'

df['Nivel_Satisfacción'] = df['Satisfacción_Promedio'].apply(clasificar_satisfaccion)

# ANÁLISIS DE MÉTRICAS
print("\n📊 ESTADÍSTICAS DE MÉTRICAS DERIVADAS:\n")

print("1. COSTO POR PARTICIPANTE:")
print(f"   Promedio: ${df['Costo_Por_Participante'].mean():,.2f}")
print(f"   Mediana: ${df['Costo_Por_Participante'].median():,.2f}")
print(f"   Mínimo: ${df['Costo_Por_Participante'].min():,.2f}")
print(f"   Máximo: ${df['Costo_Por_Participante'].max():,.2f}")

print("\n2. INVERSIÓN POR MES:")
print(f"   Promedio: ${df['Inversión_Por_Mes'].mean():,.2f}")

print("\n3. ROI EDUCATIVO:")
print(f"   Promedio: {df['ROI_Educativo'].mean():.2f}")
print(f"   Top 5 programas con mejor ROI:")
top_roi = df.nlargest(5, 'ROI_Educativo')[['ID_Programa', 'Organización', 'Área_Tecnológica', 'ROI_Educativo']]
print(top_roi)

print("\n4. DISTRIBUCIÓN POR NIVEL DE INVERSIÓN:")
print(df['Nivel_Inversión'].value_counts())

print("\n5. DISTRIBUCIÓN POR NIVEL DE SATISFACCIÓN:")
print(df['Nivel_Satisfacción'].value_counts())

# Guardar dataset con métricas
df.to_csv('../data/tech_investment_metricas.csv', index=False)
print("\n✅ Dataset con métricas guardado: data/tech_investment_metricas.csv")