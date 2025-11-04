import undetected_chromedriver as uc
from bs4 import BeautifulSoup as bs #para extraer el html y analizarlo

def funcion_dolar():

        try:
                        
                browser = uc.Chrome() #creo el objeto pa navegar
                url='https://dolarhoy.com/' #guardo la url en una variable
                browser.get(url) #y le digo que vaya a esa web
                #browser.implicitly_wait(10)

                html=browser.page_source #con este metodo guardo en una variable el codigo html de la pagina
                #print(html) #no es un formato muy prolijo para leer

                #uso beautifulsoup para darle un formato mas espaciado y procesado
                soup=bs(html,'html.parser')
                #print(f'esto es la data que bajo: \n {soup} \n y aca finaliza.')

                browser.close() #Al terminar el proceso cierro la pestaña
                browser.quit() #Cierro el navegador

                #Comienzo a trabajar con la data --> el proceso es siempre el mismo
                compra=soup.find('div', {'class':'val'}).text
                        #en soup voy a buscar un span -> que es de tipo clase #con .text lo paso a texto
                #print(compra,'\n',type(compra))
                dolar=int(compra[1:])
                #print(f'el precio de compra de u$ actual es:$ {dolar})

                return dolar

        except Exception as e:
                print(f"Error al obtener el dólar: {e}")
                return None # Devuelve None si falla

if __name__=='__main__':
        
        dolar=funcion_dolar()
        print(dolar, type(dolar))