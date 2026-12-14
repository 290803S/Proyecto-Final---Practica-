# Reporte técnico
**¿En qué moneda conviene importar? Tipo de cambio y perfil de países** · Grupo X: Sergio, Carlos, Francisco y Javier · LP2 2026-II

## 1. Objetivo
Ayudar al área de compras de una pyme importadora a decidir en qué monedas comprar y cuánto margen cambiario presupuestar.

## 2. Organización del código
| Módulo | Qué hace | Funciones |
|---|---|---|
| `obtencion.py` | Consulta las APIs, registra cada consulta y guarda el respaldo | `consultar`, `tipos_de_cambio`, `indicador_pais`, `registrar`, `guardar` |
| `procesamiento.py` | Convierte el JSON en tablas limpias | `tabla_tipos_de_cambio`, `tabla_indicador` |
| `integracion.py` | Calcula indicadores y une las fuentes | `resumen_monedas`, `integrar` |
| `graficos.py` | Dibuja y guarda los gráficos | `evolucion`, `variacion`, `inflacion_vs_volatilidad` |

## 3. Decisiones técnicas
- **Base PEN:** se piden las tasas frente al sol porque el usuario compra con soles. La API responde "monedas por sol", así que se invierte la tasa para obtener "soles por moneda".
- **Datos semanales (`group=week`):** reducen el ruido diario y bastan para planificar compras.
- **Margen sugerido = peor subida en 4 semanas:** 4 semanas es el tiempo típico entre pedir y pagar una compra; la peor subida histórica es un colchón prudente.
- **`mrnev=1` en el Banco Mundial:** trae el último dato disponible de cada país, aunque no todos tengan el mismo año (EE. UU. llega a 2024, el resto a 2025).
- **Zona euro (EMU):** el euro se compara con la inflación de toda la zona euro, no de un país.
- **Errores:** `consultar` controla la falta de conexión (`RequestException`), el HTTP distinto de 200 y la respuesta vacía; `tipos_de_cambio` valida los parámetros con regex; ambas funciones revisan que la estructura del JSON sea la esperada.
- **Respaldo (plan B):** solo si falla la conexión, `consultar` devuelve la última respuesta buena guardada en `data/respaldo/`. Los demás errores (HTTP, parámetros, estructura) no usan el respaldo, porque indican un problema en la consulta y deben verse.
- **Trabajo en equipo:** cada integrante desarrolló un módulo en su propia rama (`feature/...`) y lo integró con un *pull request*. Como cada uno edita archivos distintos, no hubo conflictos.

## 4. Resultados
- Variación anual en soles: peso colombiano +11,6 %, yuan +9,2 %, dólar +3,0 %, real −3,8 %, euro −4,0 %, peso mexicano −5,1 %, peso chileno −7,5 %.
- Volatilidad semanal: yuan 0,6 %, dólar 0,7 %, euro 0,7 %, peso mexicano 0,8 %, peso chileno 1,1 %, real 1,7 %, peso colombiano 1,7 %.
- Peor subida en 4 semanas: entre 3,0 % (euro) y 7,6 % (peso colombiano).

## 5. Limitaciones
Tipos de cambio de referencia (sin el margen del banco), un solo año de datos e inflación con retraso.
