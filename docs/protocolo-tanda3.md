# Protocolo de la tanda 3: la precisión del agente curador

Escrito el 27 de noviembre de 2026, antes de sortear la muestra y antes de
que el experto anote. El usuario lo pidió («la A»): 100 relaciones que el
agente curador agrega a la red, anotadas a ciegas por el mismo experto de las
tandas 1 y 2. Es trabajo exploratorio para la tesis
(`docs/agente-curador.md`); no cambia la red oficial ni las cifras del
servicio social.

## Por qué

El agente se midió dos veces contra la base curada (cobertura) y con el
jurado como segunda opinión, pero los jueces del jurado son de las mismas
familias de modelos que los lectores. Falta la precisión medida por un
humano. Es la única cifra que permite decir qué tan confiable es lo que el
agente agrega.

## La muestra

- **Población:** las relaciones válidas de los dos lectores sobre la
  corrida 29 del bronce (`salidas/ouroboros/curador/c29_gptoss120b/` y
  `c29_qwen235b/`, segunda prueba, con la cita completada y la capa de
  nombres) **que no tienen ningún par de locus en la red de la corrida 29**
  (`salidas/derivadas/c29_locus/red.tsv`). Son las relaciones que el agente
  agrega. Una relación con la flecha contraria a una arista de la red sí
  entra: es otra relación.
- **Tamaño:** 100. **Semilla:** 20261130. Al azar sobre la lista ordenada de
  relaciones distintas (`curador.muestra`), una vez.
- **Comando:**

      .venv-ouroboros/Scripts/python.exe -m grn_ouroboros.cli muestra-curador \
        --relaciones salidas/ouroboros/curador/c29_gptoss120b/relaciones.tsv --lector gptoss120b \
        --relaciones salidas/ouroboros/curador/c29_qwen235b/relaciones.tsv --lector qwen235b \
        --corrida-bronce 29 --n 100 --semilla 20261130 \
        --fuera-de salidas/derivadas/c29_locus/red.tsv \
        --hoja salidas/ouroboros/curador/tanda3/hoja.csv \
        --contexto salidas/ouroboros/curador/tanda3/contexto.csv \
        --llave salidas/ouroboros/curador/tanda3/llave.csv

- **Cada ítem** son las oraciones que cita el agente (de 1 a 3, unidas en el
  orden del artículo), con el regulador como entidad 1 y el blanco como
  entidad 2, con el nombre que les dio el lector. El experto no ve el efecto
  que dijo el agente ni qué lector lo dio.
- **La página** es la portátil de siempre (`revision_portatil.py
  exportar-html`), con `docs/guia-anotacion-tanda3.md`: la guía de las tandas
  1 y 2 más un párrafo sobre los textos de varias oraciones.
- Las huellas de la hoja, la llave y la página se anotan abajo, en la
  enmienda 1, antes de entregarla.

## Lo que se mide

Con `python -m grn_verificacion.precision_curador --anotacion A --llave L
[--jurado J]`, que solo imprime conteos:

- **Principal: precisión con dirección.** Correcta = `relacion` `si` y
  `direccion` `1>2`. `dudoso` cuenta en el denominador y nunca en el
  numerador; un ítem sin anotar sale y se cuenta aparte. Con su intervalo de
  Wilson al 95 %.
- **Secundarias, sin regla:** invertidas entre los `si`; signo del agente
  sobre las correctas con signo `+` o `-` del experto (`regulates` cuenta
  como error) contra «siempre +»; la precisión por lector (los dos, solo
  gpt-oss-120b, solo Qwen3-235B), por número de citas y por cita completada
  por el programa.
- **Con el jurado** (si se corre, abajo): precisión de lo que el agente
  propone y el jurado confirma, y cuántas de las correctas retiene.

## Cómo se lee, fijado antes

Las cifras de comparación son de la tanda 2 (100 oraciones del bronce, el
mismo experto): la red oficial 47.8 % (32/67) y el jurado 72.9 % (35/48).
Son otra población (oraciones sueltas del bronce, no relaciones del agente),
así que la comparación es orientativa.

| Precisión del agente | Se dice |
|---|---|
| Al menos 72.9 % | Lo que agrega el agente es tan confiable como lo que deja pasar el jurado |
| Entre 47.8 % y 72.9 % | Más confiable que la red sin filtro, menos que el jurado: conviene filtrarlo |
| Menos de 47.8 % | No es más confiable que la red sin filtro |

Con 100 ítems el margen es de unos ±10 puntos; si el intervalo cruza un
umbral, se dice.

## El jurado sobre la misma hoja (opcional)

Si el usuario lo aprueba, el jurado v1 (los tres jueces, `anotador_v1.md`,
umbral 1 de 3) lee la hoja **antes de que el experto empiece**, con tope de
US$0.5. Sus respuestas no se miran ítem por ítem; solo entran a
`precision_curador --jurado`.

## Ceguera

- El experto no ve las respuestas del agente ni del jurado.
- Ninguna sesión de Claude abre la anotación del experto ni las respuestas
  del jurado sobre esta hoja: solo las cifras de `precision_curador`. La hoja
  y la llave las arma el programa; no se leen ítem por ítem antes de medir.
- El CSV del experto vive fuera de git (`salidas/`), con respaldo en el
  servidor, como las tandas 1 y 2.
- Se mide una sola vez, con la anotación completa. Un corte intermedio solo
  si se registra antes como enmienda.

## Lo que ya se sabía al escribir esto

- La primera y la segunda prueba contra la base curada (aporta: 867 de 1,560
  con la red); en la segunda, el signo nuevo acierta 91 % contra la base.
- El jurado confirmó 185 de 200 relaciones de una muestra de toda la
  población (con las que la red ya tenía), y 13 de 15 de las de cita
  completada.
- Nada de la tanda 3 se ha visto: no existe todavía.
