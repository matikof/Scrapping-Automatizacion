import requests
from bs4 import BeautifulSoup

#url = "https://quotes.toscrape.com/"
base_url = "https://quotes.toscrape.com/page/"
with open("citas.txt", "w",encoding="utf-8") as fichero:
    for pagina in range(1,4):
        url = base_url + str(pagina)+ "/"
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            html = respuesta.text
            soup = BeautifulSoup(html,"html.parser")
            citas = soup.find_all("div",class_="quote")
            #print("El largo del arreglo de citas es: ", len(citas))
            for cita in citas:
                texto = cita.find("span", class_="text").get_text()
                autor = cita.find("small", class_="author").get_text()
                # print(texto)
                # print(autor)
                fichero.write(f"{texto} -> {autor}\n")
                print(f"{texto} -> {autor}\n")

        else:
            print("No se pudo obtener una respuesta valída")


