# cliente_prueba.py
import urllib.request
import json

# Construye y envía la petición POST al servidor FastAPI activo
url = "http://127.0.0.1:8080/api/v1/analyze-nightlife"
datos = json.dumps({
    "user_input": "Busco un lugar seguro con música en vivo", 
    "location": "Zona Rosa, San Salvador"
}).encode("utf-8")

peticion = urllib.request.Request(url, data=datos, headers={"Content-Type": "application/json"})

# Captura e imprime la respuesta generada de forma estructurada y legible
with urllib.request.urlopen(peticion) as respuesta:
    resultado = json.loads(respuesta.read().decode("utf-8"))
    print(json.dumps(resultado, indent=4, ensure_ascii=False))