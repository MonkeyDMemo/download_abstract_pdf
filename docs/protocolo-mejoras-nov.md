# Protocolo: mejoras de noviembre, medidas contra la base curada

24-nov-2026. Es anterior a registrar los PDF de OpenAlex del corpus de agosto,
a correr la red con ellos y a medir cualquier variante contra la base. El
usuario aprobó las opciones A a D; la E espera el permiso del asesor.

## Línea base

La corrida 20 (`salidas/flujo/corrida20_run22`), contraste del 5-nov-2026
(`salidas/contraste/CONTRASTE_corrida20.md`), estrato «sin BioBERT», 1,560
filas exigibles:

| Medida | Corrida 20 |
|---|---|
| Recall dirigido | 689/1,560 (44.2 %) |
| Cualquier dirección | 721/1,560 (46.2 %) |
| Orientación | 689/721 (95.6 %) |
| Techo (regla a con expansión) | 764/1,560 (49.0 %) |
| Acuerdo de signo, con abstención | 321/649 (49.5 %) |
| «Siempre activa», con abstención | 486/649 (74.9 %) |

## Las opciones: una regla cada una, sin variantes

- **A. Más texto.** Entran los PDF de OpenAlex del corpus `v0-agosto` que
  pasan `grn_etl.openalex.es_el_articulo`, en la versión que OpenAlex guarde
  (publicada o enviada; se cuenta cuántos de cada una). Bronce `--con-pdf
  --rehacer --conservar-anteriores` (la corrida 20 no se borra), el flujo con
  el mismo modelo (`modelo_limpio_run22`) y los mismos umbrales, y el jurado
  v1 como en la corrida 20: una oración por arista y una segunda para las
  aristas sin respaldo con 2 o más artículos.
- **B1. Dirección con el jurado.** Toda arista de nivel `al_reves` con
  `votos_si` ≥ 2 se voltea (el regulador pasa a blanco). Si la arista volteada
  ya está en la red, no se duplica. Las demás no cambian.
- **B2. Signo con el jurado.** Si la red dice `regulates`, el jurado da `+` o
  `-` (`signo_agente`) y el nivel es alta o media (o es una arista volteada
  por B1), el signo pasa a `activates` o `represses`. Una arista a la que la
  red ya le dio signo no cambia.
- **D. Cortes por nivel de confianza.** Cuatro redes derivadas, de menor a
  mayor: solo alta; alta y media; alta, media y las volteadas por B1; toda la
  red con B1.
- **C. Clasificador entrenado con los veredictos del jurado.** Va después y
  lleva su propio registro antes de entrenar: qué artículos se excluyen (los
  de las tandas 1 y 2), la muestra al azar de validación y la regla de
  adopción.
- **E. Los artículos que cita la base y no están en el corpus.** No se hace
  sin permiso del asesor: la lista de artículos citados sale de la base, y de
  la base solo salen conteos.

## Qué se reporta

Sobre la base completa, estrato «sin BioBERT», con el comando `contraste` de
`origin/main` y solo conteos:

- para A, B1 y B1+B2 (sobre la corrida 20 y sobre la corrida de A): las seis
  medidas de la línea base;
- para cada corte de D: aristas, recall dirigido y pares que la base no
  registra.

Los intervalos del contraste son optimistas: las filas de un mismo artículo
no son independientes y 5 artículos reúnen 672 filas exigibles.

## Cómo se lee

- **A** mejora si el recall dirigido y el techo suben. Se reporta también
  cuánto del aumento viene de artículos en versión enviada.
- **B1** mejora si el recall dirigido sube y la orientación no baja de 95.6 %.
- **B2** se compara contra la red (49.5 %) y contra «siempre activa»
  (74.9 %), las dos con abstención. Si no supera a «siempre activa», el
  resultado es ese: el signo sigue sin ganarle a la línea base.
- **La base mide cobertura, dirección y signo; no mide errores.** Un par que
  la base no registra puede ser una relación nueva. Los «pares que la base no
  registra» de cada corte se reportan como conteo, no como falsos positivos.
- Nada de esto cambia la red oficial (`corrida4_run22`) ni las cifras de las
  tandas del experto.

## Por qué no se parte la base en dos mitades

Cada opción lleva una sola regla, fijada aquí. No se elige entre variantes
mirando la base, así que no hay selección que proteger. Si después se quiere
barrer un umbral contra la base, antes se parte por artículo con semilla fija
y se registra aquí como enmienda.

## Desviación 1 (25-nov-2026): el jurado de la corrida 25, por herencia

Es anterior a lanzar el jurado sobre la corrida 25.

- **Qué decía la opción A:** el jurado v1 como en la corrida 20, una oración
  por arista y una segunda para las aristas sin respaldo con 2 o más
  artículos.
- **Qué se hace:** una oración de la hoja de la corrida 25 hereda el veredicto
  que el jurado le dio en la corrida 20 si es la misma oración, del mismo
  artículo y con el mismo par: 9,523 de las 11,214 primeras oraciones. El
  jurado lee solo las 1,691 que no estaban. Las segundas oraciones valen
  donde la corrida 20 ya las juzgó; no se juzgan segundas oraciones nuevas.
- **Por qué:** la caché de `anotar` es por carpeta y su llave lleva el
  contexto; sembrarla con los veredictos de la corrida 20 no reutilizó nada
  (sonda de US$0.10). Juzgar todo de nuevo cuesta unos US$20 y el tope es de
  US$30, con unos US$24 gastados.
- **Qué no cambia:** los tres modelos, el prompt v1, el contexto y el umbral.
  Un veredicto heredado es el que esos jueces dieron a esa oración.
- **Qué sí:** las aristas nuevas sin respaldo no tienen segunda oportunidad,
  así que sus niveles pueden quedar algo más bajos que con el procedimiento
  completo. Se reporta cuántas oraciones heredan y cuántas se juzgaron.
