from funcion_dolar import funcion_dolar
from funcion_uva import funcion_uva
import datetime
import csv
import os
import subprocess

BASE_DIR = os.path.dirname((os.path.abspath(__file__)))
ruta = os.path.join(BASE_DIR, 'files', 'dolar.csv')
ruta1 = os.path.join(BASE_DIR, 'files', 'uva.csv')
fecha=datetime.datetime.today().strftime('%d/%m/%y')

def guardar_dato_csv(fecha,valor, ruta_archivo):
    with open(ruta_archivo, mode='a', newline='') as archivo_csv: #Abrir el archivo en modo de escritura
        escritor_csv = csv.writer(archivo_csv, delimiter=',') #Crear un escritor CSV
        escritor_csv.writerow([fecha, valor]) #Escribir la fila en el archivo CSV

if __name__=='__main__':
    
    # 1. Llamamos a las funciones para obtener el dato FRESCO
    print('--> Ejecutando web scraping...')
    dolar = funcion_dolar()
    uva = funcion_uva()

    if dolar is None or uva is None:
        print('Fallo el webscraping. No se guardará información.')
    else:
        try:
            # 2. Guardamos los datos
            guardar_dato_csv(fecha,dolar,ruta)
            guardar_dato_csv(fecha,uva,ruta1)

            # Llamar al otro script para levantar un proceso
            print('----------> Iniciando script de consolidado de datos...')
            subprocess.Popen(['python', r'C:\Users\Mariano\Desktop\Modelo_pruebas\proceso_2.py'])
        except Exception as e:
            # Captura errores en la escritura del archivo
            print(f'Fallo algo al guardar los archivos CSV: {e}')
        else:
            print('El proceso de webscraping y actualizacion de archivos se realizo con exito')
            
        finally: 
            print('Thank you')
