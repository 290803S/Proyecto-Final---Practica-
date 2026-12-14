# Guía de preguntas para la sustentación
La docente puede preguntar a **cualquier integrante sobre cualquier parte**. Todos deben poder responder estas preguntas con sus palabras, sin leer.

## Problema y fuentes
| Pregunta | Respuesta corta |
|---|---|
| ¿Cuál es el problema? | Una empresa que compra en otra moneda y vende en soles pierde dinero si esa moneda sube entre el pedido y el pago. |
| ¿Quién es el usuario y qué decide? | El área de compras de una pyme importadora en Lima. Decide en qué moneda comprar y cuánto margen cambiario poner en el presupuesto. |
| ¿Por qué esas dos APIs? | Frankfurter es gratuita, no pide clave e incluye el sol peruano. El Banco Mundial es la fuente oficial de indicadores por país. |
| ¿Qué condiciones de uso tienen? | Frankfurter: gratis, sin clave ni límite. Banco Mundial: licencia CC BY 4.0, se puede usar citando la fuente. Están en el README y en cada fila de `registro_fuentes.csv`. |
| ¿Por qué esas 7 monedas? | Son de países a los que el Perú compra con frecuencia: EE. UU., China, Europa, Brasil, México, Chile y Colombia. |

## Obtención (Sergio)
| Pregunta | Respuesta corta |
|---|---|
| ¿Qué hace `consultar`? | Hace el GET con `requests`, registra la consulta y controla tres errores: sin conexión, HTTP distinto de 200 y respuesta vacía. |
| ¿Qué errores controlan? | Sin conexión, HTTP distinto de 200, parámetros inválidos (regex), respuesta vacía y estructura inesperada. Están probados en la celda "Manejo de errores". |
| ¿Dónde está la expresión regular? | En `tipos_de_cambio`: `[A-Z]{3}` valida que la moneda tenga 3 letras mayúsculas y `\d{4}-\d{2}-\d{2}` valida el formato de fecha AAAA-MM-DD. Se valida antes de llamar a la API. |
| ¿Qué es el respaldo? | Cada respuesta buena se guarda en `data/respaldo/`. Si no hay internet, se usan esos datos y aparece un aviso. Solo se usa cuando falla la conexión. |
| ¿Por qué no se usa el respaldo con un error 404? | Porque un 404 significa que la consulta está mal y hay que verlo, no esconderlo. |
| ¿Qué significan los parámetros? | `base=PEN`: tasas frente al sol. `quotes`: monedas. `from` y `to`: periodo. `group=week`: un dato por semana. `mrnev=1`: último valor disponible. |

## Procesamiento (Carlos)
| Pregunta | Respuesta corta |
|---|---|
| ¿Qué operaciones de pandas usaron? | Carga (`DataFrame`, `json_normalize`), selección de columnas, limpieza (`dropna`, `drop_duplicates`), filtrado (`rate > 0`), transformación (invertir la tasa, `to_datetime`, `pivot`), combinación (`merge`) y resumen (`std`, `max`, variación). |
| ¿Por qué invierten la tasa? | La API dice cuántos dólares compra 1 sol (0,288). A quien compra le importa cuántos soles cuesta 1 dólar: 1 / 0,288 = S/ 3,47. |
| ¿Qué hace `pivot`? | Pasa la tabla de formato largo (una fila por fecha y moneda) a formato ancho (una fila por semana y una columna por moneda). |
| ¿Qué hace `json_normalize`? | Aplana el JSON anidado del Banco Mundial: `country.value` pasa a ser una columna normal. |

## Integración (Francisco)
| Pregunta | Respuesta corta |
|---|---|
| ¿Qué es la variación anual? | Cuánto cambió el costo en soles entre la primera y la última semana. Positivo: la moneda se encareció. |
| ¿Qué es la volatilidad? | La desviación estándar de los cambios semanales: cuánto se mueve la moneda en una semana típica. |
| ¿Qué es el margen sugerido? | La peor subida en 4 semanas, que es el tiempo típico entre pedir y pagar. Es el colchón que conviene poner en el presupuesto. |
| ¿Cómo unen las dos APIs? | Cada moneda tiene su país (diccionario `PAIS_DE_MONEDA`) y se hace `merge` por el código ISO3 del país. |
| ¿Qué hace `validate="1:1"`? | Detiene el programa si un país aparece repetido, para no duplicar filas. |
| ¿Por qué el euro usa "EMU"? | El euro lo usan varios países europeos; el Banco Mundial tiene la inflación de toda la zona euro con el código EMU. |
| ¿Por qué EE. UU. tiene inflación de 2024? | `mrnev=1` trae el último dato disponible de cada país, y para EE. UU. el último es de 2024. |

## Gráficos y resultados (Javier)
| Pregunta | Respuesta corta |
|---|---|
| ¿Por qué esos tipos de gráfico? | Líneas para la evolución en el tiempo, barras para comparar monedas y dispersión para ver la relación entre inflación y volatilidad. |
| ¿Por qué el gráfico 1 empieza en 100? | Las monedas valen muy distinto (un dólar ≈ S/ 3,47, un peso colombiano ≈ S/ 0,001). Con base 100 se comparan en la misma escala. |
| ¿Cuál es el resultado principal? | El peso colombiano y el yuan se encarecieron más (+11,6 % y +9,2 %); el yuan, el dólar y el euro son las más estables. |
| ¿Qué recomiendan? | Margen de ~3 % para dólar, euro y yuan; hasta 8 % para real y peso colombiano, o pedir factura en dólares. |
| ¿Más inflación significa más volatilidad siempre? | No siempre: México tiene 3,8 % de inflación y su moneda es bastante estable. Es una señal de alerta, no una regla. |
| ¿Limitaciones? | Son tasas de referencia (el banco cobra un margen), solo un año de datos y la inflación anual llega con retraso. |

## Trabajo en equipo e IA (todos)
| Pregunta | Respuesta corta |
|---|---|
| ¿Cómo evitaron sobrescribir el trabajo? | Cada uno trabajó en su rama (`feature/...`) y la unió a `main` con un *pull request*. Como cada uno editaba archivos distintos, no hubo conflictos. |
| ¿Cómo usaron la IA? | Para elegir APIs, entender errores, el respaldo y mejorar la documentación. Verificamos las cifras con los datos reales y corregimos lo que no cuadraba (está en la bitácora). |
| ¿Quién es responsable del código? | El grupo. La IA fue apoyo; cada uno revisó y puede explicar su módulo. |