- **Tope:** US$4.4 entre los tres jueces.

## Desviación 2 (25-nov-2026): la opción A otra vez, con el texto del reintento

Es anterior a correr el bronce.

- **Por qué:** el reintento de descargas del 25-nov
  (`python cli.py fulltext`, solo las consultas de *P. aeruginosa*) dejó más
  texto en `v0-agosto`: de 918 a 959 artículos con XML y de 925 a 816 sin
  texto completo. El usuario pidió correr la red con él.
- **Qué se hace:** lo mismo que en la opción A y con la misma regla. Una
  corrida nueva del bronce (`--con-pdf --rehacer --conservar-anteriores`), el
  flujo con las predicciones reutilizadas de la corrida 25 y el contraste en
  el servidor. La cifra es el dirigido sobre las 1,560 filas «sin BioBERT», y
  se reporta junto a la de la corrida 25, que no cambia.
- **El jurado:** por herencia, como en la desviación 1, ahora desde la
  corrida 25. Lee solo las primeras oraciones que no tenían veredicto, con un
  tope de US$1.5 entre los tres jueces.
- **Qué no se hace:** no hay variantes ni segunda corrida con otros
  parámetros. Otra corrida solo se justifica si llega más texto.

## Desviación 3 (27-nov-2026): más texto y la capa de alias, en una corrida

Es anterior a correr el bronce. El usuario aprobó el plan de la semana el
27-nov (bitácora).

- **Por qué:** el segundo reintento de descargas trajo 288 PDF y dejó a
  `v0-agosto` con 666 artículos sin texto completo (eran 816). Además se
  agregó la capa de alias adicionales (`grn_bronce/alias.py`, 266 nombres
  de la exportación pública de operones de PGD). Las dos cosas cambian lo
  que el bronce reconoce, y cada corrida completa cuesta horas.
- **Qué se hace:** una sola corrida nueva del bronce con las dos
  (`exportar --con-pdf --alias-adicionales --rehacer
  --conservar-anteriores`, método `baseline-deterministico+pdf+alias`), el
  flujo con las predicciones reutilizadas de la corrida 27 y el contraste en
  el servidor. Las reglas de la capa se escribieron sin mirar la base
  curada; se midieron solo contra el corpus (colisiones con palabras) y
  contra el oro propio de desarrollo.
- **Qué se reporta:** el dirigido sobre las 1 560 filas «sin BioBERT», al
  lado del de la corrida 27 (737), que no cambia. Como entran dos cambios
  juntos, la diferencia no se atribuye a uno solo; se reporta cuántas
  aristas nuevas tienen en algún extremo un gen que solo nombra la capa.
- **El jurado:** por herencia desde la corrida 27, como en las desviaciones
  1 y 2. Antes de lanzarlo se le dice al usuario cuántas oraciones son y
  cuánto cuesta; tope de US$3.5 entre los tres jueces.
- **Qué no se hace:** no hay corrida con solo el texto ni con solo la capa,
  ni variantes de las reglas de la capa después de ver el contraste.

**El jurado de la desviación 3 (27-nov, antes de lanzarlo).** La hoja a una
oración por arista tiene 13 065: 10 822 heredan veredicto de la corrida 27
y 2 243 no. Juzgarlas todas costaba unos US$4.1, más que el tope escrito.
El usuario eligió juzgar **solo las oraciones de las 1 765 aristas que la
corrida 27 no tenía** (1 415 llamadas por juez, unos US$3.3), con el mismo
tope de US$3.5 (gpt-oss-120b 1.32, gpt-oss-20b 0.80, Qwen3-235B 1.38). Las
478 aristas que ya estaban y ahora sostiene otra oración quedan sin
veredicto y se reportan aparte como «no juzgadas», no como «sin respaldo».

## Desviación 4 (29-nov-2026): el corpus amplio de la búsqueda de PubMed

Antes de bajar nada. El usuario lo aprobó el 29-nov.

- **Por qué:** con el texto de `v0-agosto` el techo del dirigido es 887 de
  1 560 (56.9 %), y 362 filas solo citan artículos que el corpus no tiene.
  La búsqueda amplia del tema (la del 27-nov, 14 518 PMID) contiene 79 de
  esos 92 artículos, que sostienen 158 filas; se supo por un conteo en el
  servidor, sin sacar la lista de la base. Se baja la búsqueda entera, no
  esos 79: la selección no usa la base.
- **La consulta,** registrada como `pa_tema_amplio` y corrida con fecha de
  publicación hasta el 2026/11/27, la misma de la lista:

      "Pseudomonas aeruginosa"[Title/Abstract] AND (regulat*[tiab] OR
      transcription*[tiab] OR repress*[tiab] OR activat*[tiab] OR
      "gene expression"[tiab] OR promoter*[tiab] OR regulon*[tiab] OR
      "quorum sensing"[tiab] OR "two-component"[tiab] OR "sigma factor"[tiab])

- **Qué se hace, en orden:** resúmenes que falten (PubMed), XML de PMC,
  PDF abiertos (PMC, Europe PMC, Unpaywall) hasta donde alcance el tiempo,
  y después un corpus congelado (`amplio-20261127`) y una corrida nueva del
  bronce con el mismo método de la corrida 29
  (`baseline-deterministico+pdf+alias`).
- **Qué se reporta:** el dirigido sobre las 1 560 filas al lado de la
  corrida 29 (793), el techo, cuántas aristas tiene la red y cuántas
  aristas nuevas salen solo de artículos fuera de `v0-agosto`. La red crece
  mucho, así que su precisión sin filtro puede bajar: se reporta el nivel
  del jurado de las aristas nuevas, no solo la cobertura.
