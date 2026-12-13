"""OBTENCIÓN: consulta las APIs, anota cada consulta en data/registro_fuentes.csv
y guarda la última respuesta buena en data/respaldo/ (plan B si no hay internet)."""
import csv
import json
import re
from datetime import datetime
from pathlib import Path

import requests

DATA = Path(__file__).resolve().parents[1] / "data"
REGISTRO = DATA / "registro_fuentes.csv"
RESPALDO = DATA / "respaldo"
RESPALDO.mkdir(parents=True, exist_ok=True)

# Restricciones y condiciones de uso de cada fuente (se copian en el registro)
CONDICIONES = {
    "Frankfurter": "Gratis, sin clave ni límite de consultas; tasas de referencia de bancos centrales",
    "Banco Mundial": "Gratis, sin clave; licencia CC BY 4.0 (citar al Banco Mundial)",
}


def registrar(fuente, url, parametros, estado):
    """Agrega una fila al registro de fuentes (también cuando la consulta falla)."""
    nuevo = not REGISTRO.exists()
    with open(REGISTRO, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        if nuevo:
            escritor.writerow(["fecha_consulta", "fuente", "url", "parametros", "estado", "condiciones"])
        escritor.writerow([datetime.now().isoformat(timespec="seconds"), fuente, url, parametros, estado,
                           CONDICIONES.get(fuente, "")])


def consultar(fuente, url, parametros=None, respaldo=None):
    """GET a una API. Controla: sin conexión, HTTP distinto de 200 y respuesta vacía.
    Si no hay conexión y existe el archivo de respaldo, devuelve esos datos guardados."""
    try:
        respuesta = requests.get(url, params=parametros, timeout=30)
    except requests.exceptions.RequestException as error:      # sin conexión, tiempo agotado...
        registrar(fuente, url, parametros, f"ERROR: {type(error).__name__}")
        if respaldo and respaldo.exists():                       # plan B: última respuesta buena
            print(f"⚠ Sin conexión con {fuente}: se usan los datos guardados en {respaldo.name}")
            return json.loads(respaldo.read_text(encoding="utf-8"))
        raise ConnectionError(f"No se pudo conectar con {fuente}")
    registrar(fuente, url, parametros, respuesta.status_code)
    if respuesta.status_code != 200:
        raise ValueError(f"{fuente} respondió HTTP {respuesta.status_code}")
    datos = respuesta.json()
    if not datos:
        raise ValueError(f"{fuente} devolvió una respuesta vacía")
    return datos
