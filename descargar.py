import urllib.request

url = "https://raw.githubusercontent.com/arqMHOR/temp/main/arqMHOR_website_geovisor.html"
output = "C:/Users/Administrador/Desktop/arqMHOR_website_geovisor.html"

urllib.request.urlretrieve(url, output)
print(f"✓ Archivo descargado: {output}")
print(f"✓ Tamaño: {len(open(output, 'r', encoding='utf-8').read())} caracteres")