- **El jurado:** el que salga de la tanda 3, sobre las aristas nuevas y las
  oraciones sin juzgar de la corrida 29, con tope de US$15 en total; antes
  de lanzarlo se le dice al usuario cuántas oraciones son y cuánto cuesta.
- **Qué no se hace:** no se ajusta ninguna regla del bronce después de ver
  el contraste, ni se elige un subconjunto del corpus amplio con la base.

**El jurado de la corrida 29, completado (30-nov, antes de lanzarlo).** Con
la enmienda 8 de `protocolo-tanda2.md` (el jurado de subagentes v3 pasó su
regla en el corte de 100), el usuario aprobó el 30-nov:

- **Las 1 765 oraciones de las aristas nuevas** de la corrida 29
  (`juez/hoja_nuevas.csv`, 1 415 distintas) con el jurado de subagentes v3,
  con contexto y evidencia del corpus; tope US$5.5. Su voto reemplaza al del
  jurado v1 en esas oraciones; el del v1 se conserva aparte.
- **Las 4 628 oraciones de la hoja vigente que no tenían veredicto**
  (`juez/hoja_sin_juzgar.csv`, 3 758 distintas: las de aristas que ya
  estaban y ahora sostiene otra oración, y la segunda oración por arista)
  con el jurado v1; topes US$3.6, 2.2 y 3.6 (gpt-oss-120b, gpt-oss-20b,
  Qwen3-235B).
- **Después:** las anotaciones de la hoja vigente se rehacen con lo
  heredado, lo nuevo y lo del jurado de subagentes; se vuelven a calcular los
  niveles (`flujo.py --pasos juez`) y se reporta cuántas aristas hay en cada
  nivel antes y después. El contraste con la base no se vuelve a medir por
  esto: los niveles no cambian qué aristas tiene la red.
- Tope de todo: US$15. La nube queda en unos US$60 de US$67.

**Hecho (30-nov).** La corrida se cortó la noche del 29 (la laptop se
suspendió) y se retomó desde la caché el 30; nada se pagó dos veces.

| | Oraciones | Gasto |
|---|---|---|
| Jurado v1 sobre las sin juzgar: gpt-oss-120b / gpt-oss-20b / Qwen3-235B | 4 628 (19, 97 y 36 abstenciones) | US$4.01 / 2.39 / 4.28 |
| Jurado de subagentes v3 sobre las nuevas | 1 765 (7 abstenciones) | US$4.40 |
| **Total** | | **US$15.08** |

**Desviación del gasto:** el tope de cada proceso vale por corrida, y al
retomar se volvió a contar desde cero. gpt-oss-120b gastó US$4.01 contra un
tope escrito de US$3.6, y el total pasó el de US$15 por 8 centavos. Se anota
aquí; la nube queda en unos US$61 de US$67.

**Arreglo antes de votar:** `subagentes.separar` fallaba con los ítems
repetidos de la hoja (la misma oración en dos aristas: 1 765 ítems, 1 415
distintos), porque el veredicto queda con el id del primero. Ahora un ítem
repetido toma el veredicto del primero (prueba
`PruebasSeparar`). No cambia ningún veredicto.

Votos: subagentes sobre las nuevas, si 436, no 1 267, dudoso 61 (el v1 sobre
las mismas había dado si 480, no 1 240, dudoso 44); v1 sobre las sin juzgar,
si 1 702, no 2 713, dudoso 213. La hoja vigente queda con veredicto en las
19 156 oraciones (1 769 de subagentes, 4 628 del v1 nuevo, 12 759 como
estaban; la anterior, en `juez/ouroboros/anotaciones_v1.csv`).

| Nivel de las 13 065 aristas | Antes | Después |
|---|---|---|
| alta | 2 185 | **2 516** |
| media | 1 033 | 972 |
| al revés | 841 | 908 |
| sin respaldo | 9 006 | 8 669 |
| sin ningún juicio | 205 | **0** |

`red_juez.tsv` anterior: `red_juez_v1_20261127.tsv`. Las derivadas
`c29_alta` (2 516 aristas) y `c29_alta_media` (3 488) se regeneraron; su
contraste con la base no se vuelve a medir sin una enmienda.

**Enmienda (30-nov, antes de medir): el contraste de las derivadas con el
jurado completo.** El usuario lo pidió. Una vez, en el servidor, con
`contraste_derivadas.sh corrida29_run22`, sobre las derivadas regeneradas
con los nombres `c29_alta_completo` (2 516 aristas) y
`c29_alta_media_completo` (3 488), para no pisar las del 27-nov. Se reporta
la cifra principal (sin BioBERT, con dirección), el signo y la de
abstención, al lado de las del 27-nov (alta 480 de 1 560, signo 272/317;
alta y media 591, signo 307/364). Nada se ajusta después.

**Medido (30-nov, una vez, servidor en `7f6bc89`; el código del contraste no
cambió en `a8922b5`).** Cifra principal sobre las 1 560 filas, sin BioBERT:

| Red | Aristas | Recupera con dirección | Signo de acuerdo |
|---|---|---|---|
| Corrida 29 completa | 13 065 | 793 (50.8 %) | 369/431 (85.6 %) |
| Alta, 27-nov | 2 185 | 480 (30.8 %) | 272/317 (85.8 %) |
| **Alta, jurado completo** | **2 516** | **548 (35.1 %)** [32.8, 37.5] | 311/366 (85.0 %) |
| Alta y media, 27-nov | 3 218 | 591 (37.9 %) | 307/364 (84.3 %) |
| **Alta y media, jurado completo** | **3 488** | **638 (40.9 %)** [38.5, 43.4] | 339/399 (85.0 %) |

