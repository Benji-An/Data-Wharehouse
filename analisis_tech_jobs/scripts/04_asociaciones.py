import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# Cargar datos
df = pd.read_csv('../data/tech_jobs_limpio.csv')

print("=" * 50)
print("ANÁLISIS DE REGLAS DE ASOCIACIÓN")
print("=" * 50)

# Crear transacciones (cada fila es una "canasta" de características)
transacciones = []

for _, row in df.iterrows():
    items = []
    if pd.notna(row['Lenguaje']):
        items.append(f"Lang_{row['Lenguaje']}")
    if pd.notna(row['Framework']):
        items.append(f"Frame_{row['Framework']}")
    if pd.notna(row['Modalidad']):
        items.append(f"Mod_{row['Modalidad']}")
    if pd.notna(row['Nivel_Seniority']):
        items.append(f"Sen_{row['Nivel_Seniority']}")
    
    if items:  # Solo agregar si hay items
        transacciones.append(items)

# Codificar transacciones
te = TransactionEncoder()
te_array = te.fit(transacciones).transform(transacciones)
df_encoded = pd.DataFrame(te_array, columns=te.columns_)

# Encontrar itemsets frecuentes
frequent_itemsets = apriori(df_encoded, min_support=0.03, use_colnames=True)

if len(frequent_itemsets) > 0:
    print(f"\n✅ Se encontraron {len(frequent_itemsets)} combinaciones frecuentes\n")
    
    # Generar reglas de asociación
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.5)
    
    if len(rules) > 0:
        # Ordenar por lift
        rules_sorted = rules.sort_values('lift', ascending=False)
        
        print("🔍 TOP 10 REGLAS MÁS INTERESANTES:\n")
        print(rules_sorted[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(10).to_string())
        
        # Guardar reglas
        rules_sorted.to_csv('../resultados/reglas_asociacion.csv', index=False)
        print("\n✅ Reglas guardadas: resultados/reglas_asociacion.csv")
    else:
        print("⚠️ No se encontraron reglas con la confianza mínima especificada")
else:
    print("⚠️ No se encontraron itemsets frecuentes. Intenta reducir el min_support")