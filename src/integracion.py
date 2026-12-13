"""INTEGRACIÓN: resume cada moneda y la une con el perfil de su país."""
import pandas as pd

# Moneda -> país (código ISO3 del Banco Mundial). EMU = zona euro.
PAIS_DE_MONEDA = {"USD": "USA", "CNY": "CHN", "EUR": "EMU", "BRL": "BRA",
                  "MXN": "MEX", "CLP": "CHL", "COP": "COL"}


def resumen_monedas(tabla):
    """Indicadores de riesgo cambiario de cada moneda, medidos en soles."""
    cambio_semanal = tabla.pct_change(fill_method=None) * 100
    resumen = pd.DataFrame({
        "soles_por_unidad": tabla.iloc[-1],
        # Positivo = la moneda se encareció para quien compra con soles
        "variacion_anual_pct": (tabla.iloc[-1] / tabla.iloc[0] - 1) * 100,
        # Volatilidad = cuánto se mueve la moneda en una semana típica
        "volatilidad_semanal_pct": cambio_semanal.std(),
        # Margen sugerido = la peor subida en 4 semanas (lo que tarda una compra típica)
        "margen_sugerido_pct": (tabla.pct_change(4, fill_method=None) * 100).max(),
    })
    return resumen.rename_axis("moneda").reset_index()


def integrar(resumen, inflacion, pib):
    """Une cada moneda con la inflación y el PIB per cápita de su país (merge por ISO3).
    validate="1:1" detiene el programa si un país aparece repetido."""
    tabla = resumen.assign(iso3=resumen["moneda"].map(PAIS_DE_MONEDA))
    tabla = tabla.merge(inflacion, on="iso3", how="left", validate="1:1")
    tabla = tabla.merge(pib.drop(columns="pais"), on="iso3", how="left", validate="1:1")
    return tabla.sort_values("volatilidad_semanal_pct")