Con abstención: alta 311/521 (59.7 %), alta y media 339/601 (56.4 %), contra
«siempre activates» 72.7 % y 72.5 %. La red de confianza alta es el 19 % de
la red y tiene el 69 % de lo que coincide con la base (548 de 793; el 27-nov,
17 % y 65 %). Pares fuera de la base: 1 960 en alta, 2 765 en alta y media.

## Desviación 5 (30-nov-2026): la lista de artículos que cita la base

Antes de sacar nada del servidor. El usuario informa el 30-nov que el
asesor autorizó sacar del servidor **la lista de PMID que cita la base
curada** (la petición 1 del correo del 27-nov).

- **Qué sale:** solo los PMID que citan las filas exigibles de la base (sin
  las filas de homología y sin los artículos de `excluir_pmid_b.tsv`), uno
  por renglón, ordenados. Ni las relaciones, ni los genes, ni cuántas filas
  cita cada uno. Vive fuera de git (`salidas/fuentes/pmids_base.txt`) y en
  `$RAIZ/listas/` del servidor.
- **Para qué:** bajar los artículos citados que el corpus no tiene
  (resumen, XML y PDF) y priorizar el PDF de los citados que solo tienen
  resumen.
- **Cómo se reporta:** elegir artículos porque la base los cita y medir
  contra la misma base es en parte circular. La cobertura de una corrida que
  incluya artículos traídos con la lista se reporta **aparte** («con los
  artículos que cita la base») y no reemplaza a la cifra principal; lo que
  venga de la búsqueda amplia (desviación 4) se reporta sin esos
  artículos, para que sus cifras no se mezclen.
- **Qué no se hace:** ningún modelo ve la lista ni aprende de ella; no se
  usa para elegir aristas, oraciones ni umbrales.

**Hecho (30-nov).** La lista salió del servidor (sha256 `9e96c009325e1cb3`,
igual en los dos lados): **303 PMID** citados por las 2 077 filas
exigibles. 287 están en la búsqueda amplia y 16 no. Consulta
`pa_base_citados` (el texto de la consulta lleva los PMID y vive fuera de
git, en `salidas/fuentes/`):

- resúmenes: 288 ya estaban en la base local, 15 nuevos;
- XML de PMC: 5 de los 15 nuevos;
- PDF: 61 nuevos en dos pasadas (55 y 6); 54 siguen en error porque el
  servicio abierto de PMC no responde (son artículos de PMC fuera del
  subconjunto abierto, o el retiro anunciado del servicio).

Corpus congelado `base-citados-20261130` (huella `2210e62062875e10`), solo
para reportar aparte: 303 artículos, 115 con XML, 160 con PDF y **105 sin
texto completo**. Los 105 se pueden pedir a la biblioteca de la UNAM
(`cli.py export --pendientes`).

## Desviación 6 (1-dic-2026): el corpus se congela y salen dos corridas

Antes de convertir, congelar o correr nada. El usuario aprobó el 1-dic
congelar con lo que hay, para medir antes del 2-dic.

- **Con qué se congela.** La descarga de PDF de la búsqueda amplia se
  detuvo sola a las 00:50 del 1-dic (la laptop se suspendió) en 4 452 de
  11 241 pendientes. No se reanuda hasta que las dos corridas del bronce
  terminen, para que las dos lean el mismo texto. La carpeta de PDF bajados
  a mano está vacía: no entra ninguno.
- **Corpus A, `amplio-20261127`** (el de la desviación 4): los artículos de
  `v0-agosto` más los de la consulta `pa_tema_amplio`, 14 637 en total
  (2 240 de los 2 361 de agosto ya están en la búsqueda amplia; se suman los
  otros 121 para que la comparación con la corrida 29 no pierda artículos).
  Con XML 5 639, solo con PDF 1 153, solo con resumen 7 845. La lista de la
  base no interviene en quién entra.
- **Corpus B, `amplio-base-20261201`:** el A más los 15 artículos de
  `pa_base_citados` que no están en él (14 652). Es el de la cifra «con los
  artículos que cita la base» de la desviación 5.
- **Lo que la lista le adelantó al A.** La pasada de la desviación 5 bajó 57
  PDF de artículos que también son del A. 53 tienen XML, y el bronce no lee
  el PDF de un artículo con XML; 3 los bajó también la pasada amplia; **1**
  solo existe porque la lista lo pidió (la pasada amplia lo intentó y
  falló). El texto de ese PDF se aparta de la carpeta mientras corre el
  bronce del A y se regresa para el B. Conteos hechos con las funciones de
  `grn_etl.db` y el registro de la descarga; no se imprimió ningún PMID.
- **Las dos corridas,** con el método de la corrida 29
  (`baseline-deterministico+pdf+alias`, sin `--rehacer`: son corpus nuevos y
  no tocan ninguna corrida publicada): primero el bronce del A y el del B,
  después `flujo.py` del A reutilizando las predicciones de la corrida 29, y
  el del B reutilizando las del A. Todo en la laptop, sin nube.
- **Qué se mide, una vez, en el servidor:** lo de la desviación 4 para el A
  (el dirigido sobre las 1 560 filas al lado de las 793 de la corrida 29, el
  techo, las aristas y cuántas salen solo de artículos fuera de
  `v0-agosto`), y **aparte** lo mismo para el B. La cifra principal es la
  del A. Nada se ajusta después de ver el contraste.
- **El jurado:** quedan unos US$5 de la nube; no alcanza para todas las
  aristas nuevas. Qué se juzga se decide con los conteos de la corrida,
  sin mirar el contraste, y se le dice antes al usuario cuánto cuesta. Las
  aristas que ya estaban en la corrida 29 conservan su veredicto.

**Hecho y medido (1-dic).** El bronce del A quedó como **corrida 31** y el
del B como **corrida 32** (el número 30 ya estaba usado en la base local).
La laptop se reinició sola a las 11:53 (apagado inesperado, según el registro
de Windows) con el flujo del A en el paso `capa`; se retomó a las 14:33 desde
la caché, después de borrar el candado que dejó (`.flujo.lock`, sin ningún
flujo vivo). La clasificación ya estaba completa y los archivos íntegros.

