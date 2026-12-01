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
        --prefijo-id m --primer-numero 3001 \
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

## Fe de erratas (27-nov-2026, antes de entregar la hoja)

El primer sorteo salió con los `id_item` `cur-0001`…, y la página portátil
exige la forma `m-NNNN`. Se agregaron `--prefijo-id` y `--primer-numero` a
`muestra-curador` y el comando de arriba lleva `--prefijo-id m
--primer-numero 3001` (de `m-3001` a `m-3100`, para no repetir los id de las
tandas 1 y 2). Es la misma muestra: misma población, misma semilla; solo
cambian los id. Nadie leyó la hoja del primer sorteo.

## Enmienda 1 (27-nov-2026): las huellas, antes de entregar la hoja

Sorteo hecho con el comando de arriba: de 9,845 relaciones válidas, 6,820
tienen un par en la red de la corrida 29 y no entraron; la muestra tiene 100
ítems de 86 artículos (45 con más de una oración citada, 11 dados por los
dos lectores, 15 con una cita completada por el programa). Estos conteos son
de la llave; ninguna oración se leyó.

| Archivo | sha256 |
|---|---|
| `salidas/ouroboros/curador/tanda3/hoja.csv` | `d39600cb04cc108287e77c5ec7e457dd314b4e24b6a96be68c478f383e2edd81` |
| `salidas/ouroboros/curador/tanda3/llave.csv` | `1fc324d4d818828ec89b319efafe4f952c15248d3449e9b6e403a89b523dc9a2` |
| `salidas/ouroboros/curador/tanda3/contexto.csv` | `12ee6ff7e7c1cc1f6517f113b4e7d47275ebe9c2c0da72b1b0846abc25690f3a` |
| `Revision_tanda3.html` (la página para el experto) | `79ae42c1e04a7c844bb6105c2408de6719beffe0999a977aa138e1fa4fad0927` |

La página dice en su encabezado la huella de la hoja (`d39600cb04cc1082`).
`precision_curador` se corre con esta llave; una anotación de otra hoja se
rechaza.

## Enmienda 2 (27-nov-2026): el jurado sobre la hoja, antes de que anote el experto

El usuario aprobó correr el jurado v1 sobre la hoja de la enmienda 1: los
tres jueces (gpt-oss-120b y gpt-oss-20b con `razonador`, Qwen3-235B con
`principal`), prompt `anotador_v1.md`, con el contexto de la hoja, en
us-west-2; umbral 1 de 3. Topes: US$0.15, 0.08 y 0.15 (a lo más US$0.38).
Sus anotaciones van a `salidas/ouroboros/curador/tanda3/jurado/` y solo se
leen con `precision_curador --jurado`, después de que el experto termine.
Antes de eso solo se reporta el gasto y cuántos ítems juzgó cada juez.

**Hecho el 27-nov.** Los tres jueces juzgaron los 100 ítems sin tocar su tope:
gpt-oss-120b US$0.0950, gpt-oss-20b US$0.0552, Qwen3-235B US$0.0931; en total
US$0.24. Los votos unidos están en `tanda3/jurado/votos/anotaciones.csv`
(respaldo en el servidor). Sus cifras no se miraron: se leen con
`precision_curador --jurado` cuando el experto termine.

Al medir:

    python -m grn_verificacion.precision_curador \
      --anotacion <CSV del experto> \
      --llave salidas/ouroboros/curador/tanda3/llave.csv \
      --jurado salidas/ouroboros/curador/tanda3/jurado/votos/anotaciones.csv \
      --json salidas/ouroboros/curador/tanda3/precision.json

## Enmienda 3 (28-nov-2026): el jurado de subagentes sobre la hoja

Antes de que el experto anote, el jurado de subagentes v3
(`docs/jurado-subagentes.md`, congelado con la tanda 1) lee la hoja de la
enmienda 1, con contexto y con evidencia del corpus, tope US$0.80:

    .venv-ouroboros/Scripts/python.exe -m grn_ouroboros.cli jurado-subagentes --version 2 \
      --hoja salidas/ouroboros/curador/tanda3/hoja.csv \
      --salida salidas/ouroboros/curador/tanda3/subagentes \
      --contexto salidas/ouroboros/curador/tanda3/contexto.csv \
      --evidencia salidas/flujo/corrida29_run22/red_evidencias.tsv \
      --llave-pmid salidas/ouroboros/curador/tanda3/llave.csv \
      --alias-adicionales --perfil-aws default --paralelo 6 --tope-usd 0.8
    .venv-ouroboros/Scripts/python.exe -m grn_ouroboros.separar_subagentes \
      salidas/ouroboros/curador/tanda3/hoja.csv salidas/ouroboros/curador/tanda3/subagentes \
      salidas/ouroboros/curador/tanda3/contexto.csv
    python -m grn_verificacion.cli jurado --umbral 1 \
      --modelo .../subagentes/jueces/lector/anotaciones.csv \
      --modelo .../subagentes/jueces/lector_b/anotaciones.csv \
      --modelo .../subagentes/jueces/coordinador/anotaciones.csv \
      --salida salidas/ouroboros/curador/tanda3/subagentes/votos

