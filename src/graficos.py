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


def variacion(tabla_final):
    """Barras: cuánto subió o bajó cada moneda en el año, para quien paga con soles."""
    datos = tabla_final.sort_values("variacion_anual_pct")
    colores = ["#d9534f" if v > 0 else "#5cb85c" for v in datos["variacion_anual_pct"]]
    ax = datos.plot.barh(x="moneda", y="variacion_anual_pct", color=colores, legend=False, figsize=(8, 5))
    ax.axvline(0, color="black")
    ax.bar_label(ax.containers[0], fmt="%+.1f %%", padding=3)
    ax.set_xlim(-10, 15)
    ax.set(title="Variación del costo en soles en el último año (rojo = se encareció)",
           xlabel="Variación (%)", ylabel="Moneda")
    plt.savefig(SALIDA / "2_variacion.png", dpi=120, bbox_inches="tight")


def inflacion_vs_volatilidad(tabla_final):
    """Dispersión: ¿los países con más inflación tienen monedas más inestables?"""
    ax = tabla_final.plot.scatter(x="inflacion", y="volatilidad_semanal_pct", s=80, figsize=(8, 5))
    for _, fila in tabla_final.iterrows():
        # BRL y COP quedan casi en el mismo punto: la etiqueta de BRL va a la izquierda
        desplazamiento = (-32, 4) if fila["moneda"] == "BRL" else (6, 4)
        ax.annotate(fila["moneda"], (fila["inflacion"], fila["volatilidad_semanal_pct"]),
                    textcoords="offset points", xytext=desplazamiento)
    ax.set(title="Inflación del país vs. volatilidad de su moneda",
           xlabel="Inflación anual del país (%)", ylabel="Volatilidad semanal frente al sol (%)")
    plt.savefig(SALIDA / "3_inflacion_vs_volatilidad.png", dpi=120, bbox_inches="tight")
