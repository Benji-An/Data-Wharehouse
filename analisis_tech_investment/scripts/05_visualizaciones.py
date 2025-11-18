import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datos
df = pd.read_csv('../data/tech_investment_metricas.csv')

sns.set_palette("husl")

# 1. HEATMAP DE CORRELACIÓN
print("Generando heatmap de correlación...")

columnas_numericas = ['Inversión_USD', 'Participantes', 'Duración_Meses', 
                      'Satisfacción_Promedio', 'Costo_Por_Participante', 'ROI_Educativo']

plt.figure(figsize=(10, 8))
sns.heatmap(df[columnas_numericas].corr(), annot=True, cmap='coolwarm', 
            center=0, linewidths=1, fmt='.2f')
plt.title('Matriz de Correlación de Variables', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('../resultados/graficos/heatmap_correlacion.png', dpi=300, bbox_inches='tight')
print("✅ Heatmap guardado")

# 2. BOXPLOT: SATISFACCIÓN POR ÁREA
plt.figure(figsize=(12, 6))
df.boxplot(column='Satisfacción_Promedio', by='Área_Tecnológica', grid=False)
plt.suptitle('')
plt.title('Distribución de Satisfacción por Área Tecnológica', fontsize=14, fontweight='bold')
plt.xlabel('Área Tecnológica')
plt.ylabel('Satisfacción Promedio')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('../resultados/graficos/boxplot_satisfaccion.png', dpi=300, bbox_inches='tight')
print("✅ Boxplot guardado")

# 3. VIOLINPLOT: INVERSIÓN POR ORGANIZACIÓN (Top 5)
top5_org = df['Organización'].value_counts().head(5).index
df_top5 = df[df['Organización'].isin(top5_org)]

plt.figure(figsize=(12, 6))
sns.violinplot(data=df_top5, x='Organización', y='Inversión_USD', palette='muted')
plt.title('Distribución de Inversión - Top 5 Organizaciones', fontsize=14, fontweight='bold')
plt.xlabel('Organización')
plt.ylabel('Inversión (USD)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('../resultados/graficos/violin_inversion_org.png', dpi=300, bbox_inches='tight')
print("✅ Violinplot guardado")

# 4. SCATTERPLOT CON TENDENCIA
plt.figure(figsize=(10, 6))
sns.regplot(data=df, x='Inversión_USD', y='Satisfacción_Promedio', 
            scatter_kws={'alpha':0.5}, line_kws={'color':'red', 'linewidth':2})
plt.title('Relación Inversión vs Satisfacción', fontsize=14, fontweight='bold')
plt.xlabel('Inversión (USD)')
plt.ylabel('Satisfacción Promedio')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../resultados/graficos/scatter_inversion_satisfaccion.png', dpi=300, bbox_inches='tight')
print("✅ Scatter guardado")

plt.show()

print("\n🎉 ¡Todas las visualizaciones generadas exitosamente!")