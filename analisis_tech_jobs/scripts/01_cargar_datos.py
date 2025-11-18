import pandas as pd
import numpy as np

# Cargar el CSV
df = pd.read_csv('../data/tech_jobs.csv')

# Limpiar datos
print("=" * 50)
print("INFORMACIÓN DEL DATASET")
print("=" * 50)
print(f"\nTotal de registros: {len(df)}")
print(f"\nColumnas: {df.columns.tolist()}")
print(f"\nPrimeras filas:")
print(df.head())

# Verificar valores nulos
print(f"\n\nValores nulos por columna:")
print(df.isnull().sum())

# Limpiar salarios (quitar símbolos y convertir a número)
def limpiar_salario(salario):
    if pd.isna(salario):
        return np.nan
    salario_str = str(salario)
    # Quitar símbolos como $, USD, US$, comas, espacios
    salario_limpio = salario_str.replace('$', '').replace('USD', '').replace('US', '')
    salario_limpio = salario_limpio.replace(',', '').replace('.', '').strip()
    try:
        return float(salario_limpio)
    except:
        return np.nan

df['Salario_Anual_USD'] = df['Salario_Anual_USD'].apply(limpiar_salario)

# Guardar dataset limpio
df.to_csv('../data/tech_jobs_limpio.csv', index=False)
print("\n✅ Dataset limpio guardado en: data/tech_jobs_limpio.csv")