| | Corrida 29 | **A, corrida 31** | B, corrida 32 |
|---|---|---|---|
| Artículos del corpus | 2 361 | 14 637 | 14 652 |
| Oraciones candidatas | 56 889 | 108 907 | 109 015 |
| Pares clasificados | 137 113 | 217 312 (80 199 nuevos) | 217 598 |
| Aristas de `red.tsv` | 13 065 | **17 982** | 17 994 |

Contraste, una vez, en el servidor en `2eb4113` (el código del contraste no
cambió desde `7f6bc89`; `contraste_derivadas.sh <carpeta> base`; la corrida
29 pasó por el mismo guion y reprodujo 793). Las carpetas subidas coinciden
con las de la laptop por sha256. Cifra principal, sin BioBERT, sobre las
1 560 filas:

| | Corrida 29 | **A, corrida 31** | B, corrida 32 (aparte) |
|---|---|---|---|
| Recupera con dirección | 793 (50.8 %) [48.4, 53.3] | **868 (55.6 %)** [53.2, 58.1] | 870 (55.8 %) [53.3, 58.2] |
| En cualquier dirección | 826 (52.9 %) | 904 (57.9 %) | 906 (58.1 %) |
| Signo de acuerdo cuando da signo | 369/431 (85.6 %) | 409/473 (86.5 %) | 410/474 (86.5 %) |
| Con abstención | 369/734 (50.3 %) | 409/807 (50.7 %) | 410/809 (50.7 %) |
| «Siempre activates» en esas filas | 73.4 % | 73.2 % | 73.2 % |
| Techo (regla a, con expansión) | 887 (56.9 %) | **978 (62.7 %)** | 979 (62.8 %) |
| Filas que citan un artículo del corpus | 1 198 | 1 356 | 1 559 |
| Pares de la red que la base no registra | 11 655 | 16 322 | 16 332 |

- **Las aristas nuevas del A:** 4 917, y no se perdió ninguna de las 13 065.
  Las 4 917 salen solo de artículos fuera de `v0-agosto` (2 438 artículos de
  los 4 026 de la red). 2 682 son `regulates`, 1 227 `activates` y 1 008
  `represses`; 608 tienen dos artículos o más y las sostienen 9 585
  oraciones. Ninguna tiene veredicto del jurado todavía.
- **El B casi no cambia la cifra** (+2 filas, +12 aristas): con sus 15
  artículos pasan a estar en el corpus 203 filas más, pero el techo solo sube
  1. Es compatible con que esas filas vengan de tablas o material
  suplementario y no del texto; no se comprobó.
- **Pruebas en el servidor:** 2 153 OK con el intérprete del proyecto. Con el
  `python3` del sistema (3.8.10) hay 1 error en
  `pruebas.test_openalex.PruebasLlave` (`tempfile`, `KeyError: 'file'`); no
  toca el contraste. Queda pendiente de revisar.

**El jurado de las aristas nuevas de la corrida 31 (1-dic, antes de
lanzarlo).** El usuario eligió, entre juzgar todas (unos US$11, subiendo el
tope), ninguna o lo que alcance, **lo que alcance: unos US$4.6, sin subir el
tope de US$67** (van unos US$61.8). La regla se fija después de ver el
contraste, pero no usa la base ni ninguna anotación del experto.

- **Qué se juzga:** de las 4 917 aristas nuevas, las 2 235 con signo
  (`activates` o `represses`), con su oración de mayor probabilidad
  (`juez --max-por-arista 1`). Son 2 019 llamadas distintas por juez (la
  misma oración sostiene varias aristas de un operón). Orden: más artículos
  primero, después más oraciones, después `tf` y `blanco`. Las 2 682
  `regulates` quedan sin juicio.
- **Con qué:** el jurado v1 (los tres jueces, prompt `anotador_v1`, contexto
  de la corrida 31, voto 1 de 3), que es el adoptado y el más barato; el de
  subagentes costaría más de lo que queda.
- **El gasto, en dos etapas, porque el costo por llamada ha ido de US$0.0023
  a US$0.0028:** primero las 1 730 primeras del orden (1 600 llamadas
  distintas), con topes de US$1.72, 1.03 y 1.85 (gpt-oss-120b, gpt-oss-20b,
  Qwen3-235B; **US$4.60 en total**). Las 505 restantes (419 llamadas) solo si
  sobra, con topes iguales a lo que sobre de los US$4.60. Una oración que no
  alcancen a leer los tres jueces se queda sin juicio.
- **Las aristas que ya estaban conservan su veredicto:** la hoja de la
  corrida 31 se arma con todas las oraciones de la red (sin tope), y cada
  oración que el jurado ya juzgó en la corrida 29 hereda su veredicto (misma
  oración, mismo artículo, mismas entidades; `jurado_herencia.py`). El paso
  `juez` no cuenta las oraciones sin juzgar. Se comprueba que las 13 065
  aristas de la corrida 29 quedan con el mismo nivel.
- **Qué se reporta:** cuántas aristas hay en cada nivel, y las nuevas
  aparte. El contraste con la base no se vuelve a medir: los niveles no
  cambian qué aristas tiene la red.

**Hecho (1-dic): el jurado de las nuevas.** Gasto **US$4.57** de los US$4.60
(etapa 1: US$3.70 en 1 600 llamadas por juez; etapa 2: US$0.87). La nube
queda en unos **US$66.4 de US$67**.

