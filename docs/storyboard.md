# Storyboard de la sustentación (10 minutos, 4 integrantes)

Reglas de la docente: 10 minutos como máximo, todos participan, no se lee la diapositiva ni el código y se explica con palabras propias. **Ensayar con cronómetro:** cada uno tiene unos 2 minutos y 15 segundos.

| Tiempo | Quién | Diapositiva | Qué se muestra | Idea que se dice (con sus palabras) |
|---|---|---|---|---|
| 0:00 – 0:20 | Sergio | 1. Portada | Título, integrantes, enlace al repositorio | Presenta al grupo y el tema. |
| 0:20 – 1:20 | Sergio | 2. El problema | Una compra de US$ 10 000 costó S/ 1 024 más en un año | Una pyme vende en soles pero paga en dólares, yuanes o euros. Usuario: el área de compras. Decisión: en qué moneda comprar y cuánto margen poner. |
| 1:20 – 1:40 | Sergio | 3. Solución | Los 4 módulos y quién hizo cada uno | El trabajo está dividido en obtención, procesamiento, integración y presentación; el notebook los une. |
| 1:40 – 2:40 | Sergio | 4. Obtención | Las 2 APIs, los 5 errores y la regex; luego la celda de errores en el notebook | `consultar` hace el GET con requests y controla los errores; la regex valida monedas y fechas; cada consulta queda registrada; sin internet se usa el respaldo. |
| 2:40 – 4:40 | Carlos | 5. Procesamiento | Del JSON a la tabla; luego `tabla.tail()` en el notebook | Selección, limpieza (`dropna`, `drop_duplicates`), filtro, invertir la tasa y `pivot`. `json_normalize` para el Banco Mundial. |
| 4:40 – 6:55 | Francisco | 6. Integración | Los 3 indicadores con el ejemplo del dólar; luego la tabla `final` | Variación anual, volatilidad semanal y margen sugerido. `merge` por código de país con `validate="1:1"`. |
| 6:55 – 7:40 | Javier | 7. Gráfico de líneas | Evolución con base 100 | El peso colombiano (+11,6 %) y el yuan (+9,2 %) se encarecieron. |
| 7:40 – 8:20 | Javier | 8. Gráfico de barras | Variación anual | Tres monedas subieron y cuatro bajaron; la misma compra a China costó ~9 % más. |
| 8:20 – 9:00 | Javier | 9. Gráfico de dispersión | Inflación vs. volatilidad | Más inflación, moneda más inestable; México es la excepción. |
| 9:00 – 9:45 | Javier | 10. Recomendación | Márgenes de 3 %, 5 % y 8 % + limitaciones | Margen según el riesgo de cada moneda; tasas de referencia, un año de datos, inflación con retraso. |
| 9:45 – 10:00 | Sergio | 11. Cierre | Ramas, pull requests y bitácora de IA | Cada uno trabajó en su rama; usamos IA como apoyo y verificamos las cifras. |

Las notas del orador de cada diapositiva tienen el guion completo de quien expone.

## Demostración en vivo
Sergio ejecuta el notebook con **Ejecutar todo** al inicio, mientras habla del problema, para que al llegar a cada parte ya estén los resultados en pantalla. Si no hay internet, aparece el aviso ⚠ y el notebook sigue con los datos guardados: se puede mencionar como parte del manejo de errores.

**Las preguntas pueden ir a cualquiera:** todos deben estudiar `docs/guia_preguntas.md`.
