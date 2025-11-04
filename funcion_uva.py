from bs4 import BeautifulSoup as bs #para extraer el html y analizarlo
import undetected_chromedriver as uc #para que la page web no detecte que soy un ordenador

def funcion_uva():

    try:
        browser = uc.Chrome() #creo el objeto pa navegar
        url='https://www.bcra.gob.ar/' #le paso una web 
        browser.get(url) #y le digo que vaya a esa web
        #browser.implicitly_wait(10)

        html=browser.page_source 
        soup=bs(html,'html.parser')
        
        browser.close()
        browser.quit()

        # Buscar todos los div con align="right"
        divs = soup.find_all('div', {'align': 'right'})

        # Recopilar todos los valores de los div encontrados
        valores = [div.text.strip() for div in divs]
        
        uva = valores[13]
        uva = float(uva.replace('.', '').replace(',', '.'))
        return uva
    except Exception as e:
                print(f"Error al obtener el dato uva: {e}")
                return None # Devuelve None si falla

if __name__=='__main__':
        
        uva=funcion_uva()
        print(uva, type(uva))