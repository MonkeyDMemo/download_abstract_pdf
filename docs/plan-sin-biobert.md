# Plan: que decidan los agentes y no el BioBERT

Aprobado completo por el usuario el 7-dic-2026, con US$45 de nube para este
plan y aviso del costo antes de cada corrida. Lo que se mide está registrado
antes de medir: desviación 7 de `protocolo-mejoras-nov.md` y enmienda 9 de
`protocolo-tanda2.md`. Origen: sesión con el asesor del
4-dic (comité, presentación v4). Próxima sesión: viernes 11-dic. Cierre del
servicio social: 29-dic.

## 1. Lo que pidió el asesor

| # | Petición | Estado hoy |
|---|---|---|
| A1 | Revisar por qué «solo cuerpo» tiene más relaciones que «resumen y cuerpo» (lámina 6) | Las tres filas son una partición (`grn_verificacion/fuentes.py`, `_clase`): «resumen y cuerpo» es «en los dos». Falta contar cuánto mueve el colapso de oraciones idénticas (`etapa2/red.py`) y confirmar la unidad de «en la base curada» |
| A2 | Mandar las candidatas directo a los agentes, sin el filtro del BioBERT | En la muestra del experto ya está medido (sección 2). En la red falta hacerlo (sección 3) |
| A3 | Mejorar el prompt con ejemplos | Por hacer; ver el límite en la sección 5 |
| A4 | Guardar por qué decide el agente | Ya se guarda (`veredictos.jsonl`: `motivo` y `fragmento` en más del 98 % de los veredictos). No llega a `red_evidencias_juez.tsv` ni al visor |
| A5 | Revisar juntos aceptadas y rechazadas, y devolverle los patrones al prompt | Falta la hoja para esa revisión |
| A6 | Leer el artículo del grupo de la UNAM (Romero-Vilchis et al., 2026, doi 10.3389/frai.2026.1788196) | Por leer completo |

## 2. Lo que ya está medido (corte de 100 de la tanda 2, experto a ciegas)

La tanda 2 se sorteó de las oraciones candidatas (bronce), no de la red. El
jurado leyó las 100, no las 67 que acepta el BioBERT.

| Flujo | Acepta | Correctas | Precisión | Conserva (de 39) |
|---|---|---|---|---|
| Candidatas, sin filtro | 100 | 39 | 39 % | 100 % |
| Candidatas → BioBERT y reglas de la red | 67 | 32 | 47.8 % | 82.0 % |
| Candidatas → jurado de 3 modelos (sin BioBERT) | 48 | 35 | 72.9 % | 89.7 % |
| Candidatas → jurado de agentes (sin BioBERT) | 44 | 33 | 75.0 % | 84.6 % |
| Candidatas → BioBERT → jurado (lo que hace la red hoy) | ? | a lo más 32 | **sin medir** | a lo más 82.0 % |

- Sin BioBERT el jurado conserva 35 de 39; pasando antes por el BioBERT no
  puede conservar más de 32.
- La última fila se calcula con los votos que ya existen (US$0), después de
  registrar la enmienda. Puede salir con más precisión que el jurado solo.

## 3. Lo que el BioBERT decide en la red

| | Red de agosto (corrida 29) | Red amplia (corrida 31) |
|---|---|---|
| Parejas regulador–gen entre las candidatas (sin autorregulación) | 14,522 | 19,894 |
| Ya son aristas de la red | 13,065 (90 %) | 17,982 (90 %) |
| Nunca llegan al jurado | 1,457 | 1,912 |
| Oraciones de esas parejas | 1,631 | 2,154 |
| Filas de la base que la red pierde entre la candidata y la arista | a lo más 61 | a lo más 74 |
| Aristas «sin respaldo» con oraciones que el jurado no leyó | 2,035 | 6,451 |
| Oraciones sin leer de las aristas «sin respaldo» | 23,160 | 43,726 |