- **Etapa 1:** las 1 730 primeras, completas (abstenciones: 3, 27 y 6).
- **Etapa 2:** de las 505 restantes, 66 compartían oración con la etapa 1 y
  no se volvieron a pedir; de las otras 439 se enviaron 397 (lo que cabía en
  lo que sobró) y gpt-oss-120b y gpt-oss-20b se detuvieron en su tope: 384
  quedaron con los tres jueces. Sus anotaciones se armaron desde la caché
  (`jurado_nuevas_signo_2c`, US$0).
- **Sin juicio quedan 54 aristas con signo** (42 que no cabían, 13 que no
  alcanzaron los tres jueces, menos lo que comparten con otras) y 2 680
  `regulates`.
- **Voto 1 de 3** sobre 2 114 oraciones: si 499, no 1 585, dudoso 29,
  abstención 1.

| Nivel | Corrida 29 | Corrida 31 | De ellas, aristas nuevas |
|---|---|---|---|
| alta | 2 516 | **2 754** | 241 |
| media | 972 | 1 080 | 110 |
| al revés | 908 | 1 064 | 156 |
| sin respaldo (rechazada o dudosa) | 8 669 | 10 341 | 1 676 |
| sin juicio | 0 | 2 743 | 2 734 |
| **Total** | 13 065 | 17 982 | 4 917 |

- **De las 2 181 nuevas con signo que se juzgaron, el jurado confirma 351
  (16.1 %):** 241 en alta y 110 en media; 156 al revés. Con dos artículos o
  más no sale mejor (56 de 371). En la corrida 29 completa, alta y media son
  el 26.7 %: lo nuevo del corpus amplio trae menos relaciones confirmadas por
  oración que lo de agosto.
- **Las aristas que ya estaban:** 13 040 de 13 065 quedan con el mismo
  nivel. 25 cambian: 14 pierden el suyo porque 36 de las 19 156 oraciones
  juzgadas ya no están entre las evidencias de su arista en la corrida 31
  (probablemente por el tope de 200 oraciones por par; no se comprobó), y 11
  lo ganan porque una oración recién juzgada también las sostiene. No se
  corrigió a mano: `red_juez.tsv` es lo que escribe el paso `juez`.

## Desviación 7 (7-dic-2026): las candidatas van al jurado sin el filtro del BioBERT

Es anterior a calcular o lanzar nada. En la sesión del 4-dic el asesor pidió
que las oraciones candidatas vayan directo a los agentes, sin el filtro del
BioBERT; que el prompt lleve ejemplos; que se guarde el motivo de cada
decisión, y revisar juntos aceptadas y rechazadas. El plan está en
`docs/plan-sin-biobert.md`. El usuario lo aprobó completo el 7-dic, con
**US$45 de nube** para este plan (el acumulado pasa de unos US$66.4 a un
máximo de US$111.4) y el aviso del costo antes de cada corrida.

**Es una instrucción del asesor, no una hipótesis:** no hay criterio de
adopción. Lo que sigue documenta su efecto.

**Qué decide hoy el BioBERT en la red** (conteos de `predicciones.jsonl` y
`red.tsv`, sin la base):

| | Corrida 29 | Corrida 31 |
|---|---|---|
| Parejas regulador–gen entre las candidatas, sin autorregulación | 14 522 | 19 894 |
| De ellas, aristas de la red | 13 065 | 17 982 |
| Nunca llegan al jurado | 1 457 | 1 912 |
| Oraciones de esas parejas | 1 631 | 2 154 |

**Paso 4, en la corrida 29 (red de agosto, juzgada entera):**

- **Qué se juzga:** todas las oraciones de las 1 457 parejas que no son
  arista (el BioBERT dijo `no_relation` o quedaron bajo el umbral), sin
  tope. La autorregulación sigue fuera: es una regla de la red, no del
  BioBERT, y cambiarla le toca al asesor.
- **Con qué:** el jurado v1 (los tres jueces, prompt `anotador_v1`, contexto
  del bronce de la corrida 29, voto 1 de 3), el mismo que juzgó el resto de
  la red. Topes: US$1.60, 1.00 y 1.75 (**US$4.35**).
- **El veredicto de cada pareja,** con las reglas de `juez.py`: alta, media,
  al revés o sin respaldo.
- **Dirección y signo de las nuevas:** la dirección es la del bronce; una
  pareja «al revés» no cuenta como confirmada. El signo es la clase del
  BioBERT cuando no fue `no_relation`; si no, `regulates`. El signo del
  jurado se guarda como columna y no se usa.
- **Qué se mide contra la base, una vez, en el servidor:**
  1. la corrida 29 más las parejas nuevas que el jurado confirma (alta o
     media), contra 793/1 560;
  2. la red de solo lo que confirma el jurado (alta y media), sin las nuevas
     y con ellas. Es el flujo «candidatas → jurado» de punta a punta.
- **Lo esperable, dicho antes:** poco. Entre la candidata y la arista la red
  pierde a lo más 61 filas de la base (techo 887, cualquier dirección 826), y
  una parte son autorregulaciones.

**Lo que no se toca:** la red oficial (corrida 4) y las corridas 29, 31 y 32.
La red nueva sale en carpeta aparte.

**Pasos 6 y 8** (más oraciones por arista «sin respaldo»; lo mismo en la
corrida 31): se registran aquí antes de lanzarlos.

**Datos externos de *E. coli* para medir el signo del jurado y afinar el
prompt (7-dic, antes de lanzarlo).** El asesor pidió revisar el artículo de
Romero-Vilchis et al. (2026, doi 10.3389/frai.2026.1788196). Sus datos son
públicos (github.com/laigen-unam/GPT-trn-reconstruction, GPL-3.0; quedan
fuera de este repositorio): las 1 562 oraciones de *E. coli* de Varela-Vega
et al. (2024), etiquetadas a mano como `activator`, `repressor`, `regulator`
o `no_relation`.

