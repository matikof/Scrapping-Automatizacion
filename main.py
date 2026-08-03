from random import random

import requests
from bs4 import BeautifulSoup
import time

#url = "https://quotes.toscrape.com/"
base_url = "https://quotes.toscrape.com/page/"

headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                    "AppleWebKit/537.36 (KHTML, like Gecko)"
                    "Chrome/120.0.0.0 Safari/537.36"
}

with open("citasAutores.txt", "w",encoding="utf-8") as fichero:
    for pagina in range(1,4):
        url = base_url + str(pagina)+"/"
        respuesta = requests.get(url, headers=headers)
        if respuesta.status_code == 200:
            html = respuesta.text
            soup = BeautifulSoup(html,"html.parser")
            citas = soup.find_all("div",class_="quote")
            #print("El largo del arreglo de citas es: ", len(citas))
            for cita in citas:
                texto = cita.find("span", class_="text").get_text()
                autor = cita.find("small", class_="author").get_text()

                #Conseguir enlace del autor

                enlace_autor = cita.find("a")["href"]
                print(enlace_autor)
                url_autor = "https://quotes.toscrape.com/" + str(enlace_autor)

                respuesta_autor = requests.get(url_autor, headers=headers)

                if respuesta_autor.status_code == 200:
                    html_autor = respuesta_autor.text
                    soup_autor = BeautifulSoup(html_autor, "html.parser")
                    nacimiento = soup_autor.find("span", class_="author-born-date").get_text()
                    lugar_nac = soup_autor.find("span", class_="author-born-location").get_text()

                # print(texto)
                # print(autor)
                    fichero.write(f"{texto} -> {autor} | {nacimiento} | {lugar_nac}\n")


        else:
            print(f"No se pudo obtener una respuesta valída {pagina}. Código: {respuesta.status_code}")

        time.sleep(4)
