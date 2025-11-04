import os
import pandas as pd
import numpy as np
# No se necesita subprocess a menos que se quiera llamar a la siguiente etapa (entrenamiento)

# Mensaje de inicio del proceso
print('Ejecutando script de preparación final de datos ----> preparacion_modelo.py')

# 1. Configuración de Rutas
# Determinamos el directorio base del script actual
BASE_DIR = os.path.dirname((os.path.abspath(__file__)))
# La ruta de entrada es el archivo generado por el Proceso 2
ruta_entrada = os.path.join(BASE_DIR, 'files', 'merge_dolar_uva.csv')
# La ruta de salida será el archivo limpio listo para el entrenamiento
ruta_salida_limpia = os.path.join(BASE_DIR, 'files', 'datos_listos_para_modelo.csv')

# 2. Carga del DataFrame Consolidado
print('\n--- Cargando datos consolidados ---')
try:
    # Cargar el archivo generado por el Proceso 2
    df = pd.read_csv(ruta_entrada)
    print(f'Total de filas cargadas: {len(df)}')
    df.info()

    # 3. Preparación de Datos (Feature Engineering y Limpieza)
    print('\n--- Transformando y limpiando datos ---')
    
    # 3.1 Conversión a tipo datetime y manejo de índice
    # Convertir la columna 'fecha' a tipo datetime
    #df['fecha'] = pd.to_datetime(df['fecha']) #esto lo realizaremos luego
    
    # Establecer 'fecha' como índice (fundamental para series de tiempo)
    #df.set_index('fecha', inplace=True) #esto lo realizaremos luego
    
    # 3.2 Manejo de valores faltantes (NaNs)
    print(f"Valores faltantes iniciales por columna:\n{df.isnull().sum()}")
    
    # Opcional: Si el análisis lo permite, rellenar NaNs con el valor anterior (forward fill)
    # df.fillna(method='ffill', inplace=True) 
    
    # Opcional: Eliminar filas con NaNs (más seguro si no hay mucha data faltante)
    df.dropna(inplace=True) 
    
    print(f"Valores faltantes después de limpieza:\n{df.isnull().sum().sum()}")
    
    # 3.3 Verificación de la estructura final
    print('\n--- Estructura final del DataFrame para el modelo ---')
    df.info()
    
    # 4. Guardado del DataFrame Final
    df.to_csv(ruta_salida_limpia) 
    print(f"\n✅ Datos preparados y listos para el modelo guardados en: {ruta_salida_limpia}")
    
except FileNotFoundError:
    print(f"ERROR: No se encontró el archivo de entrada: {ruta_entrada}. Asegúrate de ejecutar el proceso 2 ('consolidado.py') primero.")
except Exception as e:
    print(f"ERROR durante la preparación de datos: {e}")

print('\nFin de preparacion de datos')

'''EL TRAIN TEST DEL ARBOL SE REALIZARA DESDE EL NOTEBOOK/COLAB EN UN PRINCIPIO'''
#print('----------> Iniciando entrenamiento del modelo')
#subprocess.Popen(['python', r'C:\Users\Mariano\Desktop\Modelo_pruebas\proceso_4_modelo.py'])