# ¿En qué moneda conviene importar?
### Tipo de cambio y perfil de países para presupuestar compras desde el Perú

*Lenguaje de Programación II · UNALM · 2026-II · Grupo 1*

| Integrante | Responsabilidad | Archivo principal |
|---|---|---|
| Sergio (líder) | Estructura del repositorio y obtención de datos (APIs, errores, regex, respaldo) | `src/obtencion.py` |
| Carlos | Procesamiento con pandas | `src/procesamiento.py` |
| Francisco | Integración de fuentes e indicadores de riesgo | `src/integracion.py` |
| Javier | Gráficos, notebook y conclusiones | `src/graficos.py`, `notebooks/main.ipynb` |

Cada integrante trabajó en su propia rama y la unió a `main` mediante un *pull request*, para no sobrescribir el trabajo de los demás.

## Objetivo
Construir un prototipo en Python que obtenga datos de dos APIs públicas, los procese con pandas y muestre qué monedas son más caras y más riesgosas para una empresa que compra en el extranjero y vende en soles.

## Problema, usuario y decisión
- **Problema:** una empresa peruana que importa paga en dólares, yuanes, euros u otras monedas, pero vende en soles. Si la moneda del proveedor sube, la compra sale más cara de lo presupuestado.
- **Usuario:** el área de compras y finanzas de una pyme importadora en Lima.
- **Decisión:** ¿a qué países o monedas conviene comprar, y cuánto margen cambiario poner en el presupuesto?

## Fuentes
| API | Datos | Parámetros | Condiciones de uso |
|---|---|---|---|
| Frankfurter (`api.frankfurter.dev/v2/rates`) | Tipo de cambio semanal de 7 monedas frente al sol | `base=PEN`, `quotes`, `from`, `to`, `group=week` | Gratis, sin clave ni límite de consultas |
| Banco Mundial (`api.worldbank.org/v2`) | Inflación anual y PIB per cápita por país | `format=json`, `mrnev=1` | Gratis, sin clave; licencia CC BY 4.0 |

**Por qué estas fuentes:** Frankfurter es de las pocas APIs gratuitas que incluyen el sol peruano, y el Banco Mundial es la fuente oficial de indicadores por país. Cada consulta queda en `data/registro_fuentes.csv` (fecha, fuente, URL, parámetros, estado y condiciones de uso).

## Estructura
```
├── notebooks/main.ipynb     notebook principal
├── src/
│   ├── obtencion.py         consultas a las APIs, errores y registro
│   ├── procesamiento.py     limpieza con pandas
│   ├── integracion.py       indicadores por moneda y unión con el perfil del país
│   └── graficos.py          3 gráficos
├── data/                    registro de fuentes, resultado final y respaldo/ (últimas respuestas de las APIs)
├── outputs/                 gráficos PNG
├── docs/                    reporte técnico, bitácora IAGen, storyboard
└── requirements.txt
```

## Instalación y ejecución
```bash
pip install -r requirements.txt
```
Abrir `notebooks/main.ipynb` y elegir **Ejecutar todo**. Tarda unos segundos.

**Sin Internet también funciona:** cada respuesta correcta de las APIs se guarda en `data/respaldo/`. Si no hay conexión, el programa muestra un aviso (⚠) y usa esos datos guardados.

## Qué hace el código
- **Errores controlados:** sin conexión, código HTTP distinto de 200, parámetros inválidos, respuesta vacía y estructura inesperada. Si falla la conexión se usa el respaldo; solo se guarda como respaldo una respuesta ya validada.
- **Expresión regular:** valida los códigos de moneda (`[A-Z]{3}`) y las fechas (`\d{4}-\d{2}-\d{2}`) antes de llamar a la API.
- **pandas:** selección, limpieza (`dropna`, `drop_duplicates`), filtrado, transformación (invertir la tasa, `pivot`), combinación (`merge` con `validate="1:1"`) y resumen (variación, `std`, peor subida en 4 semanas).

## Resultados (diciembre 2025 a diciembre 2026)
1. **Se encarecieron en soles:** peso colombiano (+11,6 %), yuan (+9,2 %) y dólar (+3,0 %).
2. **Se abarataron:** peso chileno (−7,5 %), peso mexicano (−5,1 %), euro (−4,0 %) y real (−3,8 %).
3. **Más estables:** yuan, dólar y euro (0,6 % a 0,7 % por semana). **Más volátiles:** real y peso colombiano (1,7 %).
4. Los países con más inflación (Brasil y Colombia, ~5 %) tienen las monedas más inestables.

**Recomendación:** presupuestar un margen cambiario de ~3 % para compras en dólares, euros o yuanes, y de hasta 8 % en reales o pesos colombianos (o pedir que el proveedor facture en dólares).

## Limitaciones
- Son tipos de cambio de referencia; el banco cobra un margen adicional.
- Un año de datos no garantiza el comportamiento futuro.
- La inflación del Banco Mundial es anual y puede tener uno o dos años de retraso.

## Uso de IA generativa
Ver `docs/bitacora_iagen.md`. La guía de la sustentación está en `docs/storyboard.md` y `docs/guia_preguntas.md`.
