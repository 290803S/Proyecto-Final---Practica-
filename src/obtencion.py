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


def tipos_de_cambio(monedas, desde, hasta):
    """Frankfurter: cuántas unidades de cada moneda compra 1 sol (PEN), semana a semana."""
    # Parámetros inválidos: expresión regular para códigos de moneda (3 letras) y fechas
    if not all(re.fullmatch(r"[A-Z]{3}", m) for m in monedas):
        raise ValueError(f"Código de moneda inválido en {monedas}")
    if not all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", f) for f in (desde, hasta)):
        raise ValueError("Las fechas deben tener el formato AAAA-MM-DD")

    respaldo = RESPALDO / "frankfurter.json"
    datos = consultar("Frankfurter", "https://api.frankfurter.dev/v2/rates",
                      {"base": "PEN", "quotes": ",".join(monedas), "from": desde, "to": hasta, "group": "week"},
                      respaldo)
    if not isinstance(datos, list) or "rate" not in datos[0]:          # estructura inesperada
        raise ValueError("Frankfurter devolvió una estructura inesperada")
    guardar(datos, respaldo)
    return datos


def indicador_pais(paises, indicador):
    """Banco Mundial: último valor disponible de un indicador para varios países."""
    respaldo = RESPALDO / f"banco_mundial_{indicador}.json"
    datos = consultar("Banco Mundial", f"https://api.worldbank.org/v2/country/{';'.join(paises)}/indicator/{indicador}",
                      {"format": "json", "mrnev": 1}, respaldo)   # mrnev=1: el valor más reciente que no esté vacío
    # La respuesta correcta es [información de páginas, [filas]]; si hay error, solo trae un mensaje
    if len(datos) < 2 or not datos[1]:
        raise ValueError(f"El Banco Mundial no tiene datos de {indicador}")
    guardar(datos, respaldo)
    return datos[1]


def guardar(datos, archivo):
    """Guarda la respuesta ya validada; así nunca se guarda un error como respaldo."""
    archivo.write_text(json.dumps(datos, indent=1, ensure_ascii=False), encoding="utf-8")
