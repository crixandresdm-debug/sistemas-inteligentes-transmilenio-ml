# Descripción de los Datos

## Fuente de Datos
Se generó un dataset sintético realista basado en información operativa de TransMilenio (2025).

## Variables del Dataset

| Variable              | Tipo         | Descripción |
|-----------------------|--------------|-----------|
| origen                | Categórica   | Estación de origen |
| destino               | Categórica   | Estación de destino |
| hora                  | Numérica     | Hora del día (5-22) |
| dia_semana            | Categórica   | Día de la semana |
| es_festivo            | Binaria      | 1 = festivo, 0 = normal |
| congestion            | Categórica   | Baja, Media, Alta |
| distancia_km          | Numérica     | Distancia aproximada en km |
| tiempo_viaje_min      | Numérica (Target) | Tiempo de viaje en minutos |

**Cantidad de registros:** 5000  
**Formato:** CSV