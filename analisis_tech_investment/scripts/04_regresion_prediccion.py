import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

# Cargar datos
df = pd.read_csv('../data/tech_investment_metricas.csv')

print("="*60)
print("MODELOS DE REGRESIÓN")
print("="*60)

# Eliminar filas con valores nulos en variables clave
df_modelo = df.dropna(subset=['Inversión_USD', 'Participantes', 'Duración_Meses', 
                               'Satisfacción_Promedio', 'Año']).copy()

# Codificar variables categóricas
le_org = LabelEncoder()
le_area = LabelEncoder()

df_modelo['Organización_enc'] = le_org.fit_transform(df_modelo['Organización'])
df_modelo['Área_enc'] = le_area.fit_transform(df_modelo['Área_Tecnológica'])

print(f"\nRegistros disponibles para modelado: {len(df_modelo)}")

# ============================================
# MODELO 1: PREDECIR PARTICIPANTES
# ============================================
print("\n" + "="*60)
print("MODELO 1: PREDICCIÓN DE PARTICIPANTES")
print("="*60)

# Features y target
X_part = df_modelo[['Inversión_USD', 'Duración_Meses', 'Año', 'Organización_enc', 'Área_enc']]
y_part = df_modelo['Participantes']

# Split
X_train, X_test, y_train, y_test = train_test_split(X_part, y_part, test_size=0.2, random_state=42)

# Entrenar modelos
lr_part = LinearRegression()
rf_part = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)

lr_part.fit(X_train, y_train)
rf_part.fit(X_train, y_train)

# Predicciones
y_pred_lr = lr_part.predict(X_test)
y_pred_rf = rf_part.predict(X_test)

# Métricas
print("\n📊 REGRESIÓN LINEAL:")
print(f"  R²: {r2_score(y_test, y_pred_lr):.4f}")
print(f"  MAE: {mean_absolute_error(y_test, y_pred_lr):.2f}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_test, y_pred_lr)):.2f}")

print("\n🌲 RANDOM FOREST:")
print(f"  R²: {r2_score(y_test, y_pred_rf):.4f}")
print(f"  MAE: {mean_absolute_error(y_test, y_pred_rf):.2f}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_test, y_pred_rf)):.2f}")

# Importancia de features (Random Forest)
importancias = pd.DataFrame({
    'Feature': X_part.columns,
    'Importancia': rf_part.feature_importances_
}).sort_values('Importancia', ascending=False)

print("\n🔍 IMPORTANCIA DE VARIABLES:")
print(importancias)

# Gráfico de predicciones
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.scatter(y_test, y_pred_lr, alpha=0.6, color='blue')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Participantes Reales')
plt.ylabel('Participantes Predichos')
plt.title('Regresión Lineal')
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.scatter(y_test, y_pred_rf, alpha=0.6, color='green')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Participantes Reales')
plt.ylabel('Participantes Predichos')
plt.title('Random Forest')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('../resultados/graficos/prediccion_participantes.png', dpi=300, bbox_inches='tight')
print("\n✅ Gráfico guardado: resultados/graficos/prediccion_participantes.png")

# ============================================
# MODELO 2: PREDECIR SATISFACCIÓN
# ============================================
print("\n" + "="*60)
print("MODELO 2: PREDICCIÓN DE SATISFACCIÓN")
print("="*60)

X_sat = df_modelo[['Inversión_USD', 'Participantes', 'Duración_Meses', 'Año', 'Organización_enc', 'Área_enc']]
y_sat = df_modelo['Satisfacción_Promedio']

X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_sat, y_sat, test_size=0.2, random_state=42)

lr_sat = LinearRegression()
rf_sat = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)

lr_sat.fit(X_train_s, y_train_s)
rf_sat.fit(X_train_s, y_train_s)

y_pred_lr_s = lr_sat.predict(X_test_s)
y_pred_rf_s = rf_sat.predict(X_test_s)

print("\n📊 REGRESIÓN LINEAL:")
print(f"  R²: {r2_score(y_test_s, y_pred_lr_s):.4f}")
print(f"  MAE: {mean_absolute_error(y_test_s, y_pred_lr_s):.4f}")

print("\n🌲 RANDOM FOREST:")
print(f"  R²: {r2_score(y_test_s, y_pred_rf_s):.4f}")
print(f"  MAE: {mean_absolute_error(y_test_s, y_pred_rf_s):.4f}")

# Guardar modelos (opcional)
import pickle

with open('../resultados/modelos/rf_participantes.pkl', 'wb') as f:
    pickle.dump(rf_part, f)

with open('../resultados/modelos/rf_satisfaccion.pkl', 'wb') as f:
    pickle.dump(rf_sat, f)

print("\n✅ Modelos guardados en: resultados/modelos/")

plt.show()