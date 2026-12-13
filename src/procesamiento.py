"""PROCESAMIENTO: convierte las respuestas JSON en tablas limpias de pandas."""
import pandas as pd


def tabla_tipos_de_cambio(datos):
    """Selecciona y limpia las tasas de cambio."""
    df = pd.DataFrame(datos)[["date", "quote", "rate"]]       # selección de columnas
    df = df.dropna().drop_duplicates()                          # limpieza
    df = df[df["rate"] > 0]                                     # filtrado: tasas válidas
    return df
