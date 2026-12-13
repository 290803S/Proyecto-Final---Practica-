"""INTEGRACIÓN: resume cada moneda y la une con el perfil de su país."""
import pandas as pd

# Moneda -> país (código ISO3 del Banco Mundial). EMU = zona euro.
PAIS_DE_MONEDA = {"USD": "USA", "CNY": "CHN", "EUR": "EMU", "BRL": "BRA",
                  "MXN": "MEX", "CLP": "CHL", "COP": "COL"}


def resumen_monedas(tabla):
    """Indicadores de riesgo cambiario de cada moneda, medidos en soles."""
    resumen = pd.DataFrame({
        "soles_por_unidad": tabla.iloc[-1],
        # Positivo = la moneda se encareció para quien compra con soles
        "variacion_anual_pct": (tabla.iloc[-1] / tabla.iloc[0] - 1) * 100,
    })
    return resumen.rename_axis("moneda").reset_index()
