# El jurado de subagentes (diseño, 28-nov-2026)

Trabajo exploratorio para la tesis. La red oficial, el jurado v1 y las cifras
del servicio social no cambian. Escrito antes de programar y antes de gastar.

## Qué es

Un juez de oraciones hecho de varios agentes de Strands con tareas chicas, en
vez de tres modelos que contestan lo mismo. Recibe lo que hoy recibe el
jurado (la oración o el texto citado, las dos entidades y el contexto) y
contesta con la rúbrica de siempre (`docs/rubrica-anotacion.md`).

| Subagente | Qué decide | Con qué | Modelo |
|---|---|---|---|
| Lector | ¿El texto afirma que una entidad cambia la expresión de la otra? | El texto, el contexto y la guía del experto | Qwen3-235B |
| Nombres | Qué gen u operón es cada entidad; si una es otra cosa (un tag, otro organismo) | `buscar_locus`, `operon_de`, `funcion_anotada` (ya existen) | Qwen3-235B |
| Dirección | Quién regula a quién | El texto y la respuesta del lector | gpt-oss-120b |
| Evidencia | Si otras oraciones del corpus sobre el mismo par dicen lo mismo | Las oraciones candidatas de la corrida 29, de **otros** artículos, hasta 5 | Qwen3-235B |
| Coordinador | El veredicto, o la abstención | Las respuestas de los demás | gpt-oss-120b |

Ninguno es Claude: el candado de modelo de `agente.py` se aplica a cada uno.

### Los documentos se consultan, no se aprenden

Ningún subagente se entrena. Los documentos que tenemos se buscan mientras
razona, como un curador abre otro artículo. Y por la rúbrica (juzgar lo que
dice el texto, no si es cierto), **la evidencia de otros artículos no cambia
el veredicto de la oración**: sale aparte, en la columna `respaldo_corpus`
(cuántas oraciones de otros artículos coinciden, contradicen o no dicen).
El coordinador no la ve.

### Lo que no usa

Ni la base curada, ni las anotaciones de las tandas, ni los juicios del
experto. La evidencia sale del bronce (texto público), nunca de
`datos/validacion/`.

## Cómo se mide

- **Desarrollo:** la tanda 1 (198 ítems), contra el experto. Ahí se ajustan
  los prompts. Referencia: el jurado v1 en la tanda 1, 93.6 % de precisión con
  83.8 % de retención.
- **Prueba, una sola vez:** la tanda 3 (100 relaciones del agente curador),
  cuando el experto la termine, junto con el jurado v1 que ya juzgó esa hoja.
  Se registra como enmienda de `docs/protocolo-tanda3.md` antes de ver la
  anotación.
- **Regla, fijada ahora:** el jurado de subagentes reemplaza al v1 como juez
  exploratorio si en la tanda 3 su precisión con dirección es al menos la del
  v1 y retiene al menos el 80 % de las correctas. Con 100 ítems no se
  distinguen diferencias menores a unos 15 puntos; si empatan, se queda el v1,
  que es más barato.
- **Aplicarlo a la red:** las oraciones de las 1 765 aristas nuevas de la
  corrida 29 (las que el v1 juzgó el 27-nov), con su `respaldo_corpus`. Se
  reporta cuántas cambian de nivel; no reemplaza los niveles del v1 si no
  pasó la regla.

## Gasto

El usuario subió el tope de la nube a US$67 (28-nov). Costo por ítem
estimado: US$0.005 a 0.008, con 5 llamadas. Cada fase tiene su tope y la
siguiente no arranca sin reportar el costo real de la anterior.

| Fase | Qué | Tope |
|---|---|---|
| 1. Humo | 20 ítems de la tanda 1; mide el costo real por ítem | US$0.50 |
| 2. Desarrollo | Tanda 1, hasta 4 versiones; la caché reutiliza los subagentes que no cambian | US$4.00 |
| 3. Prueba | Tanda 3, una vez | US$0.80 |
| 4. La red | Las 1 765 aristas nuevas de la corrida 29 | US$14.00 |

Si la fase 1 da más de US$0.008 por ítem, se le dice al usuario antes de la
fase 2.

## Para que lo use el laboratorio: un servidor MCP

El sistema se escribe como biblioteca (`grn_ouroboros/subagentes.py`), y
encima va un servidor MCP delgado (`grn_ouroboros/mcp_servidor.py`, en
`.venv-ouroboros`, que ya trae `mcp` y `strands`). Así lo consumen los
agentes de quien lo necesite (Claude Desktop, Hermes, Strands) y la
plataforma web llama a las mismas funciones.

Herramientas, todas de solo lectura:

| Herramienta | Qué devuelve |
|---|---|
| `juzgar_oracion(texto, entidad_1, entidad_2)` | El veredicto con la rúbrica y el razonamiento corto de cada subagente |
| `buscar_locus(nombre)` | Locus de PAO1, con la capa de alias |
| `evidencia_del_par(regulador, blanco)` | Oraciones del corpus con ese par, con artículo y sección |
| `relaciones_de(gen)` | Las aristas de la red vigente que tocan ese gen, con su nivel |

