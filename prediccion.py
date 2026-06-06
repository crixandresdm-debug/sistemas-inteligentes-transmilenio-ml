import pandas as pd
import joblib

# Cargar modelo y encoders
model = joblib.load('modelo_tiempo_viaje.pkl')
le_origen = joblib.load('le_origen.pkl')
le_destino = joblib.load('le_destino.pkl')
le_dia = joblib.load('le_dia.pkl')
le_cong = joblib.load('le_cong.pkl')

print("=== Pruebas de Predicción ===\n")

# Prueba 1
nuevo1 = pd.DataFrame({
    'origen_enc': [le_origen.transform(['Portal Norte'])[0]],
    'destino_enc': [le_destino.transform(['Calle 26'])[0]],
    'hora': [17],
    'dia_semana_enc': [le_dia.transform(['Lunes'])[0]],
    'es_festivo': [0],
    'congestion_enc': [le_cong.transform(['Alta'])[0]],
    'distancia_km': [15.0]
})
pred1 = model.predict(nuevo1)
print(f"1. Portal Norte → Calle 26 (Hora Pico - Congestión Alta): {pred1[0]:.1f} minutos")

# Prueba 2
nuevo2 = pd.DataFrame({
    'origen_enc': [le_origen.transform(['Calle 100'])[0]],
    'destino_enc': [le_destino.transform(['Portal Sur'])[0]],
    'hora': [10],
    'dia_semana_enc': [le_dia.transform(['Sábado'])[0]],
    'es_festivo': [0],
    'congestion_enc': [le_cong.transform(['Baja'])[0]],
    'distancia_km': [18.0]
})
pred2 = model.predict(nuevo2)
print(f"2. Calle 100 → Portal Sur (Hora Valle): {pred2[0]:.1f} minutos")