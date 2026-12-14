# Bitácora de uso de IA generativa
**Herramienta:** Claude (Anthropic) · **Periodo:** diciembre 2026 · **Grupo 1:** Sergio, Carlos, Francisco y Javier

La IA se usó como apoyo para proponer alternativas, revisar errores y mejorar la documentación. Todas las cifras se verificaron con los datos reales de las APIs y cada integrante revisó el módulo a su cargo.

| # | Responsable | Prompt (resumen) | Qué propuso la IA | Decisión | Cómo lo verificamos |
|---|---|---|---|---|---|
| 1 | Sergio | "¿Qué APIs gratuitas tienen el tipo de cambio del sol peruano y datos de países?" | Frankfurter (tipo de cambio) y Banco Mundial (inflación y PIB). REST Countries se descartó porque su nueva versión pide clave | Aceptada | Abrimos las URLs en el navegador y revisamos el JSON: Frankfurter sí incluye el sol (PEN) |
| 2 | Sergio | "¿Cómo hago que el programa funcione si en la exposición no hay internet?" | Guardar la última respuesta buena en `data/respaldo/` y usarla solo si falla la conexión | Aceptada | Ejecutamos el notebook sin internet: aparece el aviso ⚠ y los resultados son los mismos |
| 3 | Carlos | "La API da cuántos dólares compra 1 sol, ¿cómo lo convierto en soles por dólar?" | Invertir la tasa (`1 / rate`) y pasar a una tabla con `pivot` | Aceptada | Comparamos con el tipo de cambio publicado: ~S/ 3,47 por dólar en diciembre 2026 |
| 4 | Francisco | "¿Cómo mido el riesgo de cada moneda?" | Variación anual, volatilidad semanal y peor subida en 4 semanas | _(completar: aceptada o modificada, y por qué)_ | Calculamos a mano la variación del dólar: 3,469 / 3,367 − 1 = +3,0 % |
| 5 | Francisco | "¿Por qué el euro no tiene país en el Banco Mundial?" | Usar el código EMU (zona euro) | Aceptada | Revisamos que la API devuelve "Euro area" con EMU |
| 6 | Javier | "Las etiquetas BRL y COP se encimaban en el gráfico de dispersión" | Mover la etiqueta de BRL a la izquierda | Aceptada | Revisamos el gráfico generado |
| 7 | Javier | Gráficos | Líneas, barras y dispersión | Modificada: la leyenda decía "quote" y la cambiamos a "Moneda"; agregamos el valor en cada barra | Revisamos cada gráfico |
| 8 | _(cada uno)_ | _(agregar otra consulta propia)_ | | | |

## Lo que rechazamos o corregimos
- La IA indicó que la zona euro tiene "20 países"; no lo pudimos confirmar y lo cambiamos por "varios países europeos".
- _(completar con otra corrección del grupo)_

## Reflexión sobre autoría y responsabilidad
_(Cada integrante escribe 2 o 3 líneas con sus palabras: qué decidió, qué parte puede explicar sin ayuda y por qué el grupo asume la responsabilidad del trabajo.)_

- **Sergio:**  Decidí el tema, las fuentes y la organización del repositorio, y puedo explicar el módulo de obtención. Usé la IA como apoyo, pero comprobé que todo funcionara en mi computadora con datos reales antes de entregarlo.
- **Carlos:**
- **Francisco:**
- **Javier:**  Me encargué de los gráficos, la interpretación de resultados y el notebook principal. Utilicé la IA para resolver algunas dudas y aprendí a trabajar colaborativamente con GitHub y a comunicar resultados estadísticos.
