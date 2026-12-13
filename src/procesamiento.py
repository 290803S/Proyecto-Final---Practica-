"""PROCESAMIENTO: convierte las respuestas JSON en tablas limpias de pandas."""
import pandas as pd


def tabla_tipos_de_cambio(datos):
    """Una fila por semana y una columna por moneda: cuántos soles cuesta 1 unidad."""
    df = pd.DataFrame(datos)[["date", "quote", "rate"]]       # selección de columnas
    df = df.dropna().drop_duplicates()                          # limpieza
    df = df[df["rate"] > 0]                                     # filtrado: tasas válidas
    df["fecha"] = pd.to_datetime(df["date"])
    df["soles"] = 1 / df["rate"]          # transformación: la API da monedas por sol; lo invertimos
    return df.pivot(index="fecha", columns="quote", values="soles")


def tabla_indicador(datos, nombre):
    """Tabla país -> valor del indicador del Banco Mundial (con su año)."""
    df = pd.json_normalize(datos)[["countryiso3code", "country.value", "date", "value"]]
    df.columns = ["iso3", "pais", f"anio_{nombre}", nombre]
    return df.dropna(subset=[nombre])