- **Son las oraciones con las que se entrenó el BioBERT heredado** (mismas
  1 562 filas y reparto de clases, `docs/ficha-modelo-bert.md`): 299 de los
  313 ejemplos de prueba de los autores están en `entity_marked_train.jsonl`.
  El BioBERT acierta ahí 97.4 % (310 ejemplos, F1 macro 0.976): es memoria,
  no una medida. El jurado no se entrenó con ellas.
- **La partición de los autores es por ejemplo:** 215 de sus 313 ejemplos de
  prueba comparten oración con uno de entrenamiento. Aquí se parte por
  artículo, antes de ver nada: `prueba` si sha256(pmid) % 5 == 0 (265
  ejemplos de 20 artículos); el resto, `desarrollo` (1 297 de 99 artículos,
  con los 12 sin PMID).
- **Qué se corre:** el jurado v1 (tres jueces, prompt `anotador_v1`, voto 1
  de 3) sobre los 1 562 ejemplos, **sin contexto** (no hay bronce de estos
  artículos). Topes: US$1.50, 0.90 y 1.65 (**US$4.05**).
- **Cómo se compara con la etiqueta, fijado antes:** el jurado dice
  `activator`, `repressor` o `regulator` si acepta (`si`) con la dirección
  regulador → regulado y signo `+`, `-` o `?`; en cualquier otro caso
  (`no`, `dudoso`, abstención o dirección contraria), `no_relation`.
- **Qué se reporta, por parte:** precisión y recall de «hay relación»; el
  acierto del signo cuando la etiqueta es `activator` o `repressor` y el
  jurado acepta, con cuántas veces no da signo; el F1 macro de las cuatro
  clases, solo como referencia frente a las cifras de los autores, que no
  son comparables (su partición repite oraciones).
- **Para qué:** (1) decidir si el signo del jurado puede sustituir al del
  BioBERT; (2) los errores de `desarrollo` se leen y de ahí salen los
  ejemplos del prompt nuevo; (3) `prueba` no se lee ítem por ítem: ahí se
  mide una vez el prompt nuevo contra el v1.
- **Lo que no es:** una medida en *Pseudomonas*. Son oraciones escogidas por
  traer un verbo de regulación (3 de cada 4 son relación) y los modelos
  pudieron verlas en su preentrenamiento. La prueba del sistema sigue siendo
  la del experto.

**Hecho y medido (7-dic): el paso 4.** El jurado leyó las 1 631 oraciones
(abstenciones: 10, 33 y 3) por **US$3.37** de los US$4.35. Voto 1 de 3: si
329, no 1 262, dudoso 40. Guiones en `salidas/fuentes/`
(`hoja_sin_biobert.py`, `red_sin_filtro.py`); la red nueva, en
`salidas/flujo/corrida29_sinfiltro` (no pisa la corrida 29).

| De las 1 457 parejas que el filtro dejó fuera | |
|---|---|
| Confirmadas por el jurado | **242 (16.6 %)**: 141 alta y 101 media |
| Al revés | 64 |
| Sin respaldo | 1 151 |
| Confirmadas que el BioBERT había clasificado `no_relation` | 153 de 813 |
| Confirmadas que quedaron bajo el umbral | 89 de 644 |

Contraste en el servidor, una vez (`contraste_derivadas.sh`; el control con
la corrida 29 derivada reproduce 793 y 369/431):

| Red | Aristas | Dirigido (de 1 560) | Cualquier dirección | Signo cuando lo da |
|---|---|---|---|---|
| Corrida 29 | 13 065 | 793 (50.8 %) [48.4, 53.3] | 826 | 369/431 (85.6 %) |
| **Corrida 29 más las confirmadas nuevas** | 13 307 | **816 (52.3 %)** [49.8, 54.8] | 849 | 362/425 (85.2 %) |
| Solo lo que confirma el jurado (alta y media) | 3 488 | 638 (40.9 %) [38.5, 43.4] | 659 | 339/399 (85.0 %) |
| **Solo lo que confirma el jurado, con las nuevas** | 3 730 | **662 (42.4 %)** [40.0, 44.9] | 683 | 332/393 (84.5 %) |

- **Quitar el filtro suma 23 filas de la base** (de 61 posibles) con 242
  aristas más. Es poco, como se dijo antes de medir, y los intervalos se
  enciman.
- **Las nuevas valen lo mismo que el resto de lo confirmado:** de las 242,
  46 tocan un par de la base (19 %); de las 3 488 confirmadas de la corrida
  29, 723 (21 %).
- **El costo es el signo:** 181 de las 242 entran como `regulates` (el
  BioBERT había dicho `no_relation`), y nueve filas de la base que tenían
  signo pasan a mixtas. Falta una fuente de signo que no sea el BioBERT; es
  lo que mide la corrida con los datos de *E. coli*.
- La confianza alta pasa de 2 516 a 2 657 aristas.

**Hecho y medido (7-dic): los datos de *E. coli*.** El jurado leyó los 1 562
ejemplos (1 060 llamadas distintas por juez; abstenciones: 0, 34 y 27) por
**US$2.39** de los US$4.05. Guiones: `hoja_externo_ecoli.py` y
`evaluar_externo_ecoli.py`; resultados en `salidas/ouroboros/externo_ecoli/`.

**Una corrección a lo que se esperaba de estos datos.** Sus `no_relation` son
casi todos de otra naturaleza que los nuestros: la etiqueta es por pareja de
*menciones*, y nuestra hoja pregunta por pareja de *nombres*. De los 493
`no_relation`, 473 están en una oración donde los mismos dos nombres también
tienen una etiqueta de relación (otra mención del mismo gen). Por nombres
solo quedan 18 grupos sin relación en desarrollo y ninguno en prueba.

