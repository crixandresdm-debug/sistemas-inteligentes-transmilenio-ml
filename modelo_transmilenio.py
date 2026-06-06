import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
import joblib

print("Cargando datos...")
df = pd.read_csv('transmilenio_dataset.csv')

# Codificar variables categóricas
le_origen = LabelEncoder()
le_destino = LabelEncoder()
le_dia = LabelEncoder()
le_cong = LabelEncoder()

df['origen_enc'] = le_origen.fit_transform(df['origen'])
df['destino_enc'] = le_destino.fit_transform(df['destino'])
df['dia_semana_enc'] = le_dia.fit_transform(df['dia_semana'])
df['congestion_enc'] = le_cong.fit_transform(df['congestion'])

# Features y Target
X = df[['origen_enc', 'destino_enc', 'hora', 'dia_semana_enc', 
        'es_festivo', 'congestion_enc', 'distancia_km']]
y = df['tiempo_viaje_min']

# Dividir datos
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Entrenar
print("Entrenando modelo Random Forest...")
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Evaluar
y_pred = model.predict(X_test)
print(f"\n📊 Resultados del modelo:")
print(f"Error promedio (MAE): {mean_absolute_error(y_test, y_pred):.2f} minutos")
print(f"Precisión (R²): {r2_score(y_test, y_pred):.4f}")

# Guardar modelo y encoders
joblib.dump(model, 'modelo_tiempo_viaje.pkl')
joblib.dump(le_origen, 'le_origen.pkl')
joblib.dump(le_destino, 'le_destino.pkl')
joblib.dump(le_dia, 'le_dia.pkl')
joblib.dump(le_cong, 'le_cong.pkl')

print("\n✅ Modelo guardado exitosamente!")