import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

# Cargar datos
df = pd.read_csv('../data/tech_investment_metricas.csv')

print("="*60)
print("ANÁLISIS INVERSIÓN-PARTICIPACIÓN")
print("="*60)

# 1. INVERSIÓN TOTAL POR ÁREA TECNOLÓGICA
print("\n💰 INVERSIÓN TOTAL POR ÁREA TECNOLÓGICA:")
inversion_area = df.groupby('Área_Tecnológica').agg({
    'Inversión_USD': 'sum',
    'Participantes': 'sum',
    'ID_Programa': 'count'
}).sort_values('Inversión_USD', ascending=False)
inversion_area.columns = ['Inversión_Total', 'Total_Participantes', 'Num_Programas']
inversion_area['Costo_Promedio_Participante'] = inversion_area['Inversión_Total'] / inversion_area['Total_Participantes']

print(inversion_area)

# Gráfico
plt.figure(figsize=(12, 6))
inversion_area['Inversión_Total'].plot(kind='barh', color='teal')
plt.title('Inversión Total por Área Tecnológica', fontsize=16, fontweight='bold')
plt.xlabel('Inversión Total (USD)', fontsize=12)
plt.ylabel('Área Tecnológica', fontsize=12)
plt.tight_layout()
plt.savefig('../resultados/graficos/inversion_por_area.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/graficos/inversion_por_area.png")

# 2. PARTICIPACIÓN POR AÑO
print("\n📅 EVOLUCIÓN DE PARTICIPACIÓN POR AÑO:")
participacion_anual = df.groupby('Año').agg({
    'Participantes': 'sum',
    'Inversión_USD': 'sum',
    'ID_Programa': 'count'
}).reset_index()
participacion_anual.columns = ['Año', 'Total_Participantes', 'Inversión_Total', 'Num_Programas']
print(participacion_anual)

# Gráfico doble eje
fig, ax1 = plt.subplots(figsize=(12, 6))

color = 'tab:blue'
ax1.set_xlabel('Año', fontsize=12)
ax1.set_ylabel('Total Participantes', color=color, fontsize=12)
ax1.plot(participacion_anual['Año'], participacion_anual['Total_Participantes'], 
         marker='o', color=color, linewidth=2, markersize=8)
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, alpha=0.3)

ax2 = ax1.twinx()
color = 'tab:red'
ax2.set_ylabel('Inversión Total (USD)', color=color, fontsize=12)
ax2.plot(participacion_anual['Año'], participacion_anual['Inversión_Total'], 
         marker='s', color=color, linewidth=2, markersize=8)
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Evolución de Participación e Inversión por Año', fontsize=16, fontweight='bold')
fig.tight_layout()
plt.savefig('../resultados/graficos/evolucion_anual.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/graficos/evolucion_anual.png")

# 3. INVERSIÓN POR ORGANIZACIÓN
print("\n🏢 TOP 10 ORGANIZACIONES POR INVERSIÓN:")
top_organizaciones = df.groupby('Organización')['Inversión_USD'].sum().sort_values(ascending=False).head(10)
print(top_organizaciones)

plt.figure(figsize=(12, 6))
top_organizaciones.plot(kind='barh', color='coral')
plt.title('Top 10 Organizaciones por Inversión Total', fontsize=16, fontweight='bold')
plt.xlabel('Inversión Total (USD)', fontsize=12)
plt.tight_layout()
plt.savefig('../resultados/graficos/top_organizaciones.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/graficos/top_organizaciones.png")

# 4. RELACIÓN INVERSIÓN vs PARTICIPANTES (Scatter)
plt.figure(figsize=(10, 6))
plt.scatter(df['Inversión_USD'], df['Participantes'], alpha=0.6, s=50, c='purple')
plt.xlabel('Inversión (USD)', fontsize=12)
plt.ylabel('Número de Participantes', fontsize=12)
plt.title('Relación Inversión vs Participantes', fontsize=16, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../resultados/graficos/scatter_inversion_participantes.png', dpi=300, bbox_inches='tight')
print("✅ Gráfico guardado: resultados/graficos/scatter_inversion_participantes.png")

plt.show()