El BioBERT hoy decide tres cosas: qué parejas no llegan al jurado (1 de cada
10), qué oración de cada arista lee el jurado (la de mayor probabilidad) y el
signo.

## 4. Pasos

| Paso | Qué | Costo | Cuándo |
|---|---|---|---|
| P0 | A1: contar el efecto del colapso; confirmar la unidad de «en la base»; rehacer la tabla con las uniones (cuerpo 9,533; resumen 2,334) | US$0 | lun–mar |
| P1 | Registrar la enmienda y calcular la fila que falta de la sección 2; la misma tabla en la tanda 1 | US$0 | lun–mar |
| P2 | A4: `motivo` y `fragmento` de cada juez como columnas de `red_evidencias_juez.tsv`; verlos en el visor y en el MCP | US$0 | mar |
| P3 | A5: hoja para la revisión conjunta: aceptadas y rechazadas con su motivo, sorteadas de la red, fuera de las tandas 2 y 3 | US$0 | mié |
| P4 | A2 en la red de agosto: el jurado lee las 1,631 oraciones de las 1,457 parejas que nunca vio. Red nueva = la de hoy más las que el jurado acepte; contraste en el servidor, una vez | US$3.75 | mié |
| P5 | A6: lectura crítica del artículo | US$0 | jue |
| P6 | Segunda lectura: 2 oraciones más en cada arista «sin respaldo» con evidencia sin leer (3,535 oraciones), elegidas sin la probabilidad del BioBERT | US$8.13 | 14–18 dic |
| P7 | A3: prompt con ejemplos; se itera solo con la tanda 1 y con lo que salga de P3; se congela con su huella | unos US$0.5 por vuelta | 14–18 dic |
| P8 | Lo mismo que P4 y P6 en la red amplia | US$4.95 y US$22 | si hay presupuesto |
| P9 | Memoria técnica y láminas 2, 5, 6, 7 y 15 | US$0 | 21–28 dic |

Una oración cuesta unos US$0.0023 con los tres jueces. Alternativa sin nube:
`qwen3:8b` en el servidor (71.7 % y 84.6 % en la prueba, unos 4 s por
oración); da un voto, no los niveles de tres votos.

## 5. Reglas de medición (antes de medir)

- **A2 es una instrucción del asesor, no una hipótesis.** La tabla de la
  sección 2 documenta su efecto; no hay criterio de adopción.
- **Tanda 1:** desarrollo; única fuente de ejemplos, junto con la hoja de P3.
- **Tanda 2, corte de 100:** solo la fila que falta, con votos que ya
  existen. Es otro uso de la prueba y así se reporta. Nadie lee sus ítems.
- **Tanda 3:** intacta.
- **Ningún ejemplo** sale de las tandas 2 y 3 ni de la base curada.
- **El prompt nuevo no tiene prueba limpia** en la población de la tanda 2:
  se reporta con cifras de desarrollo. Las filas 101 a 200 de la tanda 2
  nunca se anotaron.
- **El signo** sigue saliendo del BioBERT, como columna, hasta medir el del
  jurado.
- **La red oficial** (corrida 4) y las corridas 29 y 31 no se pisan: la red
  nueva es una corrida aparte.

## 6. Para decidir el viernes

1. ¿La autorregulación entra a la red? Hoy se excluye por regla (356 parejas
   en agosto).
2. ¿El corte de 100 se abre como desarrollo? Daría los errores reales del
   jurado para el prompt, y dejaría sin prueba al jurado.
3. ¿Alguien anota a ciegas las filas 101 a 200 de la tanda 2? Sería la prueba
   limpia del prompt nuevo.

## 7. Riesgos

- **El efecto será chico:** el jurado ya ve 9 de cada 10 parejas.
- **La fila que falta puede favorecer al BioBERT** en precisión.
- **La tanda 1 enseña poco:** ahí el jurado tiene 6 aceptaciones equivocadas
  (88/94) y en la prueba 13 de 48.
- **100 oraciones** solo separan diferencias de unos 15 puntos.