Al medir, `precision_curador --jurado .../subagentes/votos/anotaciones.csv`
da su precisión y retención sobre lo que propone el agente, junto a las del
jurado v1 (enmienda 2). Regla de `docs/jurado-subagentes.md`: reemplaza al
v1 como juez exploratorio si su precisión es al menos la del v1 y retiene al
menos 80 % de las correctas; si empatan, se queda el v1. Como en la enmienda
2, sus respuestas no se miran ítem por ítem antes de medir; solo el gasto y
cuántos ítems juzgó. El respaldo en el corpus se reporta en conteos.

**Hecho el 28-nov.** 100 ítems, ninguna abstención, US$0.38 (de US$0.80).
Votos en `tanda3/subagentes/votos/anotaciones.csv`, con respaldo en el
servidor. El registro de la corrida imprime el respaldo en el corpus en
conteos: de los ítems donde el coordinador vio relación, 19 tenían oraciones
de otros artículos (16 con alguna que coincide, 6 con alguna que contradice);
el resto no tenía oraciones del par o no tenía locus. Esos estados también
dicen, en total, cuántos ítems vio el coordinador sin relación; es un
conteo agregado y no se usa para nada antes de medir.

## Enmienda 4 (30-nov-2026): un filtro de al menos 80 % y un juez fuerte

Antes de correr el juez fuerte y antes de que el experto anote. El usuario
pidió llevar la precisión del filtro a 80 % o más.

**Paso 1, sin gasto: el voto de los seis jueces.** Se juntan los tres del
jurado v1 y los tres del jurado de subagentes v3 (lector, segundo lector,
coordinador) y se acepta con al menos k votos de `si`. En la tanda 1
(desarrollo, `jurado-barrido`, solo conteos):

| k de 6 | Precisión | Retiene |
|---|---|---|
| 1 | 93.7 % | 84.8 % |
| 2 | 95.7 % | 83.8 % |
| 3 | 95.4 % | 79.0 % |
| **4** | **100.0 % (77/77)** | **73.3 %** |
| 5 | 100.0 % | 65.7 % |

La tanda 1 es más fácil que la 2 (la red sin filtro acierta 53 % contra
39 %), y ahí todos los umbrales pasan de 93 %: no distingue cuál llega a 80 %
en una población más difícil. **Criterio, elegido después de ver esta tabla
y con lo que ya se sabía de la tanda 2** (allí el v1 solo pasó de 80 % con
3 de 3, reteniendo 72 %): el umbral de mayor precisión que retenga al menos
70 % en la tanda 1. **Queda congelado «al menos 4 de 6».** Secundario, «al
menos 2 de 6» (el de mayor precisión que retiene 75 %).

**Paso 2, con gasto: un juez fuerte, una sola prueba.** DeepSeek-V3.2 en
Bedrock (`deepseek.v3.2`, us-west-2; modelo abierto, no es Claude; se agregó
a la lista blanca solo para esto), con el prompt v1, el contexto de cada
hoja y la configuración `principal` (T 0, 512 tokens). Precio US$0.62 y
1.85 por millón de tokens de entrada y salida.

- **En la tanda 1, una vez,** con tope de US$1: su precisión y retención
  solo, y el voto de los siete jueces con k de 1 a 7. Con eso, y con el
  mismo criterio del paso 1 (mayor precisión reteniendo al menos 70 %), se
  congela **una** regla con él, en una enmienda antes de la tanda 3.
- **En la tanda 3, una vez,** con tope de US$0.6, antes de que el experto
  anote; sus respuestas no se miran hasta medir.
- **Qué se reporta en la tanda 3:** el agente con el v1, con el de
  subagentes, con «4 de 6» y con la regla del juez fuerte, en la misma
  corrida de `precision_curador --jurado` (una por filtro). Se dice que
  hay varias comparaciones y que con 100 ítems el margen es de unos ±10
  puntos: una diferencia de 5 puntos entre filtros no es una diferencia.
- **El tope de la nube no cambia** (US$67; quedan unos US$6).

## Enmienda 5 (30-nov-2026): el juez fuerte en la tanda 1 y la regla congelada

DeepSeek-V3.2 en la tanda 1: US$0.50, 2 abstenciones. **Solo, no es mejor
que los jueces que ya teníamos:** precisión 71/75 = 94.7 %, retiene 67.6 %,
κ 0.31 (los otros seis, de 0.32 a 0.44; gpt-oss-20b, el de mayor acuerdo).

El voto de los siete:

| k de 7 | Precisión | Retiene |
|---|---|---|
| 2 | 95.7 % | 83.8 % |
| 3 | 95.5 % | 80.0 % |
| **4** | **98.8 % (79/80)** | **75.2 %** |
| 5 | 100.0 % | 67.6 % |

Con el criterio de la enmienda 4 (mayor precisión reteniendo al menos 70 %)
**queda congelado «al menos 4 de 7»**. Frente a «4 de 6» cambia poco en la
tanda 1 (98.8 % y 75.2 % contra 100 % y 73.3 %). DeepSeek-V3.2 lee la hoja
de la tanda 3 una vez, con tope de US$0.6, como dice la enmienda 4.

