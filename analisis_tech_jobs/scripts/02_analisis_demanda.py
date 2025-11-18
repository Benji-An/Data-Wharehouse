import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Cargar datos limpios
df = pd.read_csv('../data/tech_jobs_limpio.csv')

print("=" * 50)
print("ANÁLISIS DE DEMANDA")
print("=" * 50)

# 1. Lenguajes más demandados
print("\n📊 TOP 10 LENGUAJES MÁS DEMANDADOS:")
top_lenguajes = df['Lenguaje'].value_counts().head(10)
print(top_lenguajes)

plt.figure()
top_lenguajes.plot(kind='barh', color='steelblue')
plt.title('Top 10 Lenguajes Más Demandados')
plt.xlabel('Cantidad de Ofertas')
plt.tight_layout()
plt.savefig('../resultados/top_lenguajes.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/top_lenguajes.png")

# 2. Cargos más solicitados
print("\n💼 TOP 10 CARGOS MÁS SOLICITADOS:")
top_cargos = df['Cargo'].value_counts().head(10)
print(top_cargos)

plt.figure()
top_cargos.plot(kind='barh', color='coral')
plt.title('Top 10 Cargos Más Solicitados')
plt.xlabel('Cantidad de Ofertas')
plt.tight_layout()
plt.savefig('../resultados/top_cargos.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/top_cargos.png")

# 3. Salario promedio por cargo
print("\n💰 SALARIO PROMEDIO POR CARGO (Top 10):")
salario_cargo = df.groupby('Cargo')['Salario_Anual_USD'].mean().sort_values(ascending=False).head(10)
print(salario_cargo.round(2))

# 4. Modalidad de trabajo
print("\n🏠 DISTRIBUCIÓN POR MODALIDAD:")
modalidad_dist = df['Modalidad'].value_counts()
print(modalidad_dist)

plt.figure()
modalidad_dist.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Distribución por Modalidad de Trabajo')
plt.ylabel('')
plt.tight_layout()
plt.savefig('../resultados/modalidad_distribucion.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/modalidad_distribucion.png")

plt.show()