- Por eso la regla fijada antes («cualquier otro caso, `no_relation`») da una
  precisión de «hay relación» de 69.1 % (985/1 425), igual a la tasa base
  (68.4 %), con 1, 2 o 3 votos y con cada juez: **no mide al jurado.** Se
  reporta porque así se registró. El F1 macro de cuatro clases (0.59) tampoco
  se puede comparar con el de los autores.
- **Estos datos no sirven para bajar los falsos positivos** ni para probar un
  prompt nuevo contra ellos: casi no traen negativos por nombres. Los usos
  (2) y (3) de arriba se retiran para ese fin.

**Lo que sí miden** (por grupo de oración y nombres; el análisis por grupo
se hizo después de ver la tabla por ejemplo, y así se declara):

| | Desarrollo | Prueba |
|---|---|---|
| Hay relación: precisión | 789/796 = 99.1 % | 171/171 = 100 % |
| Hay relación: recall (1 de 3) | 789/865 = 91.2 % | 171/177 = 96.6 % |
| Signo: lo da | 594/618 = 96.1 % | 142/146 = 97.3 % |
| **Signo: acierta cuando lo da** | **592/594 = 99.7 %** | **141/142 = 99.3 %** |
| Decir siempre `activator` (por ejemplo) | 67.9 % | 73.3 % |
| Dirección contraria a la esperada (por ejemplo) | 6 de 1 297 | 1 de 265 |

- Cuando la etiqueta es `regulator` (hay relación sin efecto claro), el
  jurado pone signo en 7 de 193: casi no lo inventa.
- **El signo del jurado es fiable en estas oraciones.** Son de *E. coli*,
  escogidas por traer un verbo de regulación, sin contexto, y los modelos
  pudieron verlas: es un techo, no la cifra en *Pseudomonas*.
- **En la red, el signo del BioBERT y el del jurado discrepan mucho:** de las
  3 488 aristas confirmadas de la corrida 29, 1 935 tienen los dos signos y
  coinciden en 1 283 (66 %). De las 1 167 `regulates`, el jurado da signo en
  362. De las 181 nuevas que entraron sin signo, lo da en 87.
- **Pendiente, sin medir:** cuál de los dos signos acuerda más con la base.
  Se registra aquí la regla antes de calcularlo.

**El signo contra la base (7-dic, antes de calcularlo).** Sobre la red de
solo lo que confirma el jurado, con las nuevas (3 730 aristas; con el signo
del BioBERT: acuerda en 332/393 = 84.5 % cuando da signo y en 332/625 =
53.1 % contando la abstención; decir siempre `activates`, 459/625 = 73.4 %).
Tres reglas, sin variantes, cambiando solo la columna `signo`:

1. **Solo el jurado:** `+` es `activates`, `-` es `represses`; si el jurado
   no da signo, `regulates`.
2. **El jurado y, si no da, el BioBERT.**
3. **El BioBERT y, si dice `regulates`, el jurado** (la regla B2 de la
   desviación 2, ahora en esta red).

El signo del jurado en una arista es el de `juez.py`: la mayoría de `+` y
`-` entre las oraciones que la confirman. Se mide una vez en el servidor y se
reportan las dos cifras de cada regla junto a la línea base. **Es
descriptivo:** qué signo lleva la red lo decide el asesor. La base ya se usó
varias veces; estas son tres comparaciones más sobre las mismas filas.

**Medido (7-dic): el signo contra la base.** Una vez, en el servidor, sobre
las 3 730 aristas confirmadas (662 filas dirigidas; 625 con signo en la
base).

| Signo de la red | Acuerda cuando da signo | Contando la abstención | Signos equivocados |
|---|---|---|---|
| BioBERT (como está) | 332/393 = 84.5 % [80.6, 87.7] | 332/625 = 53.1 % | 61 |
| **Solo el jurado** | **384/412 = 93.2 %** [90.3, 95.3] | 384/625 = 61.4 % | 28 |
| **Jurado y, si no da, BioBERT** | 443/490 = 90.4 % [87.5, 92.7] | **443/625 = 70.9 %** | 47 |
| BioBERT y, si dice `regulates`, jurado | 415/487 = 85.2 % [81.8, 88.1] | 415/625 = 66.4 % | 72 |
| Decir siempre `activates` | — | 459/625 = 73.4 % [69.8, 76.8] | |

- **El signo del jurado acuerda más con la base que el del BioBERT**
  (93.2 % contra 84.5 %; los intervalos no se enciman), lo da en más filas
  (412 contra 393) y se equivoca en menos de la mitad (28 contra 61).
- Con el BioBERT de respaldo cubre 490 de 625 con 90.4 %. Ninguna regla
  supera todavía a decir siempre `activates` cuando se cuenta la abstención;
  la de jurado y BioBERT queda dentro de su intervalo.
- Coincide con lo medido en *E. coli* y con la discrepancia de 34 % entre
  los dos signos en la red. Qué signo lleva la red lo decide el asesor.

**Hecho (7-dic): el motivo de cada juez y la hoja para el asesor.**

- `grn_verificacion/motivos.py` escribe `red_evidencias_motivos.tsv`: una
  fila por oración juzgada y juez, con su voto, su motivo y el fragmento que
  cita. En la corrida 29: las 19 156 oraciones juzgadas, las tres con el
  motivo de los tres jueces (y 1 770 con el del jurado de agentes).
- `visor_red.py` lo enseña bajo cada oración («Por qué») cuando el archivo
  existe; sin él, el visor no cambia.
- La hoja para la revisión conjunta: 60 relaciones sorteadas con semilla
  20261211 (15 de confianza alta, 15 de media, 15 sin respaldo, 5 al revés y
  10 nuevas), con la oración, el veredicto y el motivo de cada juez; ninguna
  oración de las tandas 1, 2 y 3. No es ciega: lo que se anote es material
  de desarrollo.
