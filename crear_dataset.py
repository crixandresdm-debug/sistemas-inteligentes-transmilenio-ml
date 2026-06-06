import pandas as pd
import numpy as np

# Fijar semilla para reproducibilidad
np.random.seed(42)

# Estaciones de ejemplo
estaciones = ['Portal Norte', 'Calle 100', 'Calle 72', 'Calle 45', 'Calle 26', 
              'Avenida 68', 'Portal Sur', 'Portal 80', 'Las Aguas', 'Universidades']

# Generar datos
n = 5000
data = {
    'origen': np.random.choice(estaciones, n),
    'destino': np.random.choice(estaciones, n),
    'hora': np.random.randint(5, 23, n),
    'dia_semana': np.random.choice(['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo'], n),
    'es_festivo': np.random.choice([0, 1], n, p=[0.85, 0.15]),
    'congestion': np.random.choice(['Baja', 'Media', 'Alta'], n, p=[0.4, 0.35, 0.25]),
    'distancia_km': np.round(np.random.uniform(2, 25, n), 1)
}

# Crear DataFrame
df = pd.DataFrame(data)

# Calcular tiempo de viaje (corrigiendo el error)
df['hora_pico'] = df['hora'].apply(lambda x: 8 if (7 <= x <= 9 or 16 <= x <= 19) else 3)
df['tiempo_viaje_min'] = (
    df['distancia_km'] * 3.5 + 
    df['hora_pico'] +
    np.random.normal(0, 5, n) +
    df['congestion'].map({'Baja': 0, 'Media': 8, 'Alta': 18})
).round().astype(int)

# Eliminar columna temporal
df = df.drop(columns=['hora_pico'])

# Guardar
df.to_csv('transmilenio_dataset.csv', index=False)
print("✅ Dataset creado con éxito! (5000 registros)")
print(f"Archivo guardado en: {pd.__file__}")  # solo para verificar