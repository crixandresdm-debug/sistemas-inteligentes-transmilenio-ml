# Sistema Inteligente de Predicción de Tiempos de Viaje - TransMilenio

## 📋 Descripción del Proyecto

Este proyecto desarrolla un **modelo de Aprendizaje Supervisado** para predecir el tiempo de viaje entre estaciones de TransMilenio, considerando variables como hora del día, congestión, día de la semana y distancia.

Es la **segunda parte** del proyecto de Sistemas Inteligentes de Rutas de TransMilenio.

---

##Tecnologías Utilizadas

- Python
- Pandas y NumPy
- Scikit-learn (Random Forest Regressor)
- Joblib (para guardar modelo)
- Anaconda

---

##Archivos del Proyecto

| Archivo                        | Descripción |
|-------------------------------|-----------|
| `crear_dataset.py`            | Genera el dataset sintético |
| `transmilenio_dataset.csv`    | Dataset con 5000 registros |
| `modelo_transmilenio.py`      | Entrenamiento del modelo |
| `prediccion.py`               | Realiza predicciones |
| `descripcion_datos.md`        | Descripción detallada de los datos |
| `pruebas_modelo.md`           | Resultados y pruebas |

---

## 🚀 Cómo Ejecutar el Proyecto

1. Activar el entorno:
   ```bash
   conda activate Transmilenio-proyecto

2. Ir a la carpeta del proyecto

   C:\Users\crist\OneDrive\Documentos\Sistemas_rutas_transmilenio

3. Crear el dataset
   
   python crear_dataset.py

4. Entrenar el modelo
   
   python modelo_transmilenio.py

5. Realizar Predicciones

   Python predicción.py