**Hecho (30-nov).** DeepSeek-V3.2 leyó la hoja de la tanda 3: 100 ítems,
ninguna abstención, US$0.25. Votos ya calculados, sin mirarlos:
`tanda3/votos_4de6/anotaciones.csv` y `tanda3/votos_4de7/anotaciones.csv`
(respaldo en el servidor). Al medir, una corrida de `precision_curador` con
`--jurado` por cada filtro: `jurado/votos` (v1), `subagentes/votos`,
`votos_4de6` y `votos_4de7`.

## Enmienda 6 (30-nov-2026): qué se afirma con los filtros, antes de recibir la anotación

Escrita el 30-nov por la noche, después de una revisión externa de las
enmiendas 4 y 5. El experto no ha entregado nada: en `tanda3/` no hay
anotación. Corrige y acota lo que esas enmiendas dejaron abierto.

**1. Una medida principal.** De los cuatro filtros que leyeron la hoja, la
principal es **«al menos 4 de 6»**. El jurado v1 (1 de 3), el de subagentes
(1 de 3) y «4 de 7» son secundarios y descriptivos: no se elige el mejor de
los cuatro después de ver. Si un secundario sale arriba del principal, se
reporta así y no se le cambia el papel.

**2. Los seis votos no son seis jueces independientes.** Los dos jurados
usan los mismos tres modelos y el mismo prompt v1. En la tanda 1, solo con
las respuestas de los modelos (sin el experto): el mismo modelo en los dos
jurados coincide en 87 a 90 % de los ítems, y dos modelos distintos, en 84 %
en promedio. Los ítems que acepta «4 de 6» (91 de 200) contienen los 73 que
acepta el v1 con 3 de 3, y 90 de ellos están entre los 105 que acepta con 2
de 3: **«4 de 6» es un punto intermedio entre «2 de 3» y «3 de 3» del
jurado v1.** En la tanda 2 esas dos reglas dieron 33/43 = 76.7 % [62.3, 86.8]
y 28/34 = 82.4 % [66.5, 91.7]. Ese es el rango esperable, no el 100 % de la
tanda 1.

**3. El margen y lo que se afirma.** El «±10» del protocolo vale para los
100 ítems (la precisión del agente solo). La precisión de un filtro se mide
sobre los ítems que acepta, que serán menos; con 40 aceptados y 85 %
observado, el intervalo de Wilson es [70.9, 92.9]. Sobre la principal se dirá:

| Intervalo de Wilson al 95 % | Se afirma |
|---|---|
| El límite inferior pasa de 80 % | «supera 80 %» |
| Contiene a 80 % | «compatible con 80 %; no se puede afirmar que lo supere» |
| El límite superior no llega a 80 % | «no llega a 80 %» |

**4. La tasa base de la tanda 3 no se conoce.** Nadie ha medido cuánto
acierta el agente sin filtro; la tabla de lectura del protocolo usa cifras
de la tanda 2, que es otra población (oraciones del bronce). Hay indicios
de que aquí es más alta: el jurado confirmó 185 de 200 en la muestra del
curador. Por eso la cifra del filtro se reporta **siempre junto a la del
agente sin filtro**, y además: la precisión entre lo que el filtro rechaza
(sale de los mismos conteos de `precision_curador`) y la retención. Si el
agente solo ya pasa de 80 %, pasar de 80 % con el filtro no dice nada del
filtro: su aporte es la diferencia entre aceptados y rechazados.

**5. La retención mínima bajó de 80 % a 70 %.** Las reglas anteriores
(enmienda 6 de la tanda 2, el jurado de subagentes) exigían retener 80 %.
El criterio de las enmiendas 4 y 5 usa 70 %: es un cambio, y adoptarlo le
toca al asesor. Mientras tanto **«4 de 6» no es un filtro de la red:** es
una marca más estricta que se mide en esta tanda. Tampoco se puede aplicar
hoy a la red: seis votos solo existen para las 1 765 oraciones nuevas de la
corrida 29; el resto tiene los tres del v1, y su nivel «alta» ya es «3 de
3».

**6. El alcance.** Lo que salga vale para las relaciones que el agente
curador agrega. La red de confianza alta de la corrida 29 no tiene muestra
propia anotada por el experto.

**7. DeepSeek-V3.2.** `CLAUDE.md` nombra como jueces a Qwen y gpt-oss. El
usuario aprobó probar «un juez más fuerte, nunca Claude» sin nombrar el
modelo; la elección de DeepSeek-V3.2 y su entrada a la lista blanca fueron
de Hermes y quedan pendientes de su confirmación (`docs/decisiones.md`).
Todas las llamadas a Bedrock salieron de la laptop; en el servidor no hay
llaves de AWS.

**Cierre del punto 7 (30-nov-2026, antes de recibir la anotación).** El
usuario decidió cerrar la lista blanca: DeepSeek-V3.2 ya no se puede llamar
(`docs/decisiones.md`). No cambia nada de lo que se mide: sus respuestas a
la hoja ya están guardadas y «4 de 7» sigue como secundario.