Dónde corre, y por qué importa:

- **Las llaves de AWS solo viven en la laptop** (regla del proyecto). En el
  servidor del laboratorio el MCP usaría el modelo local (Ollama, Qwen3-8B en
  la GPU): gratis y más lento. Con Bedrock en el servidor haría falta una
  cuenta de AWS del laboratorio; lo decide el doctor.
- **Sin puertos abiertos:** el servidor escucha en `127.0.0.1` y se entra por
  túnel SSH, como Ollama. No hace falta otra autenticación.
- **Con tope de gasto propio** si usa la nube, y con su bitácora de llamadas.
- **Nunca expone** la base curada, las tandas ni los juicios del experto: el
  servidor MCP no tiene esas rutas.

Va después de la fase 3: primero se sabe si el jurado de subagentes sirve.

## Implementación (28-nov-2026, antes de la fase 1)

`grn_ouroboros/subagentes.py`, prompts en `grn_ouroboros/prompts/subagentes/`,
comando `python -m grn_ouroboros.cli jurado-subagentes`. Tres decisiones,
anotadas antes de gastar:

- **El subagente de nombres no llama herramientas.** El programa consulta el
  diccionario (con la capa de alias si se pide), el producto y el operón, y
  se los da en el mensaje: una llamada por ítem con costo fijo, en vez de un
  agente que decide cuántas consultas hacer.
- **La evidencia corre después del coordinador,** y solo si dijo `si`: así
  no puede cambiar el veredicto, por construcción. Las oraciones salen de
  `red_evidencias.tsv` de la corrida 29, de otros artículos (se excluye el
  PMID del ítem), hasta 5, una por artículo primero.
- **El lector, la dirección y el coordinador llevan el prompt v1 delante,**
  con un apéndice de su papel: la misma rúbrica que el jurado v1.

**Fase 1, humo:** los primeros 20 ítems de la hoja de la tanda 1 (desarrollo),
con contexto, con evidencia, tope US$0.50. Se reporta el costo por ítem, las
abstenciones y cuántas veces respondió bien cada subagente; la precisión con
20 ítems no se usa para decidir nada.

### Fase 1, hecha (28-nov)

20 ítems, 4 a la vez, 79 s. **US$0.0564 en total, US$0.0028 por ítem**
(la estimación era 0.005 a 0.008). Por subagente:

| | Llamadas | Tokens de entrada / salida, media | US$ |
|---|---|---|---|
| nombres | 20 | 867 / 102 | 0.0056 |
| lector | 20 | 3 760 / 165 | 0.0195 |
| dirección | 12 | 3 665 / 432 | 0.0097 |
| coordinador | 20 | 3 793 / 676 | 0.0195 |
| evidencia | 8 | 657 / 132 | 0.0021 |

- Ninguna abstención, ninguna respuesta truncada; los 5 subagentes dieron
  JSON válido en todas sus llamadas. 2 fragmentos no literales (cuentan como
  en el jurado v1: el veredicto vale, el fragmento se marca).
- Respaldo en el corpus: de los 11 `si`, 8 con oraciones de otros artículos
  (las 8 con al menos una que coincide, ninguna que contradiga), 2 sin
  oraciones del par y 1 sin locus.
- Con este costo, las fases que faltan cuestan unos US$0.6 por pasada de la
  tanda 1, US$0.3 la tanda 3 y US$5 las 1 765 aristas nuevas. Los topes de
  la tabla se mantienen como techo.

### Fase 2, versión 1 (28-nov): la tanda 1

200 ítems (198 anotados), con contexto, sin evidencia (no cambia el
veredicto y aquí solo se mide el juez). US$0.50, 402 s, ninguna abstención.
Contra el experto, con `jurado-barrido` (solo conteos):

| | Precisión (dirección del bronce) | Retiene | Reorientado: precisión / retiene |
|---|---|---|---|
| Subagentes v1 | 75/77 = **97.4 %** [91.0, 99.3] | 75/105 = **71.4 %** | 86/88 = 97.7 % / 59.7 % |
| Jurado v1 (k = 1) | 88/94 = 93.6 % | 88/105 = 83.8 % | 113/120 = 94.2 % / 78.5 % |
| Qwen3-235B v1 solo | 69/70 = 98.6 % | 65.7 % | 77/81 = 95.1 % / 53.5 % |

Más preciso que el jurado v1, pero **retiene menos del 80 %**: no pasaría la
regla. Las 11 aristas que reorientó estaban al revés en el bronce y las 11
quedaron bien. El sistema dice `no` de más, como el Qwen solo que hace de
lector.

