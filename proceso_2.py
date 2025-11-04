'''Este modulo levanta los datos de los respectivos archivos y los une.'''
print('Ejecutando script de consolidado y preparacion de datos ----> consolidado.py')

import os
import pandas as pd
import numpy as np
import subprocess

# 1. Configuración de Rutas
BASE_DIR = os.path.dirname((os.path.abspath(__file__)))
ruta_dolar = os.path.join(BASE_DIR, 'files', 'dolar.csv')
ruta_uva = os.path.join(BASE_DIR, 'files', 'uva.csv')
ruta_salida = os.path.join(BASE_DIR, 'files', 'merge_dolar_uva.csv') # Ruta de salida relativa al BASE_DIR para mejor portabilidad

# 2. Carga, Verificación y Eliminación de Duplicados (Dólar)
print('\n--- Procesando datos de Dólar ---')
try:
    df_dolar = pd.read_csv(ruta_dolar, sep=",", header=0)
    print(f'Total de filas iniciales (dolar): {len(df_dolar)}')
    
    duplicados_dolar = df_dolar.duplicated().sum()
    print(f'Duplicados encontrados (dolar): {duplicados_dolar}')
    
    df_dolar.drop_duplicates(inplace=True)
    
    print(f'Total de filas después de eliminar duplicados (dolar): {len(df_dolar)}')
    df_dolar.info()

except FileNotFoundError:
    print(f"ERROR: No se encontró el archivo en la ruta: {ruta_dolar}")
    df_dolar = pd.DataFrame() # Crear un DF vacío para evitar errores si el archivo no existe
    
# 3. Carga, Verificación y Eliminación de Duplicados (UVA) 
print('\n--- Procesando datos de UVA ---')
try:
    df_uva = pd.read_csv(ruta_uva, sep=",", header=0)
    print(f'Total de filas iniciales (uva): {len(df_uva)}')
    
    duplicados_uva = df_uva.duplicated().sum()
    print(f'Duplicados encontrados (uva): {duplicados_uva}')
    
    df_uva.drop_duplicates(inplace=True)
    
    print(f'Total de filas después de eliminar duplicados (uva): {len(df_uva)}')
    df_uva.info()

except FileNotFoundError:
    print(f"ERROR: No se encontró el archivo en la ruta: {ruta_uva}")
    df_uva = pd.DataFrame() # Crear un DF vacío para evitar errores si el archivo no existe

# 4. Realización del Merge (Consolidación)
if not df_dolar.empty and not df_uva.empty:
    print('\n--- Realizando Merge (Unión de DataFrames) ---')
    try:
        # Aseguramos que la columna 'fecha' sea del mismo tipo para el merge, 
        # aunque en este caso no es estrictamente necesario si ya es un string/object consistente
        # Si las columnas 'fecha' no son del mismo tipo o formato, es recomendable convertirlas a datetime antes del merge
        
        df = pd.merge(df_dolar, df_uva, on='fecha', how='inner') 
        # Se usa 'inner' para obtener solo las fechas que existen en ambos archivos
        
        print('\n--- DataFrame Consolidado (df) ---')
        df.info()
        
        # 5. Guardado del DataFrame Consolidado 
        df.to_csv(ruta_salida, index=False) 
        print(f"\n Datos consolidados guardados exitosamente en: {ruta_salida}")

    except Exception as e:
        print(f" ERROR durante la operación de merge o guardado: {e}")
else:
    print("\n No se pudo realizar el merge debido a que uno o ambos DataFrames estaban vacíos.")

print('\nFin de proceso_2.py')

#Llamar al otro script para levantar un proceso
print('----------> Iniciando Preparación Final de Datos para el modelo')
subprocess.Popen(['python', r'C:\Users\Mariano\Desktop\TP_DecisionTreeRegressor\proceso_3.py'])