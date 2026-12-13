"""PRESENTACIÓN: los 3 gráficos del proyecto (se guardan en outputs/)."""
from pathlib import Path

import matplotlib.pyplot as plt

SALIDA = Path(__file__).resolve().parents[1] / "outputs"
SALIDA.mkdir(exist_ok=True)


def evolucion(tabla):
    """Líneas: evolución del costo de cada moneda en soles (índice: primera semana = 100)."""
    indice = tabla / tabla.iloc[0] * 100
    ax = indice.plot(figsize=(10, 5), linewidth=2)
    ax.axhline(100, color="gray", linestyle="--")
    ax.legend(title="Moneda")
    ax.set(title="¿Cuánto cuesta cada moneda en soles? (primera semana = 100)",
           xlabel="Semana", ylabel="Índice (100 = diciembre 2025)")
    plt.savefig(SALIDA / "1_evolucion.png", dpi=120, bbox_inches="tight")