**Versión 2, decidida con estas cifras y antes de correrla:** un segundo
lector de otra familia, gpt-oss-20b (el que más retiene en el jurado v1,
79 %), con el mismo prompt; dirección corre si cualquiera de los dos ve
relación; el coordinador (`coordinador_v2.md`) lee a los dos y se le dice
que los jueces tienden a decir `no` de más. Nombres, el primer lector y
dirección salen de la caché de la v1. Tope US$0.60.

### Fase 2, versión 2 y el voto (28-nov)

La v2 costó US$0.34 (nombres, el primer lector y casi toda dirección salieron
de la caché) y **no ayudó**: 74/76 = 97.4 %, retiene 70.5 %. El cuello es el
coordinador: con los dos lectores diciendo `si`, dijo `no` o `dudoso` 12
veces (conteo de las respuestas de los modelos, no del experto).

Sin gastar más, se votaron los tres jueces del sistema (el lector, el segundo
lector y el coordinador) con la regla del jurado v1
(`grn_ouroboros/separar_subagentes.py` y `jurado-barrido`):

| | Precisión | Retiene | Reorientado: precisión / retiene |
|---|---|---|---|
| Lector (Qwen3-235B + nombres) | 97.4 % | 72.4 % | |
| Segundo lector (gpt-oss-20b + nombres) | 97.6 % | 77.1 % | |
| Coordinador (gpt-oss-120b) | 97.4 % | 70.5 % | |
| **Voto, al menos 1 de 3** | 87/91 = **95.6 %** [89.2, 98.3] | 87/105 = **82.9 %** | 113/118 = 95.8 % / 78.5 % |
| Voto, al menos 2 de 3 | 79/80 = 98.8 % | 75.2 % | 93/94 = 98.9 % / 64.6 % |
| Jurado v1, al menos 1 de 3 | 88/94 = 93.6 % | 83.8 % | 113/120 = 94.2 % / 78.5 % |

**Se congela la v3:** el sistema v2 (commit de esta sección) y el voto de sus
tres jueces con al menos 1 de 3. En la tanda 1 pasa la regla (precisión de al
menos la del v1, retiene al menos 80 %), pero la diferencia con el jurado v1
(2 puntos de precisión, 1 de retención) está dentro del ruido y se eligió con
estos mismos datos: la tanda 3 decide. Gasto de la fase 2: US$0.84 de
US$4.00.

## El servidor MCP, hecho (29-nov)

`grn_ouroboros/mcp_servidor.py` (SDK `mcp` 2.1.1, el de `.venv-ouroboros`;
en el servidor del laboratorio está la misma versión). Cuatro herramientas de
solo lectura:

| Herramienta | Qué devuelve |
|---|---|
| `buscar_locus(nombre)` | El locus de PAO1, con sinónimos y la capa de alias |
| `relaciones_de(gen, maximo)` | Las aristas de la corrida 29 que tocan el gen, ordenadas por nivel (alta, media, al_reves, sin_respaldo) |
| `evidencia_del_par(regulador, blanco, maximo)` | Oraciones del corpus con ese par, con su PMID |
| `juzgar_oracion(oracion, entidad_1, entidad_2, anterior, siguiente)` | El veredicto del jurado de subagentes v3 (voto 1 de 3), lo de cada juez, el respaldo en el corpus y el costo. **Solo con `--con-juez`** |

Comprobado con un cliente MCP por stdio, en la laptop: las tres de lectura con
los datos reales (rhlR: 393 aristas; lasR–rhlR: 203 oraciones), y
`juzgar_oracion` con dos oraciones inventadas (un mutante: `si`, `1>2`, `+`,
los tres jueces de acuerdo; una clonación: `no`), US$0.006 en total.

Cómo se conecta un cliente (Claude Desktop, Hermes u otro que hable MCP por
stdio):

```json
{"mcpServers": {"regulotron": {
  "command": "C:/…/download_abstract_pdf/.venv-ouroboros/Scripts/python.exe",
  "args": ["-m", "grn_ouroboros.mcp_servidor"],
  "cwd": "C:/…/download_abstract_pdf"}}}
```

Con el juez: `"args": ["-m", "grn_ouroboros.mcp_servidor", "--con-juez",
"--perfil-aws", "default", "--tope-usd", "0.5"]`. El tope es por proceso, y
las subllamadas se guardan en `salidas/ouroboros/mcp/` (la misma pregunta no
se paga dos veces).

**En el servidor del laboratorio** (pendiente, después del push): las tres de
lectura, sin juez (allí no hay llaves de AWS), con
`--http --puerto 8765`, que escucha solo en 127.0.0.1; cada quien entra con
`ssh -L 8765:127.0.0.1:8765 <alias>` y apunta su cliente a
`http://127.0.0.1:8765/mcp`. Falta copiar `red_juez.tsv` de la corrida 29
(se hizo en la laptop). El juez en el servidor necesita la versión con el
modelo local o una cuenta de AWS del laboratorio; lo decide el doctor.
