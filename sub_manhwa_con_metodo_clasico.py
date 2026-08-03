import time
import os
import requests
from bs4 import BeautifulSoup
import json

base_urL ="https://submanhwa.com/serie/yerno-de-una-familia"
url_base_split = base_urL.split("/")
nombre_serie = url_base_split[-1]
directorio_principal = "c:/programacion/DatosCrudos" + f"/{nombre_serie}"
print(directorio_principal)
headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                    "AppleWebKit/537.36 (KHTML, like Gecko)"
                    "Chrome/120.0.0.0 Safari/537.36"
}

respuesta = requests.get(base_urL, headers=headers)
if respuesta.status_code == 200:

    html = respuesta.text
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a", class_="chapter-link")
    divs = soup.find_all("div", class_="detail-row")
    metadata = {}
    for div in divs:
        key = div.find("div", class_="detail-label").get_text()
        key_limpia = " ".join(key.split())
        value = div.find("div", class_="detail-value")
        value_limpia = " ".join(value.get_text().split())
        if key == "Tags":
            lista_tags = []
            lista_links=value.find_all("a")
            for link in lista_links:
                link_sucio = link.get_text()
                link_limpio = " ".join(link_sucio.split())
                lista_tags.append(link_limpio)
                value = lista_tags
        else:
            value = value.get_text()
            value_limpia = " ".join(value.split())
        metadata[key_limpia] = value_limpia

    print(metadata)
    ruta_json = os.path.join(directorio_principal, "metadata.json")
    with open(ruta_json, "w", encoding="utf-8") as archivo_json:
        json.dump(metadata, archivo_json, indent=4,ensure_ascii=False)
    print("Archivo creado correctamente")
    for link in links:
        prueba = 1
        link_capitulo = str(link["href"])
        num_capitulo = link_capitulo.split("/")[-1]
        directorio_capitulo = os.path.join(directorio_principal, num_capitulo)
        os.makedirs(directorio_capitulo, exist_ok=True)
        respuesta_link = requests.get(link_capitulo, headers=headers)
        if respuesta_link.status_code == 200:
            prueba += 1
            respuesta_html = respuesta_link.text
            soup_chapter = BeautifulSoup(respuesta_html, "html.parser")
            imagenes = soup_chapter.find_all("img", class_="img-responsive")
            url_imagen = ""
            contador_imagen = 1
            for image in imagenes:
                if image.get("data-src") is not None:
                    url_imagen = str(image.get("data-src"))
                else:
                    url_imagen = str(image.get("src"))
                headers = {
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                    "Referer": link_capitulo
                }
                respuesta_imagen = requests.get(url_imagen, headers=headers)
                if respuesta_imagen.status_code == 200:
                    numero_imagen = 000 + contador_imagen
                    contador_imagen+=1
                    imagen_real = respuesta_imagen.content
                    nombre_imagen = str(numero_imagen).zfill(3) + ".jpg"
                    ruta_final = os.path.join(directorio_capitulo, nombre_imagen)
                    with open(ruta_final, "wb") as archivo:
                        archivo.write(imagen_real)
                else:
                    print("No se logro una respuesta correcta")
        else:
            print(f"Error al conectarse con la pagina del capitulo: ", respuesta_link.status_code)
        time.sleep(5)
        if prueba == 2:
            break
else:
    print(f"No se pudo obtener respuesta ok --> {respuesta.status_code}")