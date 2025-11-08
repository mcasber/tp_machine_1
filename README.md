# Proyecto de Predicción del Precio del Dólar (Dólar-UVA)

## Descripción del Proyecto
Este proyecto tiene como objetivo desarrollar un modelo de Machine Learning para predecir el precio del dólar (relacionado con la Unidad de Valor Adquisitivo - UVA) utilizando datos históricos. El objetivo es proporcionar una herramienta predictiva que ayude a comprender y anticipar las fluctuaciones de esta importante variable económica.

## Origen de los Datos
Los datos utilizados en este análisis provienen de un archivo CSV llamado `datos_listos_para_modelo.csv`, cargado desde Google Drive (`/content/drive/MyDrive/Datasets/datos_listos_para_modelo.csv`). Este dataset incluye información sobre la fecha, el precio del dólar y el valor de la UVA.

Nota: `datos_listos_para_modelo.csv` es generado por medio de una serie de procesos de script de python relacionados que se encuentran en este repositorio, y la información de las variables es obtenida por medio de un proceso de websraping.

## Metodología
El proyecto se desarrolló siguiendo los siguientes pasos:

1.  **Carga y Exploración de Datos**: Se cargaron los datos utilizando `pandas` y se realizó una exploración inicial para entender su estructura y tipo. Se convirtieron las columnas de fecha a formato `datetime`.
2.  **Ingeniería de Características**: Se extrajeron características temporales como el mes y el día de la semana (`mes`, `dia_semana`) a partir de la columna `fecha` para enriquecer el dataset.
3.  **Visualización de Datos**: Se graficó la evolución del precio del dólar y la UVA a lo largo del tiempo para identificar patrones y tendencias.
4.  **Preparación para el Modelado**: Se definieron las variables predictoras (X) y la variable objetivo (y), y se dividieron los datos en conjuntos de entrenamiento y prueba (`train_test_split`).
5.  **Entrenamiento y Optimización de Modelos**: Se entrenaron y compararon dos modelos de regresión:
    *   **RandomForestRegressor**: Se realizó una optimización de hiperparámetros (`max_depth`, `min_samples_leaf`, `max_leaf_nodes`, `n_estimators`) utilizando validación cruzada (K-Fold) para mitigar el sobreajuste y mejorar la capacidad de generalización.
    *   **DecisionTreeRegressor**: Se entrenó y evaluó un árbol de decisión optimizado con hiperparámetros específicos (`max_depth=10`, `min_samples_leaf=9`, `max_leaf_nodes=35`) para comparar su rendimiento con el Random Forest.
6.  **Evaluación del Modelo**: Se evaluó el rendimiento de los modelos en el conjunto de prueba utilizando métricas como R-squared (coeficiente de determinación) y RMSE (Root Mean Squared Error).

## Tecnologías Utilizadas
*   **Python 3.x**
*   **pandas**: Manipulación y análisis de datos.
*   **numpy**: Soporte para operaciones numéricas.
*   **matplotlib**: Creación de gráficos estáticos.
*   **seaborn**: Visualización estadística de datos.
*   **scikit-learn**: Implementación de algoritmos de Machine Learning y herramientas de evaluación.

## Resultados Clave
Tras la optimización y comparación, se obtuvieron los siguientes resultados en el conjunto de prueba:

*   **RandomForestRegressor (Optimizado)**:
    *   R-squared: `0.9199`
    *   RMSE: `34.04`

*   **DecisionTreeRegressor (Optimizado)**:
    *   R-squared: `0.9443`
    *   RMSE: `28.39`

Sorprendentemente, el `DecisionTreeRegressor` optimizado superó al `RandomForestRegressor` en este caso específico, mostrando una mayor capacidad de explicación de la varianza (`R-squared`) y un menor error promedio (`RMSE`) en los datos no vistos. Esto resalta la importancia de una optimización exhaustiva y la evaluación de múltiples modelos, incluso los más simples, para encontrar la mejor solución para un problema dado.

## Cómo Ejecutar el Notebook
1.  Asegúrate de tener un entorno Python con las librerías mencionadas instaladas (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`). Si usas Google Colab, la mayoría ya están preinstaladas.
2.  Monta tu Google Drive para acceder al archivo de datos o asegúrate de que el archivo `datos_listos_para_modelo.csv` esté en la ruta especificada.
3.  Ejecuta las celdas del notebook secuencialmente para replicar el análisis y los resultados.
