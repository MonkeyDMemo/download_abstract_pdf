# Bitácora y plan

Qué se hizo antes, qué se hizo hoy, y qué sigue. Escrito el 27 de agosto de
2026, después del comité.

Para el detalle técnico de cada punto está
[`informe-seminario-1.md`](informe-seminario-1.md); esto es el mapa.

---

## 30 de noviembre de 2026 — subagentes en la tanda 2 y el jurado completo de la corrida 29

- **El jurado de subagentes v3 en el corte de 100 de la tanda 2** (enmienda 8
  de `protocolo-tanda2.md`, registrada antes): precisión 33/44 = 75.0 %,
  retiene 84.6 %; el jurado v1, 72.9 % y 89.7 %. Pasa la regla; empate
  dentro del ruido. US$0.34.
- **El jurado completo de la corrida 29:** subagentes en las 1 765 oraciones
  nuevas y el v1 en las 4 628 sin juzgar, US$15.08 (8 centavos sobre el
  tope, anotado). Ninguna arista sin juicio; alta 2 185 → 2 516.
- **Contraste** (enmienda antes de medir): alta recupera 548 de 1 560
  (35.1 %, eran 480), alta y media 638 (40.9 %, eran 591); signo 85 %.
- La corrida se cortó la noche del 29 por suspensión de la laptop y se
  retomó desde la caché. La descarga de PDF del corpus amplio sigue (102 al
  30-nov). Nube: unos US$61 de US$67.

---

## 28 de noviembre de 2026 (noche) — el jurado de subagentes, fases 1 a 3

`docs/jurado-subagentes.md` y la enmienda 3 de `docs/protocolo-tanda3.md`.

- **Fase 1:** 20 ítems, US$0.056 (US$0.0028 por ítem, la mitad de lo
  estimado), sin abstenciones.
- **Fase 2 (tanda 1):** la v1 da 97.4 % de precisión pero retiene 71.4 %; la
  v2 (segundo lector) no mejora. El voto de sus tres jueces con al menos 1 de
  3 da **95.6 % y retiene 82.9 %** (jurado v1: 93.6 % y 83.8 %); se congela
  como v3. US$0.84.
- **Fase 3:** la v3 leyó la hoja de la tanda 3 antes del experto, US$0.38. Se
  mide con su anotación.
- **Gasto del día en el jurado de subagentes:** US$1.28; la nube va en unos
  US$45.5 de US$67. La fase 4 (las 1 765 aristas nuevas, ~US$4–5) espera a
  la tanda 3.

---

## 28 de noviembre de 2026 — el jurado de subagentes: diseño y presupuesto

El usuario propuso un juez hecho de subagentes que razonan sobre la oración y
consultan los documentos que ya tenemos, y que el laboratorio pueda usar.
Diseño, regla y fases en `docs/jurado-subagentes.md`, escrito antes de
programar. **El usuario subió el tope de la nube de US$45 a US$67** (US$22
más: construirlo, medirlo y aplicarlo a las 1 765 aristas nuevas de la
corrida 29). Gastado al 28-nov: unos US$44.2. Se expone después como servidor
MCP de solo lectura.

---

## 28 de noviembre de 2026 — los artículos que cita la base, con la corrida 29

`cobertura_articulo` en el servidor (`4b65f8a`) sobre la corrida 29, solo
conteos. Las 1 560 filas de la cifra principal, según el artículo que citan:

| | Corrida 27 | Corrida 29 |
|---|---|---|
| Artículo citado con texto completo | 968 | 992 |
| … y la relación está en una misma oración | 306 | 346 |
| Artículo citado solo con resumen | 230 | 206 |
| Solo artículos fuera del corpus | 362 | 362 |

- 24 filas pasaron de «solo resumen» a «texto completo» con los PDF nuevos.
- Con el artículo completo en mano, la relación está en una misma oración en
  35 % de las filas (eran 32 %); en 39 % solo aparece el regulador.
- Lo de fuera no cambia: 92 artículos, 79 en la búsqueda amplia de PubMed.

---

## 27 de noviembre de 2026 (noche) — el agente curador sobre la corrida 29

Segunda prueba, con protocolo escrito antes de leer (`docs/agente-curador.md`,
commit `6fcffb2`): los dos lectores sobre la corrida 29, con la cita
completada y los alias. Solo se leyeron 154 bloques nuevos por lector.

| Contra las 1 560 filas | Dirigidas | Signo de acuerdo |
|---|---|---|
| Red de la corrida 29 | 793 (50.8 %) | 369 de 431 |
| Red + los dos lectores | **867 (55.6 %)** | **497 de 571** |
| Los dos lectores solos | 643 (41.2 %) | 528 de 555 |

- **Aporta:** +74 filas dirigidas (umbral 47) y +128 con signo de acuerdo
  (umbral 60). El signo nuevo acierta en 128 de 140 (91 %); el jurado
  confirma 185 de 200 de una muestra al azar.
- Progresión de la cifra en noviembre: 41.2 (corrida 4) → 47.2 (27) → 50.8
  (29, red sola) → 55.6 % (29 con el agente).
- Gasto US$1.20; la nube va en unos US$44.0 de US$45.

---

## 27 de noviembre de 2026 (noche) — la corrida 29: más PDF y la capa de alias

Desviación 3 de `docs/protocolo-mejoras-nov.md`, escrita antes de correr.

- **Texto.** El segundo reintento trajo 288 PDF (`v0-agosto` sin texto
  completo: de 816 a 666). Se convirtieron sin errores; el bronce lee texto
  de PDF en 742 artículos sin XML (eran 592).
- **Corrida 29 del bronce** (`--con-pdf --alias-adicionales`, método
  `baseline-deterministico+pdf+alias`) y flujo completo con las
  predicciones de la corrida 27 (22:17–22:48, todos los pasos `ok`). La
  corrida 28 no es de este trabajo.
- **Red:** 13 065 aristas (11 443 en la 27): 1 765 nuevas y 143 que se van.
  De las nuevas, 1 036 tienen en un extremo un gen que solo nombra la capa.
- **Contraste en el servidor** (`3836d60`, una sola vez), las 1 560 filas
  «sin BioBERT»:

| | Corrida 27 | Corrida 29 |
|---|---|---|
| Dirigidas | 737 (47.2 %) | **793 (50.8 %)** |
| Cualquier dirección | 770 | 826 |
| Techo (regla a con expansión, mismas 1 560 filas) | 820 (52.6 %) | 887 (56.9 %) |
| Regla b (oración del artículo citado) | 337 | 371 |
| Signo de acuerdo | 335 de 387 | 369 de 431 |
| Siempre activa en esas filas | 291 de 387 | 326 de 431 |
- Como entraron juntos el texto y la capa, los 56 puntos de filas no se
  atribuyen a uno solo.
- **Jurado** (el usuario eligió juzgar solo las aristas nuevas; anotado en
  el protocolo antes de lanzarlo): 1 765 oraciones, 1 415 llamadas por juez.
  Sí 480, no 1 240, dudoso 44, una abstención. **Gasto US$3.28**
  (gpt-oss-120b 1.2422, gpt-oss-20b 0.7261, Qwen3-235B 1.3157), dentro de
  los US$3.5. Total de la nube: unos US$42.8 de US$45.
- Hoja vigente a 2 por arista: 19 156 oraciones; 1 770 nuevas, 12 758
  heredadas y 4 628 sin juzgar. Por arista solo quedan 205 sin ningún
  juicio: las demás tienen otra oración ya juzgada.
- **Niveles:** alta 2 185, media 1 033, al revés 841, sin respaldo 9 006
  (incluye las 205 sin juicio). En la 27: 2 009, 902, 769 y 7 763.
- **Contra la base**, las 1 560 filas:

| | Aristas | Dirigidas | Signo de acuerdo |
|---|---|---|---|
| Corrida 29, alta | 2 185 | 480 (30.8 %) | 272 de 317 |
| Corrida 29, alta y media | 3 218 | 591 (37.9 %) | 307 de 364 |
| Corrida 27, alta / alta y media | 2 009 / 2 911 | 465 / 565 | — |

  La alta es 17 % de la red y trae 61 % de lo que se recupera (480 de 793).

---

## 27 de noviembre de 2026 — plan de la semana y lo primero que salió

El servicio tiene una semana más, hasta el miércoles 2 de diciembre por la
tarde. El usuario aprobó el plan: ampliar el diccionario, completar la cita
con la oración vecina, reintentar descargas, leer los 40 artículos nuevos
con el agente, contar en el servidor cuántos artículos citados están en la
búsqueda amplia de PubMed, y actualizar la memoria y las diapositivas. Bajar
los artículos citados sigue pendiente del permiso del doctor.

- **Reintento de descargas** (`salidas/fuentes/reintento_20261127.log`,
  respaldo `grn_respaldo_antes_reintento_20261127.db`). XML: nada pendiente.
  PDF: en curso, y hoy sí llegan: 89 en los primeros 124 intentos, todos de
  Europe PMC. Los artículos de `v0-agosto` sin texto completo bajaron de 816
  a 727 a esa altura. El servicio abierto de PMC no respondió en 31.
  *(Una primera versión de esta entrada decía que había llegado 1 PDF en 97
  intentos: conté mal el registro.)*
- **Conteo contra la búsqueda amplia.** `cobertura_articulo --lista-pmids`
  recibe una lista pública y devuelve conteos; no acepta listas de menos de
  1 000 PMID, para que no sirva de consulta de pertenencia. La lista es la
  búsqueda de PubMed del tema al 27-nov: 14 518 PMID
  (`salidas/fuentes/pubmed_tema_pmids.txt`); 2 235 de los 2 356 artículos
  leídos están en ella.
  **Corrido en el servidor** (`3836d60`, corrida 27, una sola vez; los
  grupos salen iguales que en la medición del 25-nov). En las 1 560 filas de
  la cifra principal, la base cita 92 artículos que el corpus no tiene, y 79
  están en la búsqueda amplia. De las 362 filas que solo citan artículos de
  fuera, 158 citan alguno de esos 79. Las otras 204 cuelgan de, a lo más, 13
  artículos que la búsqueda tampoco encuentra (una fila de la base no trae
  PMID y puede estar entre ellas). Cuadra con la concentración que ya
  reporta el contraste: los 5 artículos con más filas reúnen 672.
  Lectura: ampliar el corpus a la búsqueda amplia pondría al alcance hasta
  158 filas (10 % de la base) sin sacar del servidor la lista de la base.
  Es un techo: con el artículo completo en mano, hoy se recupera en la misma
  oración una de cada tres filas (306 de 968).
- **Completar la cita** (`curar --completar-citas`): 9 a 10 % más relaciones
  válidas en desarrollo, sin mover el oro propio. Detalle en
  `docs/agente-curador.md`.
- **El diccionario no se puede ampliar como estaba planeado.** El plan decía
  Pseudomonas Genome DB, que es una vía cerrada por regla del proyecto. Las
  fuentes de NCBI no traen esos nombres (resuelven 7 de 1 017). La
  exportación pública del curador de PGD que ya usa `grn_operones` da 272
  nombres nuevos y rescataría 5 a 7 % más relaciones del agente, no el 37 a
  40 % que se había estimado como tope.
- **Decisión del usuario: entran esos nombres.** Quedaron como una capa
  aparte, `grn_bronce/recursos/alias_adicionales.tsv` (266 nombres para 266
  genes), sin tocar `genes_pao1.tsv` ni `etapa2/`. Cada alias se reconoce
  solo como `kinB` o `KinB`: medido en el corpus, sin esa regla `pcr2`
  casaba con el vector `pCR2.1` y `mepM` con la sigla de meropenem. El
  agente la usa con `curar --alias-adicionales`; en desarrollo, con la cita
  completada, da 14 a 16 % más relaciones válidas. El bronce aún no la lee.
  También se le pedirá la anotación completa al curador de PGD.
- Nube: US$0 hoy. Las lecturas se recalcularon desde la caché.

---

## 26 de noviembre de 2026 — el agente curador contra la base curada (fase 3)

Protocolo, cifras y lectura completos en `docs/agente-curador.md`. El
usuario aprobó los dos lectores, la regla y el gasto. Es trabajo de la tesis
y exploratorio: la red oficial y las cifras del servicio social no cambian.

Orden de los hechos: protocolo con commit (`038fa73`), lectura del corpus,
exportación con commit (`11dbb97`, `2ba05f2`), una sola medición en el
servidor (`18c8c16`).

- **Lectura.** Los 2 356 artículos de la corrida 27 con gpt-oss-120b y
  Qwen3-235B, prompt v0. Válidas: 3 257 y 4 671 relaciones; entre los dos,
  2 809 pares de locus, 853 que la red no tenía.
- **La unión se hace por par de locus** (`etapa2/red_curador.py
  --carpeta-contraste`): unir por nombre fabricaría pares «mixtos» en el
  contraste. La corrida 27 reescrita así da en el servidor lo mismo que la
  original (737, 770, 335 de 387).

| | Dirigidas de 1 560 | Signo de acuerdo | Signo contrario |
|---|---|---|---|
| Red (corrida 27) | 737 (47.2 %) | 335 de 387 | 52 |
| Red ∪ los dos lectores | 786 (50.4 %) | 437 de 504 | 67 |
| Los dos lectores solos | 553 (35.4 %) | 446 de 476 | 30 |

- **Regla escrita antes: aporta.** Gana 49 filas dirigidas (umbral 47) y 102
  con signo de acuerdo (umbral 60). El signo nuevo acierta en 102 de 117
  (87.2 %, contra 73.7 % de decir siempre «activa»). El jurado confirma 188
  de 200 relaciones de una muestra al azar.
- **Reservas.** La cobertura pasa por 2 filas. El jurado es de las mismas
  familias que los lectores. La precisión contra el experto no se puede
  medir.
- **Gasto:** US$7.42 (lectura 6.95, jurado 0.47), dentro de los US$8
  aprobados. Total de la nube: unos US$39.5 de US$45.
- Conteos en `salidas/fuentes/curador_fase3.json`.

---

## 25 de noviembre de 2026 (noche) — el agente curador: fases 1 y 2

Detalle y cifras en `docs/agente-curador.md`. Es trabajo de la tesis y
exploratorio: ninguna cifra del servicio social depende de él.

**Fase 1, el lector** (`42a83e0`): `agente.crear_lector` (Strands con
Bedrock, el mismo candado de modelo que el juez), `curador.ejecutar` (caché
por entradas, tope de gasto, tres salidas) y `python -m grn_ouroboros.cli
curar`. Humo con 8 artículos y dos modelos: US$0.03, todas las respuestas
con la forma pedida y ninguna cita inexistente.

**Fase 2, desarrollo con el patrón de oro propio** (`6e76777`, `6f70cba`):
los 312 artículos que cita el patrón, con gpt-oss-120b y Qwen3-235B y dos
prompts. Medido con `etapa2/evaluar_curador.py`, que entra a la lista blanca
de `test_contaminacion.py` como evaluador.

| | Recupera de 176 | Signo correcto | Sin signo |
|---|---|---|---|
| Red del paso 2 (corrida 27, 2 356 artículos) | 140 | 102 | 32 |
| gpt-oss-120b, v0 (312 artículos) | 113 | 107 | 5 |
| Qwen3-235B, v0 (312 artículos) | 119 | 112 | 6 |
| Red ∪ los dos lectores | 145 | 131 | 8 |

- El lector aporta sobre todo el signo. El prompt v1 no mejoró y se queda
  el v0. Dos lecturas distintas comparten entre 48 % y 69 % de sus pares.
- Es cifra de desarrollo, no medición: el prompt se ajustó mirándola, y el
  patrón no mide precisión.
- Cambios deterministas que salieron de mirar las lecturas: el blanco puede
  ser un operón del catálogo; guiones normalizados; el nombre sin «operon» o
  «gene»; la forma se valida por relación; se guarda el texto del modelo y
  se reinterpreta.
- Gasto del curador: US$3.37 (humo 0.03; primera vuelta 1.67; segunda 1.67).
  Había estimado de 1 a 1.5 para el desarrollo. Total de la nube: unos
  US$32 de US$45.

Falta, y necesita aprobación: con qué lectores se lee todo el corpus y la
regla de la prueba contra la base curada.

---

## 25 de noviembre de 2026 (noche) — el reintento de descargas, la corrida 27 y el agente curador

**El reintento** (`python cli.py fulltext`, solo las consultas de
*P. aeruginosa*; respaldo `grn_respaldo_antes_reintento_20261125.db`)
terminó sin error. El OA Service de PMC siguió sin responder; lo que entró,
entró por XML de PMC y por PDF de Europe PMC.

| Corpus | Con XML | Sin texto completo |
|---|---|---|
| `v0-agosto` | de 918 a 959 | de 925 a 816 |
| `nuevos-20261104` | de 0 a 23 | de 13 a 11 |

De los 816 de agosto, unos 600 no están en PubMed Central.

**La corrida 27** (desviación 2 de `docs/protocolo-mejoras-nov.md`, escrita
antes; respaldo `grn_respaldo_antes_corrida_reintento_20261125.db`):
112 PDF convertidos, bronce con `--con-pdf --rehacer
--conservar-anteriores` (48,828 oraciones candidatas; 592 documentos con
texto de PDF, huella `e9ddff695e346626`) y flujo con las predicciones de la
corrida 25 (110,654 reutilizadas y 8,055 clasificadas).

| | Corrida 25 | Corrida 27 |
|---|---|---|
| Artículos con texto completo | 1,436 | 1,544 |
| Aristas | 11,214 | 11,443 |
| Dirigido sobre 1,560 | 732 (46.9 %) | 737 (47.2 %) |
| Cualquier dirección | 765 | 770 |
| Techo | 812 (52.1 %) | 820 (52.6 %) |
| Signo cuando lo da | 335/386 | 335/387 |
| Solo alta: aristas y dirigido | 1,971 y 470 | 2,009 y 465 |
| Alta y media: aristas y dirigido | 2,850 y 567 | 2,911 y 565 |

- **El jurado,** por herencia desde la corrida 25: 10,892 de las 11,443
  primeras oraciones heredan; leyó 551 (467 llamadas por juez): 165 sí, 355
  no y 31 dudosas. Gasto US$1.08, bajo el tope de US$1.5. Niveles: alta
  2,009, media 902, al revés 769 y sin respaldo 7,763.
- **Lectura.** 108 artículos más con texto dan 5 filas más: menos de un
  punto, como en la opción A en proporción. La confianza alta recupera 5
  filas menos que en la corrida 25: con el XML nuevo cambia la primera
  oración de algunas aristas, y con ella su veredicto. Es ruido de ese
  tamaño, no una pérdida.
- Las diapositivas del comité se quedan con las cifras de la corrida 25.
- Conteos en `salidas/fuentes/mejoras_c20.json`, clave
  `corrida27_con_reintento`.

**El agente curador.** El usuario pidió empezarlo. Es trabajo de la tesis
(`docs/decisiones.md`, 22-oct) y así queda escrito en
`docs/agente-curador.md`, con lo que se espera de él, cómo se mide y sus
fases. Fase 0 hecha (`ade66cf`): `grn_bronce.db.unidades_de` y
`grn_ouroboros/curador.py`, con el artículo en bloques de oraciones
numeradas, la forma de la respuesta y la comprobación de las citas, sin
modelo. Sobre la corrida 27: 2,356 artículos, 57.8 millones de caracteres
sin las secciones excluidas y 2,446 llamadas.

**El tope de la nube.** El usuario lo subió en US$15 para el agente curador
(de US$30 a US$45). Gastado hasta aquí: unos US$29.

---

## 25 de noviembre de 2026 (noche) — ¿tablas o material suplementario?

La cuenta de la mañana (`cobertura_articulo`) decía que en 54 % de las
relaciones el gen regulado no está en el texto del artículo citado, y lo leí
como «está en tablas». Para acotarlo corrí la medición que ya existía,
`cli tablas` (PLAN.md 3.4, punto 27), ahora sobre todos los artículos que
cita la base y no solo los 5 mayores: `--cuantos 309`, en el servidor con
`origin/main` (`ddbc10d`), corrida 25 y el XML de agosto. Solo conteos.

- Las 2,077 exigibles (todos los estratos) citan **304 artículos**: 77 con
  XML, 126 sin XML (el bronce leyó su resumen o su PDF) y **101 fuera del
  corpus**.

| Categoría | Filas | % |
|---|---|---|
| Regla b (ya cubierta por una oración del artículo citado) | 453 | 21.8 |
| Sin XML del artículo citado | 996 | 48.0 |
| Misma fila de una tabla | 1 | 0.0 |
| Misma tabla | 97 | 4.7 |
| Tabla y texto | 18 | 0.9 |
| Solo texto, en oraciones distintas | 28 | 1.3 |
| Ninguno | 437 | 21.1 |
| Autorregulación | 46 | 2.2 |

- De las 437 de «ninguno», 123 no tienen ninguno de los dos locus en el XML
  y 314 tienen uno solo.
- **Lectura.** Leer las tablas del XML daría a lo más 116 filas (5.6 %), y
  «misma tabla» es la señal débil. Lo que pesa es lo que no está en el
  artículo aunque se tenga su XML (21 %), que apunta al material
  suplementario, y el texto que no se tiene (48 %).
- **Corrección.** Las diapositivas, las tarjetas y el README decían que lo
  que falta «está en tablas». Quedaron en: no está en la prosa, las tablas
  del artículo explican poco y lo demás apunta al material suplementario y a
  los artículos que no se tienen.
- **Cautelas.** `tablas` lee solo XML, no el texto de los PDF; y es un piso,
  porque un gen nombrado de una forma que el diccionario no conoce no cuenta.
- Conteos en `salidas/fuentes/tablas_corrida25.json`; el informe, en el
  servidor (`resultados/tablas-corrida25/TABLAS.md`).

---

## 25 de noviembre de 2026 — el jurado de la corrida 25 y sus niveles contra la base

Regla: desviación 1 de `docs/protocolo-mejoras-nov.md`, escrita antes de
lanzarlo (`db93753`).

- **Qué leyó el jurado.** De las 11,214 primeras oraciones, 9,523 heredan el
  veredicto de la corrida 20 (misma oración, mismo artículo, mismo par) y
  1,691 eran nuevas. Los tres jueces del jurado v1 las leyeron con el prompt
  v1 y contexto: 1,336 llamadas por juez, porque la caché es por contenido.
  Resultado sobre las nuevas: 457 sí, 1,192 no y 42 dudosas.
- **Gasto:** US$3.07 (gpt-oss-120b 1.16, gpt-oss-20b 0.67, Qwen3-235B 1.24),
  bajo el tope de US$4.4.
- **La hoja vigente** quedó a 2 oraciones por arista, como en la corrida 20:
  16,354 oraciones; 1,709 con veredicto nuevo, 11,399 heredadas y 3,246 no
  juzgadas (segundas oraciones nuevas, que la desviación no juzga). La hoja
  que leyó el jurado se guarda como `juez/hoja_tope1.csv`.
- **Niveles de la corrida 25** (`flujo.py --corrida 25 --pasos juez`):

| Nivel | Corrida 20 | Corrida 25 |
|---|---|---|
| Alta | 1,829 | 1,971 |
| Media | 823 | 879 |
| Al revés | 735 | 759 |
| Sin respaldo | 6,667 | 7,605 |
| Aristas | 10,054 | 11,214 |

- **Contra la base** (servidor, `origin/main` en `24f949d`, 1,560 filas «sin
  BioBERT»; redes derivadas con `grn_verificacion.derivar`):

| Red de la corrida 25 | Aristas | Dirigido | Orientación | Signo cuando lo da |
|---|---|---|---|---|
| Solo alta | 1,971 | 470 (30.1 %) | 470/477 = 98.5 % | 267/303 = 88.1 % |
| Alta y media | 2,850 | 567 (36.3 %) | 567/582 = 97.4 % | 292/337 = 86.6 % |
| Toda | 11,214 | 732 (46.9 %) | 732/765 = 95.7 % | 335/386 = 86.8 % |

  La confianza alta es el 17.6 % de la red y recupera el 64 % de lo que
  recupera toda (470 de 732). En la corrida 20 eran 451, 544 y 689.
- **Por origen de la evidencia** (`cli fuentes`,
  `salidas/fuentes/fuentes_corrida25.json`): solo resumen 433 aristas (71 de
  confianza alta), resumen y cuerpo 1,952 (515), solo cuerpo 8,829 (1,385). El
  jurado confirma 25.5 % de las oraciones de resumen que juzgó, 21.8 % de las
  de XML y 22.3 % de las de PDF.
- Conteos en `salidas/fuentes/mejoras_c20.json`, clave `corrida25_jurado`.

---

## 25 de noviembre de 2026 — opción E como conteo: la base en el artículo que cita

El usuario pidió la E sin sacar de la base la lista de artículos:
`grn_verificacion/cobertura_articulo.py` (`3cf7182`), corrido en el servidor
con `origin/main`. Filas exigibles «sin BioBERT» (1,560), sobre la corrida 25;
solo conteos.

| Artículo citado | Filas | Misma oración | Mismo artículo, otra oración | Solo el regulador | Solo el blanco | Ninguno | Autorregulación |
|---|---|---|---|---|---|---|---|
| Con texto completo | 956 | 300 (31.4 %) | 85 (8.9 %) | 346 (36.2 %) | 41 | 166 | 15 |
| Solo resumen | 242 | 37 (15.3 %) | 9 | 141 | 10 | 41 | 4 |
| Fuera del corpus | 362 | — | — | — | — | — | — |

En 3 filas con texto completo los dos locus están en artículos citados
distintos. Con la corrida 20 (689 filas con texto completo): 227, 65, 263, 11
y 111.

- **Juntar oraciones da poco.** Con el artículo completo a la mano, un lector
  que una oraciones distintas ganaría a lo más 85 filas (94 con las de solo
  resumen): 6 puntos de las 1,560, y parte ya sale de otros artículos.
- **Lo que falta es el blanco.** Con el artículo completo, en 512 de las 956
  filas (54 %) el gen blanco no aparece en el texto: en 346 está el regulador
  y en 166 ninguno de los dos. Lo esperable es que esté en tablas y material
  suplementario (listas de regulones) o con un nombre que el diccionario no
  reconoce; el conteo no distingue cuál. En los de solo resumen pasa en 182
  de 242, pero ahí puede estar en el cuerpo que no tenemos.
- **Para un agente curador** la palanca no es leer mejor la prosa sino leer
  tablas. El bronce no las lee (ni las del XML de PMC), el conversor de PDF
  tampoco, y los suplementos no se bajan.
- Siguen fuera 362 filas que citan artículos que no están en el corpus.

---

## 25 de noviembre de 2026 (madrugada) — opción A: la red con los PDF de OpenAlex

Corrida 25 (`salidas/flujo/corrida25_run22`): bronce con 545 textos de PDF,
45,494 oraciones candidatas; BioBERT clasificó 20,615 pares y reutilizó
90,864 de la corrida 20; todos los pasos ok. Contraste en el servidor con
`origin/main` (`bdf144d`), estrato «sin BioBERT», 1,560 filas; solo conteos.

| Medida | Corrida 20 | Corrida 25 |
|---|---|---|
| Aristas | 10,054 | 11,214 |
| Nodos | 2,004 | 2,145 |
| Evidencias | 56,890 | 68,416 |
| Recall dirigido | 689 (44.2 %) | 732 (46.9 %) |
| Cualquier dirección | 721 (46.2 %) | 765 (49.0 %) |
| Orientación | 95.6 % | 95.7 % |
| Techo (regla a con expansión) | 764 (49.0 %) | 812 (52.1 %) |
| Signo, con abstención | 321/649 (49.5 %) | 335/686 (48.8 %) |
| «Siempre activa» | 486/649 (74.9 %) | 506/686 (73.8 %) |
| Pares que la base no registra | 8,948 | 10,005 |

- **A mejora, como se esperaba:** +43 filas de la base (+2.7 puntos) y el
  techo sube 3.1 puntos. Los 273 PDF de OpenAlex rinden lo mismo que los 245
  anteriores (+3.0).
- Pendiente del protocolo: cuánto del aumento depende solo de los 14 PDF en
  versión enviada.

**El jurado de la corrida 25 no se lanzó.** La caché de `anotar` es por
carpeta y su llave lleva el contexto: sembrar los `veredictos.jsonl` de la
corrida 20 no sirvió (7 aciertos en los primeros 210 ítems de una sonda de
US$0.10 con gpt-oss-20b). Juzgar las 11,214 aristas de nuevo costaría unos
US$20, fuera del tope. Alternativa por decidir: juzgar solo las 1,687
oraciones que no estaban en la hoja de la corrida 20 (unos US$4) y heredar
los veredictos de las demás por oración y par, registrado como desviación
antes de hacerlo. Gasto en Bedrock: ~US$24 de 30.

---

## 24 de noviembre de 2026 (noche) — mejoras contra la base: cortes por nivel, dirección y signo

El usuario aprobó las opciones A a D del plan; la E espera al asesor. Las
reglas quedaron en `docs/protocolo-mejoras-nov.md` (`e73001d`) antes de
registrar los PDF y de medir. Una regla por opción, sin variantes: por eso no
se partió la base.

**OpenAlex, completo.** Con las dos llaves salieron los 104 que faltaban: 276
PDF del corpus de agosto, 273 son el artículo (3 descartados; 261 en versión
publicada, 14 enviada y 1 aceptada). Registrados con respaldo previo
(`datos/grn_respaldo_antes_openalex_agosto_20261124.db`). `v0-agosto` queda
con 918 XML, 614 PDF y 925 artículos sin texto completo (antes 1,198).

**A, en marcha.** Bronce `--con-pdf --rehacer --conservar-anteriores`
(la bandera es nueva: sin ella `--rehacer` borraba la corrida 20): corrida 25,
45,494 oraciones candidatas (la 20 tenía 37,405), 0 documentos con error. El
flujo clasifica 20,615 pares nuevos; los demás salen de la corrida 20.

**D, B1 y B2 sobre la corrida 20** (`grn_verificacion/derivar.py`, `8f9af77`;
contraste en el servidor con `origin/main`, estrato «sin BioBERT», 1,560
filas; solo conteos). La línea base se reprodujo igual: 689, 32, 721.

| Red | Aristas | Recall dirigido | Solo al revés | Signo, con abstención | «Siempre activa» | Pares que la base no registra |
|---|---|---|---|---|---|---|
| Solo alta | 1,829 | 451 (28.9 %) | 6 | 274/433 (63.3 %) | 321/433 (74.1 %) | 1,435 |
| Alta y media | 2,652 | 544 (34.9 %) | 14 | 296/520 (56.9 %) | 381/520 (73.3 %) | 2,059 |
| Alta, media y volteadas | 3,247 | 564 (36.2 %) | 25 | 305/538 (56.7 %) | 389/538 (72.3 %) | 2,251 |
| Toda, con B1 | 10,046 | 691 (44.3 %) | 30 | 325/654 (49.7 %) | 483/654 (73.9 %) | 8,719 |
| Toda, con B1 y B2 | 10,046 | 691 (44.3 %) | 30 | 363/654 (55.5 %) | 483/654 (73.9 %) | 8,719 |
| Toda (línea base) | 10,054 | 689 (44.2 %) | 32 | 321/649 (49.5 %) | 486/649 (74.9 %) | 8,948 |

- **Los niveles concentran lo bueno.** Las 1,829 de confianza alta son el
  18 % de la red y recuperan el 65 % de lo que recupera toda (451 de 689);
  alta y media, el 26 % de la red y el 79 %. Las 6,667 sin respaldo aportan
  unas 125 filas de la base y 6,468 de los pares que la base no registra.
- **B1 no mejora.** Voltear 595 aristas (8 ya estaban) gana 2 filas de 1,560
  y la orientación pasa de 95.6 a 95.8 %. La mayoría de las que el jurado ve
  al revés no están al revés según la base, o no están en la base.
- **B2 mejora poco y no le gana a la línea base.** El jurado pone signo a 255
  aristas: el acuerdo con abstención sube de 49.7 a 55.5 %, contra 73.9 % de
  decir siempre «activa». Cuando la red da signo acierta 88.1 % (363/412)
  contra 76.9 % de «siempre activa» en esas filas: el problema sigue siendo
  la abstención (142 `regulates` y 100 mixtas de 654).

**Pendiente:** el jurado y el contraste de la corrida 25 (A), sus cortes, y
la opción C con su registro previo.

---

## 24 de noviembre de 2026 — OpenAlex con llave, y los artículos nuevos con PDF

El usuario sacó la llave gratuita de OpenAlex. Vive en `openalex.key` (la
cubre `*.key`) o en `OPENALEX_API_KEY`; la lee `credenciales.llave_openalex`
(`c42b194`) y viaja solo en la cabecera `Authorization`.

**Descarga** (`python -m grn_etl.openalex bajar`): la copia propia de OpenAlex
(`content.openalex.org/works/<id>.pdf`) cuesta US$0.01 y la cuenta gratuita da
US$1 al día, que se renueva a las 0:00 UTC: unos 99 PDF diarios.

| | Corpus de agosto | Nuevos |
|---|---|---|
| Sin texto completo | 1,198 | 40 |
| Con copia del PDF en OpenAlex | 275 | 27 |
| Bajados hoy | 170 | 27 |
| Son el artículo (`es_el_articulo`) | 169 | 27 |
| Descartados | 1 (2,734 caracteres, sin el título) | 0 |
| Sin contenido (404) | 1 | 0 |
| Pendientes | 104 | 0 |
| Versión publicada / enviada | 161 / 9 | 22 / 5 |

- Fueron dos tandas: 98 con la primera llave (71 del corpus y los 27 nuevos)
  y 99 del corpus con una segunda llave del usuario; cada llave alcanza para
  unos 99 PDF al día.
- La regla de aceptación (≥ 5,000 caracteres y el título de PubMed presente)
  se fijó después de ver solo la coincidencia de títulos de los primeros 98.
- Los 27 de los nuevos se registraron en `descargas` (fuente `OpenAlex`), con
  respaldo previo en `datos/grn_respaldo_antes_openalex_20261124.db`. Los de
  agosto esperan en `datos/fulltext/pdf_openalex/` hasta tenerlos todos: no
  se registran a medias para no mover las cifras de la corrida 20.
- Los 923 del corpus y los 13 nuevos sin copia siguen fuera: piden el acceso
  institucional.

**Los artículos nuevos con PDF** (enmienda 3 de `protocolo-prueba-nuevos.md`,
`a7396b1`, anterior a procesarlos; descriptivo, sin cifra de calidad). Bronce
`--con-pdf`, corrida 22; flujo en `salidas/flujo/corrida22_run22`; jurado v1
con una oración por arista (242 ítems, US$0.45; 1 abstención).

| | Solo resúmenes (corrida 16) | Con los 27 PDF (corrida 22) |
|---|---|---|
| Artículos con alguna candidata | 21 | 28 (6 solo resumen, 22 con PDF) |
| Oraciones candidatas | 36 | 541 (49 de resumen, 492 de cuerpo) |
| Aristas | 61 | 242 (128 nodos, 744 evidencias) |
| Confianza alta / media | 4 / 0 | 20 / 3 |
| Al revés | 3 | 23 |
| Sin respaldo | 54 | 196 |

- Por dónde está la evidencia (corrida 22): solo resúmenes 16 aristas (0
  confirmadas), resumen y cuerpo 47 (5), solo cuerpo 179 (18).
- Por oración juzgada: confirma 1 de 35 de resumen y 22 de 207 de cuerpo.
- Las 61 de la corrida 16 siguen en la 22 (3 alta, 1 media, 4 al revés, 53 sin
  respaldo); las 181 nuevas: 17 alta, 2 media, 19 al revés, 143 sin respaldo.
- De los 5 PDF en versión enviada (preprint) dependen solas 67 aristas: 10
  alta, 1 media, 9 al revés, 47 sin respaldo. Es la mitad de las de confianza
  alta: hay que decirlo al presentarlo.
- Se confirma menos que en el corpus de agosto (9.5 % de las aristas contra
  26.4 %). Con 40 artículos no se puede decir por qué.
- En la corrida 16 el jurado leyó todas las oraciones (93); en la 22, una por
  arista. Sobre las mismas 61 aristas da lo mismo: 4 confirmadas.

**Verificación de las cifras del informe:** 14 conteos recalculados desde los
archivos de las corridas 16, 20 y 22, la base y las tandas; coinciden todos.

**Archivos** (fuera de git): `salidas/fuentes/{openalex_con_llave,
nuevos_resumen_vs_pdf, fuentes_corrida22}.json`, las figuras 1, 5 y 6
regeneradas, `Resumen_vs_texto_completo_24nov.{docx,pdf}` y
`salidas/visor/visor_red_nuevos_con_pdf.html`.

**Pendiente:** bajar los 104 que faltan (uno o dos días de cuota), convertir,
`openalex registrar --corpus v0-agosto` y una corrida nueva con ellos. Gasto
en Bedrock: ~US$23.5 de 30.

---

## 16 de noviembre de 2026 — resumen contra texto completo, embudos y OpenAlex

Peticiones del asesor tras la reunión de avance: comparar lo que da el resumen
contra el texto completo (cuántas buenas y cuántas malas), el embudo de
artículos (también para los nuevos), con gráficas, y probar OpenAlex para
bajar más PDF. No se llegó a presentar la sección de artículos nuevos.

**Código** (`3c5c2fe`): `grn_verificacion/fuentes.py` y `cli fuentes`;
`precision-ciega` reporta `por_origen`. Origen de una oración: `resumen` si
está en la sección abstract (de un artículo con o sin texto completo);
`cuerpo_xml` o `cuerpo_pdf` en cualquier otra. Enmienda 7 de
`protocolo-tanda2.md`, anterior a calcularlo sobre la tanda 2: es un desglose
descriptivo. La huella de `red.tsv` de la corrida 4 coincide con la registrada
y las cifras totales de las dos tandas se reproducen.

**Embudo de artículos** (`corpus cobertura`): v0-agosto, 2,361 descargados;
2,354 con resumen; 918 con XML; 341 con PDF, 245 de ellos sin XML; 1,163 con
texto completo y 1,198 solo con resumen. 1,638 dan alguna oración candidata
(646 solo resumen, 761 XML, 231 PDF). Nuevos: 40, todos solo con resumen (así
lo fija su protocolo); 21 con alguna candidata, 61 aristas, 4 de confianza
alta.

**Embudo de la evidencia, corrida 20:**

| Origen | Artículos | Oraciones candidatas | Pares | Sobre el umbral |
|---|---|---|---|---|
| Resumen | 1,241 | 4,149 | 10,546 | 8,384 (79.5 %) |
| Cuerpo, XML | 756 | 25,807 | 63,208 | 47,923 (75.8 %) |
| Cuerpo, PDF | 230 | 7,449 | 17,555 | 13,735 (78.2 %) |

Por artículo: 3.3 candidatas en el resumen, 34.1 en el cuerpo en XML y 32.4 en
el cuerpo en PDF. En los artículos con texto completo, su resumen sostiene
1,465 aristas y su cuerpo 9,533; 8,228 solo están en el cuerpo y 160 solo en
el resumen.

**Buenas y malas:**

- **Jurado, por oración juzgada:** confirma 311/1,181 (26.3 %) en resumen,
  1,863/8,612 (21.6 %) en cuerpo XML y 478/2,105 (22.7 %) en cuerpo PDF. Juzgó
  la oración de mayor probabilidad de cada arista, no una muestra al azar.
- **Por arista, según dónde está su evidencia** (nivel del jurado; en la base
  curada, sobre las 9,927 aristas con locus, 1,280 en la base; solo conteos
  del servidor):

| Evidencia | Aristas | Alta | Media | Al revés | Sin respaldo | En la base |
|---|---|---|---|---|---|---|
| Solo resúmenes | 521 | 92 | 37 | 26 | 366 | 75/515 (14.6 %) |
| Resumen y cuerpo | 1,813 | 495 | 199 | 305 | 814 | 547/1,794 (30.5 %) |
| Solo cuerpo | 7,720 | 1,242 | 587 | 404 | 5,487 | 658/7,618 (8.6 %) |

  Con evidencia en el cuerpo en PDF: 560/2,650 en la base; solo gracias al PDF
  (sin resumen ni XML), 110/1,146.
- **Experto, por oración** (enmienda 7; subgrupos chicos):

| | Resumen: bronce | Resumen: red | Cuerpo XML: bronce | Cuerpo XML: red |
|---|---|---|---|---|
| Tanda 1 | 15/36 (41.7 %) | 10/25 (40.0 %) | 90/162 (55.6 %) | 77/117 (65.8 %) |
| Tanda 2, corte de 100 | 14/29 (48.3 %) | 11/21 (52.4 %) | 25/71 (35.2 %) | 21/46 (45.6 %) |

  Las tandas no coinciden en cuál origen es mejor y los intervalos se enciman.
  No hay ítems de PDF: las tandas se sortearon de la corrida 4.

**Lectura.** El texto completo no da oraciones mejores que el resumen; da diez
veces más por artículo. El 77 % de las aristas solo tiene evidencia en el
cuerpo, y ahí están 658 de las 1,280 que coinciden con la base y 1,242 de las
1,829 de confianza alta. PDF y XML se comportan igual.

**OpenAlex** (prueba, sin llave; nada se registró en la base ni en `datos/`):

| | Corpus de agosto | Nuevos |
|---|---|---|
| Sin texto completo | 1,198 | 40 |
| En OpenAlex | 1,187 | 40 |
| Acceso abierto | 636 | 31 |
| Con liga de PDF abierto | 262 | 27 |
| PDF bajado y verificado (`%PDF`) | 14 | 16 |
| Con copia del PDF en OpenAlex | 266 | 27 |

- Las ligas son casi todas del editor y contestan 403 a un script (Wiley 74,
  revistas de ASM 58, OUP 14, JBC 14, Elsevier 14, Cell 11, PNAS 8); las de
  PMC entregan HTML. Lo que baja es bioRxiv, PLOS, Frontiers, Springer y
  Nature de acceso abierto. De los 16 nuevos, 9 son la versión preliminar.
- La copia propia de OpenAlex (`content.openalex.org`) exige una llave de API;
  sin llave la API da US$0.10 al día por IP, y la consulta de los 1,238
  artículos costó 32 créditos de 1,000.
- El OA Service de PMC sigue sin responder (0 de 3): los 464 en «error» no se
  resuelven reintentando.

**Archivos** (`salidas/fuentes/`, fuera de git): los JSON de conteos, las
figuras (`docs/reporte/graficas_fuentes.py`, con matplotlib en
`.venv-reporte`), `openalex_prueba.py` e `informe_fuentes.py`, que arma el
informe de 3 páginas para el asesor.

---

## 5 de noviembre de 2026 (noche) — cierre del día: nada corriendo en la nube

**Comprobado al cerrar** (perfil `default` de la laptop, us-west-2):
- **Bedrock:** 0 capacidades reservadas (`list-provisioned-model-throughputs`)
  y 0 trabajos por lotes en curso (`list-model-invocation-jobs --status-equals
  InProgress`). Bedrock cobra por llamada y no queda ninguna en curso.
- **Servidores:** nunca se crearon. El usuario de IAM del proyecto no tiene
  permisos de EC2 (ni para listar instancias) ni de Cost Explorer.
- **Laptop:** ningún proceso de `grn_ouroboros`, `flujo.py` ni de descarga.

**Gasto en la nube**, según el `corrida.json` de cada corrida (tokens por
precio de lista; la factura de AWS puede diferir un poco):

| Qué | US$ |
|---|---|
| Qwen3-235B solo: calibración y tandas 1 y 2 (enmienda 5; anterior al registro de costo) | ~0.30 |
| Calibración del jurado (prompt v1) | 0.07 |
| Jurado, tanda 1 | 0.47 |
| Jurado, tanda 2 | 0.47 |
| Jurado, corrida 16 (artículos nuevos) | 0.15 |
| Jurado, corrida 20: una oración por arista | 18.37 |
| Jurado, corrida 20: segunda oración | 2.96 |
| **Total** | **~22.8** |

Tope del proyecto: US$30. Lo facturado se ve en la consola de AWS (Billing)
con la cuenta dueña: el usuario del proyecto no tiene acceso a Cost Explorer.

Para comprobarlo otra vez, desde la laptop:

```
aws bedrock list-provisioned-model-throughputs --region us-west-2
aws bedrock list-model-invocation-jobs --region us-west-2 --status-equals InProgress
```

---

## 5 de noviembre de 2026 (mañana) — el jurado juzga la red con PDF

Corrida 20 (`--con-pdf`): 10,054 aristas, 2,004 nodos, 56,890 oraciones de
evidencia (la corrida 4: 8,827 y 45,909). El jurado v1 (enmienda 6) juzgó la
oración de mayor probabilidad de cada arista (`juez --max-por-arista 1`), con
contexto; 2,084 ítems repetidos (aristas que comparten oración y menciones,
como los genes de un operón) se pidieron una vez. Sin errores ni throttling.

- **Costo:** gpt-oss-120b US$6.95, gpt-oss-20b US$4.00, Qwen3-235B US$7.42:
  **US$18.37** (tope US$25). Total del proyecto en la nube: ~US$20.
- **Aristas:** confirmada 2,426; invertida 632; dudosa 204; rechazada 6,790;
  sin juicio 2. Respaldo del jurado (confirmada o invertida) por número de
  artículos: 1 artículo 27 %, 2 a 4 36 %, 5 o más 46 %.
- **Signo**, en las confirmadas con signo: el del jurado coincide con el de la
  red en 900, difiere en 413, y en 216 la red no daba signo.
- **Cómo se lee:** «rechazada» quiere decir que su mejor oración no sostiene
  la relación, no que la relación sea falsa: con una oración por arista,
  una arista con muchos artículos puede tener otra oración que sí la diga.
  La calidad del jurado es la de la tanda 2 (72.9 % y 89.7 %).
- Visor: `salidas/visor/visor_red_con_pdf.html`.

**El jurado contra la base curada, por arista** (red de agosto, 8,827
aristas; 1,248 están en la base; solo conteos en el servidor): están en la
base el 30.1 % de las confirmadas, 24.5 % de las invertidas, 16.5 % de las
dudosas y 7.2 % de las rechazadas; por votos de `si`, 31.9 % con 3 de 3,
23.5 % con 2, 20.1 % con 1 y 7.4 % con 0. La base no se usó para diseñar el
jurado: es una señal independiente de que sube la precisión por arista. Su
costo: 422 aristas de la base quedan rechazadas por su mejor oración.

**Niveles de confianza** (`juez`, desde los votos del jurado): en la red con
PDF, alta (los 3 jueces) 2,090, media 968, sin respaldo 6,996. El visor los
filtra.

**Segunda oración** (`juez --max-por-arista 2`, solo para las 1,848 aristas
sin respaldo con 2 o más artículos; el juicio de tope 1 se reubicó a la hoja
nueva sin volver a pagarlo): 1,844 oraciones, US$2.96 (120b US$1.10, 20b
US$0.65, Qwen US$1.21; ~30 % salió de la caché). La red con PDF queda en
alta 2,258, media 1,129, sin respaldo 6,667. Contra la base curada (aristas
de agosto): 327 aristas recuperadas, el 31.5 % en la base, igual que las de
confianza alta; las aristas de la base sin respaldo bajan de 453 a 350 de
1,246, y el nivel alto se mantiene (32.3 % en la base). Sin respaldo baja a
6.1 %. Respaldo: `juez/ouroboros_tope1`, `red_juez_tope1.tsv`. `juez` ahora
trata una oración sin fila en la anotación como no juzgada, no como
abstención. Total en la nube: ~US$23.

**Corrección de los niveles.** El nivel contaba las invertidas como alta o
media, y la arista RhlR → lasR salía «confianza alta» aunque el jurado dice
que la flecha va al revés. El nivel ahora dice si el jurado respalda la
arista tal como está escrita: las invertidas van a `al_reves`, y los votos de
una confirmada salen solo de las oraciones que la confirman. Red con PDF:
alta 1,829, media 823, al revés 735, sin respaldo 6,667. Las cifras de arriba
contra la base («El jurado contra la base curada», «Segunda oración»)
contaban como «en la base» las aristas sin locus de PAO1, que nunca salen en
`candidatas_nuevas.tsv`; las de abajo las excluyen.

**Contraste de la red con PDF** (`cli contraste` en el servidor, 11 s; la
base coincide con PLAN.md 2.4 en los 14 conteos; informe en
`salidas/contraste/CONTRASTE_corrida20.md`, solo conteos):

| | Corrida 4 (agosto) | Corrida 20 (con PDF) |
|---|---|---|
| Dirigido, sin BioBERT | 642/1,560 (41.2 %) | **689/1,560 (44.2 %)** [41.7, 46.6] |
| Cualquier dirección | 674/1,560 | 721/1,560 (46.2 %) |
| Techo: regla a) con expansión | 720/1,560 (46.2 %) | **764/1,560 (49.0 %)** |
| Signo cuando la red lo da | 319/366 (87.2 %); siempre +, 76.5 % | 88.2 %; siempre +, 78.6 % |

El texto de los PDF sí sube la cobertura: +47 filas dirigidas y +2.8 puntos
de techo. Corrige la lectura del diagnóstico (37.2 % con XML contra 35.8 %
solo con resumen): comparar grupos de artículos distintos no mide lo que
agrega el texto completo a los mismos artículos. El contraste sigue contando
los artículos con PDF como «solo abstract» (por eso ese grupo sube a 49.8 %).

**Niveles contra la base, por arista** (red con PDF, 9,927 aristas con locus;
12.9 % están en la base): alta 1,799 → 31.1 %; media 797 → 23.2 %; al revés
731 → 23.9 %; sin respaldo 6,600 → 5.5 %. La confianza alta es el 18 % de las
aristas y reúne el 44 % de las que están en la base. Al revés sigue en la base
el 24 % de las veces en la dirección escrita: la inversión del jurado no es
confiable (como en el diagnóstico de la tanda 1), así que «al revés» se lee
«revisar la dirección», no «falsa». Una arista fuera de la base no es falsa:
puede ser nueva.

**Pendiente: `n_articulos` sale corto en las aristas con el tope de 200
oraciones** (`max_por_par`). Los artículos se cuentan entre las 200 que se
guardan, y con texto completo esas 200 se concentran en menos artículos:
LasR → lasI baja de 86 a 66 y LasR → rhlR de 55 a 43, aunque no se perdió
evidencia. Son 25 aristas; de las 18 con menos artículos que en agosto, 16
tienen el tope. Arreglo: contar los artículos antes del tope, en una corrida
nueva (la 4 sigue congelada).

---

## 5 de noviembre de 2026 (madrugada) — el jurado de agentes, los PDF y la tanda 2 en 100

**Tanda 2 en 100** (desviación 2, `cba4b5f`): el experto no anota más; las
mejoras se diseñan con la tanda 1 y se miden una vez en el corte de 100.

**Diagnóstico en la tanda 1** (desarrollo, solo conteos): de las 93
oraciones falsas del bronce, 39 son relaciones reales con la flecha al revés,
31 no tienen relación y 23 son dudosas. El Qwen3-235B decía «no hay
relación» en 27 de esas 39, sobre todo en las indirectas. La regla de
enumeraciones solo atrapa 2 falsas. Contra la base curada, tener el texto
completo del artículo citado casi no cambia la cobertura (37.2 % con XML,
35.8 % solo resumen): ~60 % de las relaciones curadas no aparecen juntas en
ninguna oración.

**Jurado v1** (`fc95798`; enmienda 6, `a616fe9`): gpt-oss-120b, gpt-oss-20b y
Qwen3-235B en Bedrock, con el prompt v1 (`e1885012…`, la guía del experto:
la relación indirecta cuenta, la dirección es quién afecta a quién) y la
oración anterior y la siguiente como contexto; `si` con al menos 1 de 3 votos,
dirección mayoritaria.
- Tanda 1 (desarrollo): filtro 93.6 %, retiene 83.8 %, κ 0.463.
- **Tanda 2, corte de 100 (prueba):** filtro 35/48 = 72.9 % [59.0, 83.4],
  retiene 35/39 = 89.7 % [76.4, 95.9], diferencia contra el bronce [0.242,
  0.444]; relación 70.0 % (κ 0.451), dirección 72.0 %, signo 53.0 % (κ 0.367);
  0 abstenciones. Con reorientación: 44/60 = 73.3 %, retiene 44/57 = 77.2 %.
- **Cumple la regla de adopción** (≥ 71.7 % y ≥ 80 %): el jurado reemplaza a
  la principal en el paso `juez`. La precisión casi no sube (71.7 → 72.9 %);
  mejoran la retención (+5), el acuerdo (κ +0.09), la dirección (+11) y el
  signo (κ 0.16 → 0.37).
- Exploratorio, elegido después de ver la prueba y por eso no vale como
  resultado: con 2 de 3, 76.7 % y 84.6 %; con 3 de 3, 82.3 % y 71.8 %.
- Costo: US$0.47 por tanda con los tres jueces.

**PDF** (`44b8c68`): 157 PDF abiertos nuevos (Unpaywall/Europe PMC; 667 sin
copia abierta, 455 con el servicio OA de PMC caído), 341 en total. El
conversor `grn_pdf` recupera el 97.6 % de las oraciones candidatas de los 96
artículos que también tienen XML. Bronce `--con-pdf`, corrida 20: 245
documentos ganan texto completo; 37,405 candidatas (8,278 de PDF) contra
29,659 de la corrida 4; las del XML, idénticas.

---

## 5 de noviembre de 2026 — Ouroboros con Qwen3-235B en Bedrock: más estricto, no cumple la regla

Registrado antes de correr: enmienda 5 de `protocolo-tanda2.md` (`0699393`) y
su fe de erratas (`141e7ec`, la región es us-west-2), las dos en origin antes
de la primera hoja. Antes solo hubo una prueba de acceso con un texto trivial.
Modelo `qwen.qwen3-235b-a22b-2507-v1:0`, prompt v0 sin cambios (huella
`2f80f09a…`), principal y sin herramientas, 8 a la vez. Costo total de las
tres hojas: ~US$0.30.

- **Calibración** (27, desarrollo): 25/27 idénticos a la llave (la principal
  local, 11/27); relación 93 %; 0 abstenciones; 22 s.
- **Tanda 1** (198 anotadas, desarrollo): relación 57.6 % (κ 0.308), dirección
  67.7 %, signo 61.6 %, tipo 34.8 %; 4 abstenciones. Como filtro: 72/74 =
  97.3 % [90.7, 99.3], retiene 72/105 = 68.6 %, diferencia contra el bronce
  [0.371, 0.516]. 44 s en total (la principal local, ~14 min).
- **Tanda 2, corte de 100** (exploratorio: esos juicios ya se conocían):
  relación 59.0 % (κ 0.353), dirección 65.0 %, signo 54.0 % (κ 0.373), tipo
  42.0 %; 2 abstenciones. Como filtro: 26/33 = 78.8 % [62.3, 89.3], retiene
  26/39 = 66.7 % [51.0, 79.4], diferencia contra el bronce [0.273, 0.525].
- **Regla de la enmienda 5: no se cumple.** La precisión no baja de la
  principal (78.8 % contra 71.7 %), pero retiene menos del 80 % (66.7 %). Por
  eso no juzga la red de agosto.
- **Lectura:** el modelo grande es más estricto, como la principal con think
  (77.1 %, retiene 69.2 %): de las 144 que el experto marcó `si` en la tanda
  1, dijo `no` en 50. Mejora el signo (κ 0.37 contra 0.16) y es unas 20 veces
  más rápido. El tamaño del modelo no sube el acuerdo en relación: el
  límite parece estar en la rúbrica o en la ambigüedad de las oraciones, no
  en el modelo.
- **Predicciones fijas para los ítems 101 a 200**, antes de que el experto los
  anote: `salidas/ouroboros/tanda2_bedrock_qwen235b/anotaciones.csv`, sha256
  `c5a811910dd4da337f2dfcb2142e6d75438301c6753041c8e543106a98f4e8d2`. Nadie
  las abrió; la medición está en `medicion_corte100/ouroboros_bedrock_qwen235b.json`.

---

## 4 de noviembre de 2026 — la tanda 2 a la mitad, los artículos nuevos y el agente en el flujo

El asesor pidió ver el sistema integrado y probado antes del 6-nov. El
experto lleva 100 de 200 ítems de la tanda 2 y no puede anotar más esta
semana. Todo lo de hoy lo corrió Hermes.

**Tanda 2, corte intermedio de 100 (enmienda 4, `bc3564f`).** Antes de medir
se comprobó que las seis redes y las evidencias de la recomendada tienen las
huellas de la enmienda 1. Los 100 son las filas 1 a 100 de la hoja, en el
orden fijado en el sorteo.

| | bronce | red oficial | Ouroboros principal | con think |
|---|---|---|---|---|
| precisión con dirección | 39/100 = 39.0 % [30.0, 48.8] | 32/67 = 47.8 % [36.2, 59.5] | 33/46 = 71.7 % [57.5, 82.7] | 27/35 = 77.1 % [61.0, 87.9] |
| retención de las verdaderas | — | 32/39 = 82.0 % | 33/39 = 84.6 % | 27/39 = 69.2 % |
| diferencia contra el bronce (bootstrap pareado) | — | [+2.3, +15.5] | [+22.7, +43.6] | [+26.2, +51.0] |

- `buscar_locus`: 34/49 = 69.4 %, retiene 87.2 %, [+21.0, +40.7].
- Acuerdo de Ouroboros con el experto en `relacion`: principal 62.0 %
  (κ 0.358), `buscar_locus` 64.0 % (κ 0.378), con think 62.0 % (κ 0.374). En
  signo y tipo, κ entre 0.16 y 0.25. Abstenciones: 5, 3 y 3.
- Las otras redes dan la misma precisión que la oficial (las de signo solo
  cambian el signo); la recomendada, 32/69 = 46.4 %.
- **Signo.** Con la abstención como error, la oficial da 11/24 contra 18/24
  de «siempre +»; `signo`, 13/24; `signo_conservador` y `signo_articulo`,
  14/24. Cuando la red da signo, 11/18 contra 14/18. En la tanda 1 ganaba
  cuando lo daba (42/48 contra 35/48): en la tanda 2 no se sostiene. La
  diferencia pareada entre `signo` y la oficial queda para los 200:
  `precision-ciega` no guarda el resultado por ítem.
- **Tiempo del experto:** 201 min en 98 ítems, mediana de 89.5 s por ítem.
- Lectura: la precisión baja unos 13 puntos contra la tanda 1, en el bronce y
  en la red; la mejora de la red se mantiene. En la tanda 2 hay menos `si`
  (57 % contra 73 %), y después de la tanda 1 la guía incorporó sus fallas
  (negación, mutantes que invierten el signo, otro organismo).

**Prueba con artículos nuevos (`protocolo-prueba-nuevos.md`, enmienda 2,
`2149bd8`).**
- Congelamiento comprobado: los 10 recursos, la red y los 5 archivos del
  modelo coinciden; del código, desde la etiqueta solo cambió la evaluación.
- Descarga con alta en PubMed del 2026/08/19 al 2026/11/04: 26
  (`nuevos_pa_regulacion`), 22 (`nuevos_pa_reguladores`) y 2
  (`nuevos_pa_evidencia_union`); 40 distintos.
- Contaminación: 0 cruces en la laptop (corpus, reservas, tandas 1 y 2,
  juzgadas) y en el servidor (base curada, particiones v1 y v2).
- Corpus `nuevos-20261104` (40, huella `56abe0d6dd8c6f01`), bronce corrida 16:
  425 oraciones, 36 candidatas, 7 con regulador y blanco.
- Flujo: 109 pares en 32 oraciones de 19 artículos, 95 pasan el umbral, red
  de 61 aristas y 36 nodos. Contra la red de la corrida 4: 11 en la misma
  dirección y signo, 23 en la misma dirección con otro signo, 27 nuevas.
- **El diseño no alcanza:** la muestra se sortea entre las oraciones con el
  par del bronce, y son 7. El experto no puede anotar esta semana, así que
  la prueba con artículos nuevos queda sin cifra de calidad. Propuesta para
  después: el censo de los 109 pares, con una enmienda antes de anotar.

**Ouroboros entra al flujo como el paso `juez`** (`decisiones.md`). Sobre la
red de los artículos nuevos (93 oraciones, unos 3 min de GPU, 3
abstenciones): 13 aristas confirmadas, 6 invertidas, 5 dudosas, 34 rechazadas
y 3 sin juicio. Rechaza las aristas de «Gp53 represses ftsZ, fleQ, pslA and
amrZ» (Gp53, de fago, no está en el diccionario) y las de listas como «LuxR
homologs: LasR, RhlR and QscR». Confirma, mal, aristas de listas de genes
regulados juntos («co-treatment downregulated lasR, rhlR, pslA, pelA and
fliC»): es su error conocido. Es descriptivo, sin cifra de calidad.

**Visor de la red** (`visor_red.py`): un HTML autocontenido para buscar un gen
y ver sus aristas, oraciones, PubMed y el veredicto del agente.

---

## 27 de octubre de 2026 — Ouroboros en la calibración y la tanda 1, y el prompt congelado

Hermes corrió los pasos 1 y 2 de `servidor-cierre.md` §7, con `main` en
`67e9179`.
- **El entorno:** `.venv-ouroboros` con Python 3.12.11, `strands-agents`
  1.62.0, `evals` 1.7.0, `tools` 0.8.10, `ollama` 0.6.3 y `pydantic` 2.14.1.
- **Las pruebas:** pasan las 199 de `grn_ouroboros`.
- **El humo** confirma el digest `500a1f067a9f` y Q4_K_M.

**Calibración** (27 ítems sintéticos, contra la llave):
- **La principal** deja 11 de 27 ítems idénticos, con 1 abstención y 3.6 s
  por ítem.
- **Con think** deja 15 de 27, con 1 abstención y 18.6 s por ítem.
- **Con think, f16 no cabe:** con `num_ctx` 8 192 y caché f16 ocupa 6.15 GiB,
  de los que solo 5.33 quedan en VRAM y el resto se descarga a la CPU. Con
  `OLLAMA_KV_CACHE_TYPE=q8_0` y `OLLAMA_FLASH_ATTENTION=1` entra completo en
  5.24 GiB.
  - La carpeta f16 quedó incompleta y se descarta.
  - Valen `calibracion_con_think_q8` y `tanda1_con_think_q8`.

**Tanda 1** (198 anotadas por el experto; la abstención cuenta como error):
- **El acuerdo:**
  - principal: relación 60.1 % (κ 0.316), dirección 72.2 % y signo 58.6 %;
    8 abstenciones;
  - `buscar_locus`: relación 63.6 % (κ 0.329); 11 abstenciones;
  - con think: relación 62.1 % (κ 0.353); 6 abstenciones, 1 de ellas
    truncada.

  El acuerdo en `tipo` (de 43 % a 48 %) lleva la salvedad de la tanda 1.
- **Como filtro de los pares del bronce:**
  - principal: 66/70 = 94.3 % [86.2, 97.8], retiene 66/105 = 62.9 %;
  - `buscar_locus`: 74/84 = 88.1 %, retiene 70.5 %;
  - con think: 72/75 = 96.0 %, retiene 68.6 %.

  - **Contra el bronce (53.0 %),** los IC 95 % de la diferencia pareada van de
    [+27.5, +42.4] (`buscar_locus`) a [+35.8, +50.2] (con think).
  La red de *E. coli* da 61.3 % y retiene 82.9 %. El filtro es mucho más
  preciso y deja fuera una de cada tres verdaderas.
- **Es exploratorio:** la tanda 1 es de desarrollo, y el prompt se escribió
  sabiendo cómo se había desviado el experto en ella.

**El paso 3, el congelamiento** (`protocolo-tanda2.md`, enmienda 3):
- **El prompt:** v0, sin cambios desde `e4d2071`. La calibración y la tanda 1
  no lo movieron. Su sha256 y las huellas que guarda cada `corrida.json`
  quedan en la enmienda.
- **Las tres corridas sobre la tanda 2:** la principal pre-registrada, sin
  think; `buscar_locus`; y con think, declarada con q8_0 porque f16 no cabe.
- **Herramientas:** `todas` no corre en el servidor, porque falta la base de
  la corrida 4. Las tres semillas siguen opcionales.
- **Las cifras** quedan en `docs/ouroboros-v0.md` y en la hoja (§5 i).

**El paso 4: Ouroboros sobre la tanda 2,** con `main` en `451f20a` y el
prompt congelado (sha256 `0871a839…`).

| corrida | válidas | abstenciones | duración |
|---|---:|---:|---|
| principal | 187 | 13, por la rúbrica | ~8 min |
| `buscar_locus` | 186 | 14: 13 por la rúbrica y 1 JSON inválido | ~8 min |
| con think (q8_0) | 193 | 7 | ~48 min |

- **El cierre:** las tres terminaron con código 0, y Ollama quedó apagado.
- **Las huellas:** `identidad.entradas.prompt` de cada `corrida.json` coincide
  con la enmienda 3: `2f80f09a…` en la principal y en la de think, y
  `c90cf9f2…` en `buscar_locus`.
- **La ceguera:** nadie abrió las salidas.
- **La concordancia** se corre cuando llegue la exportación del experto.
- **Una fe de erratas a la enmienda 3:** el campo es
  `identidad.entradas.prompt`; `agente.huella_prompt` es la función que lo
  calcula. No cambia nada medido.

**Abierto:**
- la tanda 2 del experto en la página portátil, y después la concordancia de
  las tres corridas;
- la segunda anotadora sobre 50 ítems de la tanda 1.

---

## 23 de octubre de 2026 — resultados del contraste y de la tanda 1, y el diseño de desarrollo y prueba

La reunión se canceló y el servicio social se entrega con decisiones por
omisión. Las instrucciones del día están en un mensaje del usuario; se revisó
contra el código antes de ejecutarlo.

**Lo que subió Hermes** (la sesión de Claude del usuario en el servidor, por
SSH con llave y con el VoBo del asesor del 23-oct):
- `f7ac777`: en `revision.py`, `segundos` suma los tramos de inicio a
  guardado. Un guardado sin inicio propio ya no borra el tiempo medido.
- `13c24a4`: `precision_ciega` cuenta y reporta `items_sin_tiempo`.
- `09d2a13`: el merge.
- Con eso la raíz da 1 308 pruebas en verde.

**Contraste con la base curada** (`salidas/contraste/CONTRASTE.md`, del
23-oct; corrió en el servidor):
- **La base** coincide en los 14 conteos de PLAN §2.4.
- **El denominador versionado es 2 077:** 1 562 en el corpus (859 con XML y
  703 solo abstract) y 46 de autorregulación.
- **La conciliación con los 2 003 de PLAN** es 2 077 = 2 003 − 6 + 80.
  - **Las 6:** el lector cuenta 5 578 filas con dos locus válidos frente a 5
    584 con valores; las 6 son `locus_invalido`.
  - **Las 80:** `motivo_de` excluye una fila solo si todos sus PMIDs están en
    el archivo (651 frente a 731) y pone la homología primero.
  - **Lo que falta medir:** el reparto exacto de las 80, con conteos en el
    servidor.
- **Cobertura, con expansión de operones:**
  - regla a), 43.1 % en todas y 45.3 % con XML;
  - **regla b), 17.6 % en todas y 30.2 % con XML (259/859) [27.2, 33.3]**;
  - regla b) sin expansión, con XML, 24.8 %.
- **La red: 8 827 aristas, 8 700 llevadas a locus.**
  - **Dirigido, sin el estrato BioBERT: 41.2 % (642/1 560) [38.7, 43.6]**.
    Solo al revés, 2.1 %. El estrato BioBERT es circular y va aparte, con
    30.2 %.
  - **Orientación:** 95.3 % (642/674).
  - **Signo:** de 605 dirigidas con signo en la base, 319 coinciden, 47
    contradicen, 155 son `regulates` y 84 mixtas. Cuando la red da signo
    acierta 319/366 [83.3, 90.2], y el 39.5 % se queda sin signo.
  - **Ojo:** «87.2 %» ya significa otra cosa en PLAN.md:111, así que esta cifra
    se escribe siempre 319/366.
- **7 849 candidatas nuevas.** Se reportan como candidatas, no como hallazgos.
- **Concentración:** 5 artículos reúnen 672 de las 2 077 (32.4 %), así que
  los intervalos son optimistas.

**El 44 % sobre las 50 juzgadas, con los tres modelos:**

| modelo | precisión del filtro | IC 95 % | correctas que retiene |
|---|---:|---|---:|
| *E. coli* | 16/37 = 43.2 % | | 16 de 22 |
| curada v1 | 5/9 = 55.6 % | [26.7, 81.1] | 5 de 22 |
| curada v2 | 16/28 = 57.1 % | [39.1, 73.5] | 16 de 22 |

- **Signo de la v2:** 9/12 = 75 %, contra 73.3 % de «siempre +».
- **La v2 se eligió después de ver las 50**, así que es exploratoria.
- **La línea base no tiene la misma base:** 73.3 % no puede ser k/12.

**Precisión ciega, tanda 1** (el experto, con la red de *E. coli*). El JSON está
en `salidas/revision/muestra200/`, ignorado por git y respaldado en el
servidor.
- **Lo anotado:** 198 de 200, de 152 PMIDs: `si` 144, `dudoso` 23 y `no` 31.
- **Bronce: 53.0 % (105/198) [46.1, 59.9]** con dirección; 72.7 % sin
  exigirla.
- **Red: 61.3 % (87/142) [53.1, 68.9]** con dirección; 77.5 % sin exigirla.
- **La diferencia pareada,** red menos bronce, es **[+3.7, +12.6]** puntos,
  por bootstrap.
- **Retención:** 71.7 % del total y **82.9 % de las verdaderas (87/105)**.
- **Inversiones:** 39 de 144 (27.1 %) [20.5, 34.9]. Es la pérdida más
  grande.
- **Signo de la red:** acierta 42/48 = 87.5 % cuando lo da, y 42/60 = 70.0 %
  si la abstención cuenta como error. La comparación es contra 70.7 % de
  «siempre +».
  - **Esas dos cifras no salen de la misma base:** 70.7 % no puede ser k/60.
  - Hasta recalcularla sobre los mismos ítems (P4), no se concluye que el
    signo de la red empate con «siempre +».
- **Normalización, solo de códigos:** 46 direcciones vacías pasaron a
  `ninguna` y 43 signos `0` a `?`. El original se conserva.
- **Sensibilidad,** con las 5 negadas anotadas `si` tratadas como `no`: bronce
  51.0 %, red 59.9 %, diferencia [+4.3, +13.2]. La conclusión no cambia.
- **Sin tiempos,** porque se anotó en la hoja. Un solo anotador, sin κ.

**El diseño desde hoy** (rúbrica, enmienda 2; `decisiones.md`):
- **La tanda 1 es de desarrollo y la tanda 2 de prueba.** Toda regla nueva se
  reporta en la tanda 2, y nada se ajusta mirándola.
- **La tanda 2 sale de la misma población**, excluyendo los PMIDs y los
  códigos de la tanda 1. La semilla, 20261023, se fija aquí, antes de
  sortear.
- **Antes de anotar, la «Calibración 2»:** 12 ítems y unos 30 minutos, sobre
  las cuatro desviaciones de la tanda 1 (`calibracion-anotacion.md` v1.2, con
  c22 a c27).
- **Se anota en la página**, que desde hoy rechaza `si` con negada = sí.

**Revisión del mensaje antes de ejecutarlo.** Lo que se corrigió:
- la línea base «siempre +» se calcula sobre la misma base que la cifra con
  la que se compara;
- la página bloquea la negada marcada `si`;
- los códigos de `id_item` no chocan entre tandas;
- el signo de la red en `precision_ciega` se toma por (par, oración);
- `contraste --red` hoy se detiene con las aristas expandidas;
- la prueba con abstracts nuevos filtra por fecha de alta y no de
  publicación;
- el congelamiento se hace al final.

**Decisiones del usuario sobre Ouroboros** (ver `decisiones.md`):
- **Es un CLI aparte,** fuera del flujo.
- **Las cinco herramientas van apagadas por omisión,** con un límite de
  tiempo.
- **La corrida principal** va sin think, a T = 0. La secundaria va con think,
  a T = 0.6.

**Fase 1, cerrada.** Las dos piezas de código pasaron cada una por un agente
implementador y un revisor independiente, cada uno en su worktree.
- **`cli muestra --excluir-muestra DIR`.** Aparta los PMIDs y los códigos de
  `id_item` de una muestra anterior. El revisor agregó también las copias de
  sus oraciones bajo otro PMID (el motivo `oracion_de_otra_muestra`): en la
  capa hay 44 textos que aparecen en dos PMIDs. Sin la opción, las salidas son
  idénticas byte a byte, y una prueba lo fija con huellas.
- **La página rechaza `si` con negada = sí.** El mensaje da las dos salidas:
  `no` (o `dudoso` por F5) si se niega el efecto, o negada `no` si lo negado
  es otra cosa (F7).
- **El sorteo de la tanda 2** (semilla 20261023, n = 200, una tanda, sin
  dobles) quedó en `salidas/revision/muestra200_t2/`.
  - Población: de 5 833 oraciones con el par del bronce, salen 832 por PMID
    reservado, 47 por oración reservada, **2 214 por los 152 PMIDs de la
    tanda 1**, 0 por copias de sus oraciones, 5 sin par y 65 repetidas.
    Quedan **2 670**.
  - Se comprobó por conteo: 0 PMIDs, 0 `id_item` y 0 pares compartidos con la
    tanda 1, con la misma capa y las mismas reservas. Nadie abrió la hoja.
- **La página por HTTP real,** sobre una copia de la hoja de la tanda 1 (no la
  2): rechaza `si` con negada (400), acepta `no` con negada (200), retoma
  después de reiniciar y exporta, y `precision-ciega` lee lo exportado.
- **Suites:** raíz 1 333 y etapa2 528.

**Fase 2, cerrada: la evaluación honesta.** Cinco piezas, cada una con su
implementador y un revisor independiente, en su worktree. Se fusionaron en el
orden del plan (cimientos, contraste, precisión, tablas, nuevos) sin un solo
conflicto.
- **Cimientos:** `grn_comun/redes.py` es la única fuente de los nombres de red,
  y `entrenamiento` expone `leer_pmids`, `pmid_valido` y `reservada`. Después
  de fusionar, `tablas` y `verificar-contaminacion` leen los PMIDs con
  `leer_pmids`, como el contraste.
- **`contraste`:** la línea base «siempre activa», la orientación por estrato,
  el techo de la regla a), la conciliación del denominador y `--red NOMBRE`,
  que omite y cuenta las aristas expandidas.
- **`precision-ciega` v2:**
  - opciones `--particion`, `--excluir-pmids`, `--red`, `--capa` y
    `--etiqueta`;
  - el signo por (par, oración);
  - las inversiones, «siempre +» sobre la misma base, la sensibilidad de las
    negadas y los avisos de la rúbrica;
  - todo lo que imprime pasa por el filtro de publicación.
  - **`evaluar --particion`** separa el P1 de las 50 en par visto y par no
    visto al entrenar.
- **`cli tablas`:** tablas o redacción en los 5 artículos con más filas. Lee el
  JATS, incluidas las celdas que abarcan filas y el título de un grupo de
  tablas.
- **La prueba con abstracts nuevos:**
  - `cli.py run --tipo-fecha {pdat,edat,crdt}`, con `pdat` por omisión y una
    prueba de que la petición de hoy no cambia;
  - `cli verificar-contaminacion`, que sale con 1 ante cualquier cruce.
- **Lo que agregué al fusionar:** el signo del 44 % (`evaluar`) lleva ahora su
  «siempre +» sobre los mismos ítems. El encargo de la precisión no lo cubría.

**Verificación real:**
- **El flujo de la corrida 4** rehízo `pares` y lo que sigue, porque `pares`
  declara `grn_verificacion/cli.py`.
  - 41 de las 47 salidas son idénticas byte a byte: `red.tsv`,
    `red_evidencias.tsv`, la red recomendada, `pares.jsonl`, las predicciones,
    la capa, `evaluacion.json` y el grafo.
  - Solo cambian el estado y los informes que llevan fecha.
  - La segunda corrida salió toda «saltado», y `verificar` da 0.
- **`precision-ciega` v2 sobre la tanda 1 reproduce todo:**
  - bronce 105/198, red 87/142, retención 87/105 y diferencia [+3.7, +12.6];
  - inversiones 39/144;
  - con las negadas como `no`, 101/198 y 85/142, diferencia [+4.3, +13.2].
  - Tomar el signo por (par, oración) no movió ni el 42/48 ni el 42/60.
- **Lo nuevo de la tanda 1:**
  - **«siempre +» sobre la misma base.** Con la abstención como error, la red
    da 42/60 (70.0 %) y «siempre +» 41/60 (68.3 %): empatan. Cuando la red da
    signo, 42/48 contra 35/48 (72.9 %). El 70.7 % que se citaba era la base del
    bronce (53/75).
  - **Inversiones de la red:** 23 de los 110 `si` que retiene (20.9 %).
- **El 44 % con *E. coli*:** cuando BioBERT da signo, 11/11 contra 9/11 de
  «siempre +» en las mismas; con la abstención como error, 11/15 contra 11/15.
  El 73.3 % era esa segunda base.
- **Una revisión adversarial de `main` ya fusionado,** con tres lentes
  (integración, confidencialidad y reglas). Cada hallazgo pasó por un
  verificador que intentó refutarlo. Quedaron tres defectos, ya corregidos:
  - `evaluar --particion` dejaba salir un traceback con las rutas del clon;
  - `precision-ciega` imprimía la ruta absoluta de un archivo que faltaba,
    como `--capa` o la red de `--red`. En el servidor esa ruta lleva la
    cuenta;
  - el tablero no decía el tipo de fecha de una corrida por fecha de alta.
- **Suites:** raíz 1 493 y etapa2 528, con el `.venv` y con el Python del
  sistema.

**Lo que Hermes ya corrió** el 23-oct a las 19:40 UTC, con el código de las
ramas antes de su revisión. Los informes filtrados están en
`salidas/contraste/`.
- **Contraste, red oficial:** las cifras de antes, y además:
  - **el signo contra «siempre activa»:**
    - cuando la red da signo, 319/366 contra 280/366 (76.5 %);
    - con la abstención como error, la red da 319/605 (52.7 %) y «siempre
      activa» 448/605 (74.0 %). **Con la abstención como error, la red pierde
      contra decir siempre activa;**
  - **la orientación por estrato:** Histórica 505/536 y Ambos 137/138;
  - **el techo de la regla a):** 720 de las 1 560, con 0 filas encontradas por
    la red fuera de él;
  - **la conciliación, cerrada:** 6 filas con locus inválido, 80 que citan el
    artículo excluido junto con otro, y ninguna de homología que lo cite.
- **Contraste, red recomendada:**
  - 10 592 aristas, de las que 1 533 son expandidas y se omiten;
  - 9 012 pares de locus y el mismo dirigido, 642/1 560;
  - signo 313/360 cuando lo da;
  - 7 850 candidatas nuevas.
- **Tablas, preliminar:**
  - 3 de los 5 artículos no tienen XML (367 de las 672 filas).
  - El 2.º sí tiene: de sus 191 filas, en 188 falta del XML al menos uno de
    los dos locus. Lo probable es material suplementario.
  - El revisor arregló después las celdas que abarcan filas y el título de los
    grupos de tablas, así que se rehace con el código fusionado.
- **Lo que vale:** los arreglos de la revisión del contraste no tocan conteos,
  así que sus cifras se quedan. Hermes las vuelve a correr con `main` para
  confirmarlo.

**Decisiones por omisión** (van a la hoja de entrega):
- **Una inversión** es todo `si` cuya dirección difiere de la del bronce, y
  eso incluye `ninguna`.
- **Los ítems de `precision-ciega --particion`** cuya oración está en train se
  cuentan y no se excluyen. Solo se excluye por PMID.
- **Si un mismo (par, oración) sostiene aristas de signos distintos,** el ítem
  queda sin signo. No pasa en la corrida 4.
- **`verificar-contaminacion`** lee la base curada solo con `--base` explícito,
  nunca de `BASE_CURADA`.

**Fase 3, cerrada: el signo de la red como parámetro.** Una pieza, con su
implementador y un revisor, fusionada sobre la fase 2 sin conflictos.
- **Lo que se hizo:**
  - **`grn_comun/signo_lexico.py`** tiene el control léxico del punto 18, sin
    cambios: `evaluar` delega en él, y en 200 000 casos al azar da lo mismo que
    antes.
  - **`grn_red/signo.py`** rehace la cadena de `red.py` y comprueba que da las
    mismas aristas antes de votar. Después aplica el voto léxico, por
    evidencia o por arista, y el voto por artículo.
  - **`consolidar`** gana `--signo-lexico {evidencias,aristas}` y
    `--voto-articulo`, apagados y con `--nombre` obligatorio.
- **El revisor** encontró cuatro reglas del voto por artículo que se podían
  romper sin que fallara ninguna prueba. Agregó una fixture de borde: de 28
  mutaciones sobrevive una, y esa no cambia el resultado.
- **La red por omisión sigue byte a byte.** El flujo dio otra vez 41 de 47
  salidas idénticas, la segunda corrida salió toda «saltado» y `verificar` da
  0. El informe de la recomendada gana las claves del signo, pero su TSV no
  cambia.
- **Las cuatro redes de signo** se armaron en la laptop. Sus huellas quedan en
  la enmienda 1 de `protocolo-tanda2.md`, antes de medir. Aristas con otro
  signo que `red.py`:
  - `signo` (evidencias y voto por artículo): 571;
  - `signo_conservador` (por arista y voto por artículo): 464;
  - `signo_lexico`: 375;
  - `signo_articulo`: 202.

  Las evidencias son las de `red.tsv`, byte a byte: solo cambia el signo.
- **Decisiones por omisión** (`decisiones.md` y la hoja, §5 j):
  - **La variante por arista** vota solo en las aristas sin ningún voto con
    signo de BioBERT: 4 105 de las 4 642 `regulates`. Las otras 537 son
    conflictos de BioBERT y no se tocan.
  - **Si todos los artículos de una arista mixta se abstienen,** sigue con
    `conflicto` = sí (170 aristas).
  - **La confianza** sigue la definición de `red.py`. Una arista que firmó solo
    el léxico queda sin confianza.
- **Suites:** raíz 1 543 y etapa2 528.

**Fase 4, cerrada en código: Ouroboros v0** (`docs/ouroboros-v0.md`).
- **Cómo se hizo:** el implementador se cortó por el límite de sesión, y una
  continuación terminó la rama en el mismo worktree. Después la revisaron dos
  revisores.
- **Lo que entra:**
  - `grn_ouroboros`, con estas piezas:
    - la rúbrica y su esquema;
    - la calibración;
    - el motor, que exige el digest y la cuantización;
    - las cinco herramientas, apagadas por omisión;
    - el anotador con su caché por entradas;
    - el agente de Strands sobre `OllamaModel`;
    - Strands Evals con evaluadores propios;
    - el CLI y el prompt v0.
  - `grn_bronce/db.vecinas()`, en solo lectura.
  - `grn_verificacion/concordancia.py` y `cli concordancia`, de biblioteca
    estándar.
  - El extra `[ouroboros]`, con versiones fijas y el marcador `python_version
    >= '3.10'`.
  - `.venv-ouroboros` en `.gitignore`.
  - `test_contaminacion` vigila el paquete y sus prompts; etapa2 sigue en 528.
- **Las configuraciones pre-registradas:**
  - `principal`: sin think, T = 0, semilla 42, `num_ctx` 4 096 y
    `num_predict` 512;
  - `con_think`: T = 0.6, top_p 0.95, top_k 20, `num_ctx` 8 192 y
    `num_predict` 4 096.
  - Una respuesta truncada, sin JSON válido o fuera de la rúbrica es
    abstención, y la abstención cuenta como error en todos los campos.
- **Las revisiones corrigieron ocho defectos.**
  - **Ceguera:**
    - una `--salida` bajo `salidas/revision` se colaba con un enlace;
    - la lista de archivos ciegos de la tanda 2 omitía `experimento.json`,
      que copia la hoja.
  - **Fugas en `concordancia`:**
    - imprimía en las matrices un valor fuera de la rúbrica;
    - imprimía el valor en sus errores de lectura.
  - **Guardas incompletas:**
    - la guarda de Bedrock no llamaba al anotador;
    - la de contaminación no leía los prompts.
  - **La llave de la caché** no medía el código de las herramientas, cuyas
    descripciones lee el modelo.
  - **Versiones:** `pydantic` iba sin versión fija.

  Además, con 50 mutaciones a propósito, se reforzaron las pruebas de la
  caché, de la abstención y del rechazo de la carpeta del experto.
- **Python 3.8 de verdad, por primera vez.** Un revisor instaló un 3.8.20 en
  el scratchpad, sin tocar el sistema. La raíz y etapa2 pasan ahí. Las pruebas
  de Strands corrieron en un entorno del scratchpad: 199 en verde y una
  saltada, la del corpus.
- **Al fusionar:**
  - **El conflicto en `grn_verificacion/cli.py`:** se quedan los dos
    subcomandos, y `concordancia` pasa sus errores por el mismo filtro que
    `evaluar`.
  - **Una prueba de `concordancia`** se ajustó a que `leer_anotacion` valida
    ya la rúbrica entera, desde la fase 2.
  - **La frontera del prompt:** en el checkout principal, donde sí está el
    CSV de candidatas, la prueba corre de verdad. El prompt no comparte 40
    caracteres con ninguna oración candidata.
- **Suites:** raíz 1 772 (84 saltadas, las de Strands entre ellas) y etapa2
  528, con el `.venv` y con el Python del sistema.
- **Todavía no ha corrido contra Ollama.** Eso lo hace Hermes
  (`servidor-cierre.md` §7). El prompt se congela con un commit, y su huella
  en una enmienda del protocolo, antes de la tanda 2.

**Lo que corrió Hermes con `main` en `d530907`** (el 24-oct entre 01:01 y
01:02 UTC; `servidor-cierre.md` §0 a §6):
- **Suites:** las dos pasan, 1 543 pruebas, con el 3.10 de pseudoRE y con el
  3.8 del sistema. Es la primera vez que el 3.8 del servidor corre el código de
  las fases 2 y 3.
- **Contraste, red oficial y recomendada:** cifra por cifra lo mismo que la
  corrida de las 19:40 UTC, incluida la conciliación 6 / 80 / 0. Quedan
  confirmadas con el código revisado.
- **Tablas:** iguales a las preliminares. Los arreglos de la revisión no
  movieron nada, porque en estos 5 artículos hay una sola tabla, de 4 filas.
  - En la §2 del informe las columnas suman 702 y no 672: 30 filas citan dos de
    los cinco artículos y cuentan en las dos.
  - La §1 cuenta cada fila una vez.
- **`precision-ciega` sin el train de v1 y v2** (las 4 corridas, código 0):
  - **Lo que se excluye:** las particiones de v1 y v2 sacan los mismos 92
    PMIDs y 30 ítems. Quedan 169 anotados (1 sin anotar), y ninguno tiene su
    oración en train.
  - **El bronce:** 86/169 = 50.9 % [43.4, 58.3] con dirección; inversiones
    36/122.
  - **Las redes, sobre los mismos 169:**

    | modelo | red, con dirección | retiene de las verdaderas | diferencia pareada | signo, abstención como error («siempre +») |
    |---|---|---|---|---|
    | *E. coli* | 73/121 = 60.3 % [51.4, 68.6] | 73/86 = 84.9 % | [+4.7, +14.9] | 38/51 = 74.5 % (36/51) |
    | curada v2 | 70/112 = 62.5 % [53.3, 70.9] | 70/86 = 81.4 % | [+6.2, +17.3] | 39/53 = 73.6 % (39/53) |
    | curada v1 | 10/13 = 76.9 % [49.7, 91.8] | 10/86 = 11.6 % | [+2.1, +47.9] | 2/8 (5/8) |

  - *E. coli* da lo mismo con las dos particiones, porque los 92 PMIDs son los
    mismos.
  - **La sensibilidad con las negadas como `no`** no cambia la conclusión: el
    bronce da 82/169, *E. coli* 71/121 y la v2 68/112.
  - **Avisos de la rúbrica:** 5 `si` con negada y 16 `si` o `dudoso` sin signo
    o sin tipo.
- **`evaluar --particion`, el 44 % por par visto al entrenar:**
  - **Lo visto:** 12 de las 50 tienen el par visto, ninguna su PMID ni su
    texto.
  - **v2:** P1 16/28. Con el par visto da 5/8 y sin él 11/20. El signo da 9/12
    cuando lo da, igual que «siempre +» (9/12). Con la abstención como error
    da 9/15, contra 11/15.
  - **v1:** P1 5/9 (visto 2/3, no visto 3/6) y retiene 5 de 22. El signo da
    5/12 cuando lo da, contra 9/12, y 5/15 con la abstención como error.
  - **El control:** el bronce sin filtro también acierta más en los pares
    vistos, 6/12 contra 16/38. Los vistos son más fáciles para todos, así que
    no hay evidencia de memorización.
- **Lectura:**
  - **Con los artículos de su entrenamiento fuera, la v2 no supera a *E.
    coli*.** Las diferencias caen dentro de los intervalos, y en el signo
    empata con «siempre +».
  - **La v1 descarta casi todo.**
  - **El modelo del flujo sigue siendo el de *E. coli*.** Sobre ítems limpios,
    su red le gana al bronce por [+4.7, +14.9] puntos.
- **Los informes filtrados** están en `salidas/contraste/`.

**Lo que pasó antes de la revisión, y la regla que deja.**
- **Lo que hizo Hermes:**
  - Integró las tres ramas que ya estaban commiteadas en los worktrees de la
    laptop.
  - Empujó esa integración por SSH directo al repositorio del servidor y
    corrió con ella el contraste y las tablas de las 19:40 UTC.
  - Después regresó el servidor a `main`.
  - Subió por `scp` la capa, la red recomendada y los XML.
- **No se coordinó con la sesión principal.** Fue código sin revisar contra la
  base curada. Esta vez las cifras coincidieron con las de `main`, pero una
  revisión que cambiara un conteo habría dejado dos versiones de la misma cifra.
- **Desde hoy Hermes corre solo `origin/main`:** nunca una rama ni un worktree
  de la laptop, y no empuja al clon del servidor. Queda en `CLAUDE.md` y en
  `servidor-cierre.md`.
- **El respaldo de las tandas,** `muestra200_t2` incluida, lo sube el usuario.

**La página portátil de revisión y la segunda anotadora.**
- **Hermes hizo un generador** de la revisión ciega en un solo HTML, sin
  servidor, para quien anota fuera del laboratorio, con su guía. Entró al
  repositorio como `revision_portatil.py` y `docs/guia-anotacion.md`.
  - **`exportar-html`** escribe la página, y **`desde-respaldo`** convierte su
    respaldo en el CSV.
  - **Lo que cambió al integrarlo:**
    - las opciones, las columnas, el tope y el patrón del id salen de
      `revision.py`, en vez de copiarse a mano;
    - la lógica (tramos, validación y CSV) va en un bloque sin DOM;
    - todo `<` de los datos se escapa, para que una oración con `<!--` no
      altere el bloque.
  - **Las pruebas** (`pruebas/test_revision_portatil.py`):
    - la página no lleva nada de la llave ni recursos de fuera;
    - en node, la lógica de la página valida igual que `revision.validar` en
      2 304 combinaciones, mide igual que `revision.anotaciones` y exporta el
      mismo CSV byte a byte;
    - lo exportado pasa `precision_ciega.leer_anotacion`.

    Dos mutaciones a propósito (el tope con `>=` y el CSV sin comillas en un
    salto de línea) las hacen fallar. Sin node, esas pruebas se saltan
    diciendo por qué.
- **El tope de 15 minutos por tramo también en `revision.py`,** para que las
  dos midan igual.
  - Un tramo más largo no se suma y se cuenta en `tramos_largos`, una columna
    nueva del CSV exportado.
  - `precision-ciega` reporta esos tramos.
  - El tope no toca la tanda 1, que no tiene tiempos.
- **La tanda 2 se anota con la página portátil:** `protocolo-tanda2.md`,
  enmienda 2, antes de medir. Su página es
  `salidas/revision/muestra200_t2/revision_tanda2.html`, con 200 ítems. Nadie
  había empezado a anotar.
- **La segunda anotadora:**
  - **Qué anota:** 50 ítems de la tanda 1, elegidos al azar con semilla
    20261024 entre los 198 que anotó el experto, con
    `random.Random(20261024).sample` sobre los ids ordenados.
  - **El registro** está en
    `salidas/revision/doble_curadora/_registro_seleccion.json`, con los ids y
    la sha256 de la hoja y de la anotación del experto. No se le manda.
  - **Su página** la generó Hermes con su script, antes de integrarlo. Tiene
    las mismas columnas, el mismo tope y la misma validación, así que lo que
    exporte se lee igual.
  - **El acuerdo entre humanos** sale con `cli concordancia --experto
    <tanda 1 normalizada> --modelo <lo que exporte> --entre-humanos`:
    - compara solo los ítems que anotaron las dos, sin abstenciones ni
      filtro;
    - da el acuerdo y el κ de Cohen por campo.
  - **Es exploratorio:** con 50 ítems el κ tiene un intervalo ancho. El
    acuerdo en `tipo` lleva la salvedad de la tanda 1.
- **Suites:** raíz 1 790 y etapa2 528, con el `.venv` y con el Python del
  sistema.

**El cierre del día:**
- **Los protocolos,** commiteados antes de medir: el de la tanda 2, con la
  enmienda 1 (las huellas de las redes), y el de la prueba con abstracts
  nuevos.
- **El congelamiento de la prueba con abstracts nuevos:**
  `docs/congelado-prueba-nuevos.json` y la etiqueta `congelado-prueba-nuevos`,
  antes de descargar nada.
  - Lleva el modelo de *E. coli*, los umbrales de `red.py`, la red de la
    corrida 4 y los recursos del bronce.
  - Ouroboros no entra, por omisión.
- **Los worktrees** de las fases 2 a 4 se borraron con sus ramas, ya
  fusionadas.

**Abierto:**
- la sesión de calibración 2 con el experto, y luego la tanda 2 en la página:
  `python servidor.py --revision salidas/revision/muestra200_t2 --abrir`;
- lo que corre Hermes en el servidor (`servidor-cierre.md` §2 a §7);
- congelar el prompt de Ouroboros después de la calibración y la tanda 1, con
  su huella en una enmienda de `protocolo-tanda2.md`;
- la descarga de los abstracts nuevos (`protocolo-prueba-nuevos.md`), cuando
  se decida;
- las reglas de dirección con las 39 inversiones de la tanda 1 (3.2, si
  alcanza).

## 22 de octubre de 2026 — el sorteo de la muestra ciega, la tesis al día y la pregunta de operones reescrita

- **`grn_verificacion/muestra.py`**, con el subcomando `cli muestra`, sortea la
  muestra ciega de anotación tal como la define la rúbrica (§6 a §8):
  - por oración, con el par que orientó el bronce y sin decir cuál es el
    regulador;
  - aleatorio simple, con semilla 20261024;
  - dos tandas, la segunda para barajarla en el servidor con las candidatas
    nuevas;
  - el 25 % doble.
  - **Salidas:** las hojas llevan solo las columnas de la rúbrica.
    `dobles.csv` va a quien reparte y adjudica, sin la orientación del bronce,
    y `llave.csv` queda solo para el análisis.
  - **Población de la corrida 4:** 5 833 oraciones con regulador y blanco en el
    CSV de candidatas. Quedan 4 864 tras las exclusiones: 832 por PMID
    reservado, 47 por oración reservada, 5 sin el par del bronce en la capa y
    85 repetidas.
  - **Todavía no se sortea:** espera a que el asesor valide la rúbrica el
    viernes. Suites: raíz 1 237 con el muestreo.
- **El Documento de Tesis v1 en claude.ai** quedó al 21-oct: la v2 de la
  curada, una tabla con lo del 21-oct (sintaxis v2, verificación, paquete de la
  red, contraste), las erratas de la base (5 584 interacciones sobre 3 006
  locus) y de los documentos (2 354 procesados de 2 361), y las filas de
  «¿Hubo solución?» y de los formatos de la red.
- **La pregunta de la decisión 3** se reescribió para hacerla en persona el
  viernes 23. La anterior empezaba por «son bases distintas» e invitaba a
  repetir la respuesta verbal. La nueva parte de las 2 850 filas inferidas por
  homología desde PA14 y pregunta si también se infirieron filas por
  pertenencia a operón.
- **El 8 339 del resumen del bronce no era «con regulador y blanco».**
  - La fila contaba las candidatas con regulador, tuvieran blanco o no. Con un
    solo TF y más de un gen más en la oración, `identificar` pone el regulador
    y deja el blanco vacío.
  - En la corrida 4, contado sobre el CSV de candidatas: 8 339 con regulador,
    5 833 con regulador y blanco, y 2 506 con regulador y sin blanco. La
    corrida 1 tenía las mismas 5 833, de donde salieron las 50.
  - La fila ahora dice «con regulador asignado», con otra debajo para las que
    tienen también blanco (`con_regulador_y_blanco` en `conteos_de`, con su
    prueba). Raíz 1 238 en verde, y `verificar` sigue en 0.
  - La tesis v1 citaba el 8 339 como «con regulador y blanco»: se corrigió en
    claude.ai y va en la fe de erratas de `reunion-asesor-23oct.md`.
  - Cambió el código del bronce, así que la próxima corrida del flujo rehará
    su exportación y los pasos que la siguen. BioBERT sale de caché y no se
    mueve ninguna cifra; el resumen ya saldrá con la etiqueta nueva.

- **La tabla del release 22.1 de PGD entró como foto vigente** (pendiente
  4.3). Geoff Winsor la mandó el 21-oct en `.xlsx`, con permiso de uso y la
  cita Winsor et al. 2016.
  - Se pasó a CSV con dos reparaciones del export (el nombre de fabAB partido
    por su coma y el espacio duro de olsBA mal codificado), y entró con
    `extraer --fuente pgd --archivo`, `curar`, `catalogo` y
    `flujo.py --corrida 4 --rehacer-operones` (`guia-operones.md` §8, D).
  - Fila contra fila, frente a la de 2021: los mismos 1 290 operones, genes y
    PMIDs. Cambian 30 nombres de gen y el inicio de PA1414.
  - `operones_base.tsv` sale idéntica byte a byte (`66b594bba16236d9`).
    `capa_resumen`, `evaluacion` y `red_informe` no cambian, y
    `evaluacion_oro` solo cambia su hora. La corrida siguiente sale toda
    «saltado» y `verificar` da 0.
  - La hoja de fuentes del catálogo dice la fecha de los datos de esta tabla
    por su huella (`exportar.PGD_POR_CORREO`, con su prueba).
  - Al compararlas, primero se indexó por (operón, locus) y parecía que
    cambiaban 8 PMIDs. Era un artefacto: PseudoCAP repite el gen una vez por
    artículo. La comparación buena es fila completa contra fila completa.

- **Las 20 oraciones sintéticas de calibración** para la sesión del 24-oct
  (`calibracion-anotacion.md`, la llave, y `calibracion-hoja.csv`, la hoja de
  los ayudantes). Son 20 ítems en 19 oraciones: 11 `si`, 4 `dudoso` y 5 `no`.
  - Ninguna comparte 40 caracteres con una candidata de la corrida 4 ni con
    los XML de PMC. Tres reescritas por chocar con fórmulas de la literatura.
  - Un revisor las anotó a ciegas solo con la rúbrica y coincidió con la
    llave en todos los valores. Por su revisión entraron F5 y F7, c13 pasó a
    «suggest» y c17 a solo actividad.
  - Encontró dos huecos de la rúbrica v1 para el viernes: las fusiones
    reporteras y cuándo es obligatoria la marca «condición».

- **El LLM sobre la oración pasa a la tesis** (`decisiones.md`, entrada nueva;
  `plan-tesis-plata-llm.md`; decisión j del guion). Una revisión externa
  señaló que el multiagente de la tesis v1 contradecía «Lo que no vamos a
  hacer».
  - El cálculo de potencia confirmó el recorte: de 200 oraciones salen unos
    35-65 ítems con signo, y contra «siempre activa» la potencia es de 0.24 a
    0.54. La puerta pediría 150-250 ítems.
  - El servicio social cierra con la capa determinista y una muestra ciega
    de 200 con un anotador.

- **La reunión del 23 se canceló, y el servicio social se entrega terminado.**
  `reunion-asesor-23oct.md` pasa a ser la hoja de entrega: cada decisión
  abierta va decidida por omisión, con su parámetro y su cifra alternativa.
  Al asesor solo se le pregunta el permiso para correr el contraste y el 44 %
  con los tres modelos en su servidor.
  - **Las reglas de consolidación son parámetros** (`grn_red/consolidar.py`;
    el usuario autorizó cambiar `CLAUDE.md`).
    - Por omisión es `red.py` byte a byte: `red.tsv` y `red_evidencias.tsv`
      tienen el mismo sha256 antes y después del cambio del paso `red`.
    - El paso nuevo `red_recomendada` da 10 592 aristas contra 8 827, con la
      autorregulación marcada, el nivel de soporte y 146 operones expandidos.
    - La segunda corrida sale toda «saltado», y `verificar` da 0.
  - **La muestra de 200** se sorteó con `--tandas 1 --fraccion-doble 0` en
    `salidas/revision/muestra200` (población 4 864, semilla 20261024). La
    rúbrica tiene su enmienda 1: un anotador experto que juzga lo que afirma
    la oración y no lo que sabe. La calibración suma c21 para probarlo.
  - **`cli precision-ciega`** da la precisión pareada del bronce y de la red,
    con la retención por oración.
    - Con la red de hoy, 144 de los 200 ítems sostienen una arista (72 %).
    - Por par, en cambio, 194 de 200 están en la red. Por eso la retención
      se mide por oración: un par puede entrar por otra oración del corpus.
  - **La pestaña «Revisión» del tablero** (`revision.py`, `servidor.py
    --revision`): cola, resaltado, campos de la rúbrica, tiempo por ítem,
    anotaciones de solo anexar y exportación al CSV que lee `precision-ciega`.
    - Probada por HTTP real sobre una copia: guarda, retoma tras reiniciar y
      exporta.
    - Las 200 oraciones resaltan sus dos entidades.
  - Suites: raíz 1 306 y etapa2 528.

**Abierto:**
- **`muestra.py` usa funciones privadas** de `entrenamiento.py` (`_reservada` y
  `_pmid_valido`): conviene hacerlas públicas al tocar ese archivo.
- **El contraste con la base real** lo corre el usuario (`contraste-curada.md`).

## 21 de octubre de 2026 — los dos bundles del servidor en main, la alineación v2, verificar-corrida, el contraste y los documentos del viernes

Es el primer día del cierre técnico del Documento de Tesis v1: el calendario
quedó en PLAN §3.0. El trabajo arrancó la noche del 20 y se cortó a la 1:20 por
el límite de sesión; se retomó a las 10:00.

**Integración, sin push.**
- El primer bundle del servidor se fusionó como `servidor/main` (`2802870`),
  junto con un arreglo para Windows de `test_el_filtro` (`ad9a748`).
- El segundo bundle, con la v2 (entrada de abajo), entró en `f05951a`.
- Antes de traer cada uno se revisó en memoria: autor y committer son el
  usuario en los 26 commits, y no hay rutas, host, IP, filas, locus ni números
  con forma de PMID.
- La bitácora del 20-oct decía que el bundle estaba «sin fusionar»: ya no.

**Lo que entró a main**, cada pieza en su rama y su worktree:
- **`sintaxis-v2`.** La mención que pierde en `filter_spans` se alinea a su
  contenedor, y el par interno sale con la voz nueva `mismo_token`. No se parte
  el token: el porqué está en `plan-sintaxis-bronce.md` §7. El criterio se
  commiteó antes del código y **se cumplió**: los pares `sin_alineacion` bajan
  de 8 485 a 0, sin cambiar ninguna otra línea ni ninguna cifra de
  `evaluacion.json`. Ahora 600 pares se orientan. D1 sigue en 1 de 4.
- **`verificar-corrida`.** `cli verificar` revisa los invariantes I1 a I5 de una
  carpeta del flujo, con la base abierta de solo lectura, y escribe un JSON y un
  HTML autocontenido. Sobre `corrida4_run22` sale con código 0, antes y después
  de la v2:
  - normalización 95.07 %;
  - 14 de 14 comprobaciones de la cadena;
  - partición de *E. coli* sin fuga;
  - corpus v0-agosto verificado.
- **`contraste-curada`.** `cli contraste` reproduce PLAN 2.4 y mide el recall de
  la red con el estrato BioBERT aparte. Solo se probó con bases sintéticas: no
  se ha corrido contra la base real. El PMID B llega por un archivo de
  exclusiones, nunca nombrado. Ver `contraste-curada.md`.
- **`docs-viernes`.** `reunion-asesor-23oct.md`, con la fe de erratas de la
  tesis v1 y nueve decisiones, y `rubrica-anotacion.md`.
- **Decisiones del 20-oct** en `decisiones.md`: CollecTF fuera de la base de
  conocimiento y de `es_tf` (ninguna de las 29 marcas con `collectf` depende
  solo de él), y la base de conocimiento sin base vectorial.

**Corridas** (respaldo y registros en `salidas/respaldos/`):
- R2a, bronce + pares + BioBERT. Las huellas de `pares.jsonl` (`3cba785069ad9998`)
  y `predicciones.jsonl` (`53fca7ac6c775844`) no cambian, y BioBERT dice «ya
  están hechas», sin reclasificar.
- R2b, la línea base. Reproduce exactamente la del 20-oct.
- R2c, la v2.
- La tercera corrida del flujo sale toda «saltado».

**Suites:** la raíz da 1 110 en verde antes de la v2. etapa2 da 528. La
sintaxis en `.venv-nlp` da 59.

**Abierto:**
- **`grn-red-paquete`** se fusionó esa misma tarde, después de que el usuario
  borró el `settings.local.json` de la noche, cuya regla `Bash(*servidor.py*)`
  negaba el `git add` del tablero.
  - Sobre la corrida 4 dio 1 809 nodos y 8 827 aristas, con 0 colisiones; la
    segunda corrida sale «saltado».
  - Suites: raíz 1 202, etapa2 528 y sintaxis 59.
  - CLAUDE.md ya no lista `grn_red/` como fuera de alcance; lo que sigue fuera
    son las reglas de consolidación, hasta que las revise el asesor.
- **El push** lo hace el usuario. `main` contiene el `main` del servidor
  (`a2e8d02`), así que el servidor podrá hacer `pull --ff-only`.
- **Para el viernes 23:** las nueve decisiones de `reunion-asesor-23oct.md`, y la
  pregunta escrita de la decisión 3 de operones, que sigue sin mandarse.

## 20 y 21 de octubre de 2026 — la v2 sin pesos de clase, y ninguna reemplaza al modelo de *E. coli*

La v1 salió sesgada a la represión en el flujo, y la hipótesis fue que venía de
los pesos de clase. Primero se escribió la enmienda 1 del protocolo (`56bf3b1`):
cambian solo los pesos, y para ir al flujo una versión tiene que cumplir dos
criterios. El segundo es que su signo en el patrón de oro despegue del azar y
de «siempre activa». Después se entrenó la v2: `reentrenar --sin-pesos-de-clase`
(`bc4c06b`), del 21-oct 04:12 a 05:01 UTC, sin relanzamientos. Los resultados
están en `resultados-curada-v2.md`.

| | v1 (con pesos) | v2 (sin pesos) | *E. coli* (8-oct) |
|---|---:|---:|---:|
| validación cruzada: macro-F1 | 0.4917 | 0.4853 | — |
| diferencia contra la línea base, IC95 | +0.110 [0.022, 0.193] | +0.104 [0.022, 0.182] | — |
| F1 activates / no_relation / represses | 0.49 / 0.70 / 0.28 | 0.55 / 0.73 / 0.18 | — |
| corrida 4: activates / represses predichos | 14 872 / 16 581 | 27 591 / 6 498 | 18 822 / 12 330 |
| red: aristas (activación / represión) | 1 025 (236 / 744) | 4 003 (3 412 / 380) | 8 827 |
| oro: exhaustividad | 93/144 = 64.6 % | 135/144 = 93.8 % | 137/144 = 95.1 % |
| oro: acierto de signo | 38/82 = 46.3 % | 90/126 = 71.4 % | 92/105 = 87.6 % |
| «siempre activa» en esas filas | 70.7 % | 70.6 % | — |
| criterio 2 de la enmienda | no | no (p = 0.47) | sí |

**Lectura:**
- Las dos versiones superan a la línea base de memorización: leen algo de
  la oración. Ninguna lee el signo. Sin pesos, el sesgo pasa de la represión
  a la activación, y el 71 % de la v2 es lo que da contestar siempre
  «activa».
- **Según la regla escrita antes de entrenar la v2, ninguna reemplaza al
  modelo de *E. coli*.**
- Lo más probable es que el signo no se pueda aprender de esta supervisión
  distante: la oración de un par que la base registra como represión no
  tiene por qué decir «reprime», y `represses` tiene 139 ejemplos de 40
  artículos.

Detalles:
- Las salidas de las dos pruebas se quedan en el servidor
  (`~/grn-guillermo/flujo/corrida4_run_22_…` para la v1 y
  `corrida4_curada-v2`).
- El checkpoint de las dos versiones se llama igual (`run_22_…`), así que
  `flujo.py --modelo` les daría la misma carpeta. La caché del BioBERT las
  separa por la huella de los pesos, pero las salidas de la red y la capa se
  pisarían. Por eso la v2 se probó en una carpeta propia.

Abierto:
- el 44 % con las tres (falta subir la carpeta del flujo de la laptop);
- si se intenta otra cosa para el signo: un umbral por clase calibrado en dev,
  o etiquetas de signo juzgadas a mano;
- el aviso al asesor.

---

## 20 de octubre de 2026 — lo de operones que no depende del asesor

El usuario pidió avanzar en todo lo pendiente de operones que no dependa de
una decisión del Dr. Edgardo. Queda en la rama `operones-pendientes`, que sale
de `main` (`7e355a8`), **lista y sin fusionar**, como eligió el usuario.
Quedan fuera las decisiones D1 a D9 de `operones-asesor.md` y la decisión 3
con su guarda (3.13).

**Commits, uno por tema; los de código, con sus pruebas:**

| commit | qué | pendientes |
|---|---|---|
| `bdec953` | las comprobaciones previas van antes de abrir la extracción, y lo que falla después la cierra incompleta; `extraer` y `reparsear` salen con 1 si algo falló; un XML ilegible o un BioCyc vacío es `FormatoDesconocido`; la foto vigente es la última completa con filas; `--archivo` no pide correo; se va el código muerto | 4.4, 4.11, 4.12, 4.13, 4.15 |
| `58b4389` | `reparsear` busca el crudo en tres lugares y se queda con el que tiene la huella registrada; lo nuevo se registra relativo a la raíz de datos | 4.16 |
| `660aa2b` | el sufijo `.N` cuenta en la adyacencia; la copia versionada del GFF va primero y `curar` dice cuál usó; los conflictos llevan el nombre; BioCyc aporta su `common-name`; ODB tiene pruebas | 4.1, 4.2, 4.6, 4.7, 4.14 |
| `d69ad19` | `exportar --pendientes`, la lista de revisión de las 16 TUs | 4.5 |
| `6fa290f` | `--rehacer-operones` rehace siempre; el paso declara sus entradas reales y avisa si cambiaron | 3.14, 4.10 |
| `45be00d` | la capa se niega a mezclar dos versiones de la base; el informe de pares sella `operones_pao1.tsv`; IHF, PrrF y PrrH dejan de contar como operón | 4.18, 4.19 |
| `bdd7f04` | `rutas` vive en `grn_comun`, con un puente en `grn_bronce` | 4.8 |
| `3257165` | en un empate de nombres gana la forma de gen | — |
| `d9a48a8` | el léame dice «todas» cuando lo son | — |
| `d3880ca` | acentos en los mensajes y comentarios nuevos de `grn_operones` | — |
| `13ed3c4` | lo que encontró la revisión en `grn_operones`: `foto_sana` y `reparsear` miran la foto vigente, y más (abajo) | 4.4, 4.11, 4.12 |
| `761743c` | el aviso del paso `operones` se repite hasta que se regenera la base | 4.10 |

Y un commit de documentos, con esta entrada.

**Lo que salió al regenerar:**
- **Con el `common-name` de BioCyc, `MexAB-OprM` desplazaba a `mexAB-oprM`.**
  Miden lo mismo, y el empate lo decidía el orden alfabético de la fuente.
  Ahora, en un empate, gana la forma de gen, que es la que busca el bronce
  (`3257165`).
- **El léame decía «2953 de ellas»** cuando eran todas (`d9a48a8`).
- **Visto de paso, sin arreglar.** Cuando las predicciones ya están hechas,
  `grn_verificacion.cli biobert` imprime «Reutilizadas 59676, clasificadas
  13293», que son las cifras guardadas de la corrida del 8-oct. Parece que
  acaba de clasificar 13 293 pares, y no clasificó ninguno. No es de operones;
  queda anotado aquí.

**Un error de la capa, encontrado al medir.** `es_operon` tomaba por operón
toda entidad sin locus, y IHF, PrrF y PrrH no tienen locus en el diccionario.
Eran 183 pares: los pares cuyo blanco es un operón bajan de 3 605 a 3 422.

**4.17 se cerró medido, sin cambio de código.** De 8 000 pares marcados como
autorregulación, 616 lo son por operón y solo 12 por un operón sintético del
texto. En casi todos la marca es correcta, y contarlos solo por tabla metía
una arista falsa (MvfR → pqsBR). `etapa2` sigue congelada. El detalle está en
`guia-operones.md` §12.

**4.3 avanzó.** El borrador del correo al curador de PGD, en inglés, quedó en
la conversación y no en el repositorio. Lo manda el usuario.

**Regenerado** con `python flujo.py --corrida 4 --rehacer-operones`, y después
`grn_operones.cli catalogo`, `exportar` y `exportar --pendientes`:
- **La base:** son las mismas 4 250 unidades con los mismos genes.
  - Cambian 69 nombres, todos por BioCyc: 39 unidades que no tenían nombre y
    30 que lo cambian.
  - La huella pasa de `f399bd89da7d558d` a `66b594bba16236d9`.
- **El catálogo:**
  - sin nombre, de 2 992 a 2 953;
  - no adyacentes, de 55 a 17;
  - para revisar, de 117 a 81.

  No se mueven las 738 con dos fuentes o más, las 1 574 con promotor ni las
  325 iguales al catálogo del paso 1.
- **La lista de revisión:** 16 unidades, 21 PMIDs y 22 filas. Es la misma
  del 24-sep y costó una sola petición a PubMed.
- **La corrida 4:** no se mueven estas cifras:
  - las 1 219 unidades que anotan;
  - las 23 445 candidatas con operón;
  - las 17 326 oraciones de la capa con operón;
  - los 38 307 pares con el blanco en un operón;
  - las evaluaciones, con 4 de 190 relaciones del oro y 8 de 93 oraciones de
    la auditoría de signo unidas por operón.

  BioBERT no clasificó nada. Los pares salieron idénticos, con la misma
  huella, y el puente encontró sus predicciones ya hechas para ese modelo.
- **El flujo corrió nueve veces.**
  - Tres con `--rehacer-operones`. La segunda fue después del desempate de
    nombres. La tercera, con el código ya corregido por la revisión, releyó
    la foto vigente de las cuatro fuentes y dio la misma huella.
  - Dos avisaron que cambiaron las entradas del paso sin la bandera: después
    del léame y después de los acentos. Ninguno de los dos cambios toca la
    base, y en las dos corridas el resto salió «ya hecho».
  - Una solo volvió a sellar el paso `operones`, tras la tercera regeneración.
  - Tres salieron todas «saltado»; la última fue la novena.

**La revisión independiente.** Dos revisores leyeron la rama contra `main`:
uno el código, y el otro los documentos contra el código y las cifras. Las
cifras, los conteos de pruebas y la tabla de commits salieron bien. Lo que
encontraron se arregló con pruebas que fallaban antes del arreglo:
- **`foto_sana` miraba la última extracción completa, aunque estuviera
  vacía.**
  - Con un `--archivo` ilegible encima de una tabla de PGD más nueva, el
    siguiente `extraer --fuente pgd` volvía a bajar la de 2021 y daba por
    retirados los operones nuevos.
  - Es justo el caso del 4.3, cuando llegue la tabla del release 22.1
    (`13ed3c4`).
- **`reparsear` tomaba solo la última completa.**
  - Con una descarga ilegible encima salía con 1 para siempre, no volvía a
    leer la foto que se cura, y `--rehacer-operones` no podía regenerar la
    base.
  - Ahora relee la vigente y después intenta la vacía (`13ed3c4`).
- **El aviso del paso `operones` salía una sola vez.**
  - La corrida que avisaba guardaba las entradas nuevas, y la siguiente daba
    el paso por hecho con la base vieja.
  - Ahora se repite hasta que se regenera y queda en la nota del paso, que el
    tablero muestra (`761743c`).
- **Detalles de código** (`13ed3c4`):
  - la hoja de fuentes y `curar` decían «se cura la anterior» aunque no hubiera
    anterior;
  - un XML con una codificación desconocida salía con traza;
  - lo que fallaba al guardar el bronce dejaba la extracción abierta.
- **En los documentos:**
  - la definición vieja de foto vigente en el catálogo;
  - el orden viejo del GFF en el documento del asesor;
  - dos fechas de estado y cuándo se pide el correo;
  - la segunda causa de `hebra_no_verificada`;
  - lo que dice la hoja de fuentes y el comando de pruebas de la guía;
  - dos comentarios de código que contradecían lo que hace (`flujo.py` y el
    docstring de `curar.py`).
- **Sin arreglar, anotados en `guia-operones.md` §12:**
  - `extraer --fuente cdbprom` sin URL pide el correo aunque no vaya a pedir
    nada;
  - `exportar --pendientes` termina con traza si NCBI contesta su mensaje de
    límite con un 200. Es el punto 5 de la auditoría de `pubmed.py`.

**Documentos al día:**
- `guia-operones.md`;
- `catalogo-operones.md`;
- `PROCEDENCIA.md`, con la segunda versión de la base;
- `operones-asesor.md`, con 81 y 3 422;
- `traspaso-maquina-nueva.md`, con la huella nueva;
- `pendientes.md` y `decisiones.md`, con lo cerrado;
- `CLAUDE.md`, con el comando de `--rehacer-operones`.

**Verificado:**
- suites, con los arreglos de la revisión: la raíz, 995 OK (7 omitidas);
  `etapa2`, 528 OK; `test_sintaxis` en el `.venv-nlp`, 40 OK;
- las pruebas nuevas de cada commit fallan contra el código anterior;
- la guarda de contaminación pasa;
- dos revisiones independientes del diff contra `main`, una del código y
  otra de los documentos; lo que encontraron está arriba;
- el escaneo de confidencialidad del diff: ni datos de `datos/validacion/`,
  ni filas de la base curada, ni host, ni credenciales;
- la base no se abrió por consulta directa: solo la escribieron los comandos
  del paquete.

**Qué sigue:**
- mandar el correo al curador de PGD (4.3);
- la pregunta escrita de la decisión 3 y las decisiones D1 a D9, que son del
  asesor;
- fusionar `operones-pendientes` cuando el usuario lo decida;
- mudar a `grn_comun` los importadores que quedan del puente
  `grn_bronce/rutas.py`, al tocar cada archivo;
- los dos detalles que la revisión dejó sin arreglar (`guia-operones.md` §12);
- borrar las ramas ya fusionadas (pendiente 9.10).

---

## 18 de octubre de 2026 — las ligas de las cuatro fuentes de operones

El usuario pidió una documentación oficial de las ligas de donde se tomó cada
fuente, con el detalle de Pseudomonas Genome DB. Sus operones salieron de otro
sitio, el GitHub del laboratorio Greene, que publica la misma información.
Queda en un documento propio, **`docs/fuentes-operones.md`**:
- de cada fuente: la liga que pidió el encargo, la liga de la que de verdad se
  bajó, por qué, la fecha y el archivo con su tamaño;
- la cadena de evidencia de PGD, eslabón por eslabón con su liga: el desafío
  de Cloudflare, las capturas de Wayback, Lee et al. 2023, el repositorio y el
  commit, la comprobación con *metG* y las direcciones muertas de DOOR;
- las fuentes de apoyo: el GFF de RefSeq, KEGG y UniProt.

Las capturas de Wayback no estaban en el repositorio: se recuperaron de los
registros de la sesión del 27-sep.

**Lo que se verificó:**
- se recalcularon los bytes y la huella de los cinco crudos, y coinciden con
  la hoja de fuentes del catálogo del 27-sep;
- no se pidió nada a pseudomonas.com, operondb, BioCyc ni el IIMAS;
- solo se consultó el índice del Internet Archive.

**Una corrección.** La página de operones de *oprM* tiene una sola captura en
el Internet Archive, del 25-nov-2017. `catalogo-operones.md` §3.3 decía «una
captura de 2024»: el 27-sep se pidió «la más cercana a 2024», y el archivo
devolvió la de 2017. La conclusión no cambia: la captura actual de *metG* que
mandó el usuario dice lo mismo sobre el origen de los datos.

**Lo que no quedó:** la liga exacta del archivo de CDBProm. Se bajó a mano el
18-sep y no se registró, y el sitio prohíbe buscarla con un programa. Queda
identificado por su nombre, su tamaño y su huella.

---

## 16 de octubre de 2026 — los operones, documentados para el asesor y para quien los mantenga

**Dónde estábamos.**
- El entrenamiento del BioBERT con la base curada avanza en el servidor del
  asesor; lo corre el usuario.
- El asesor ya tiene las consultas que pidió.
- `flujo-biobert` y `etl-tramos-export` se fusionaron en `main` el 15-oct.
  Siguen sin borrarse, en local y en `origin`, igual que `etapa2-reparticion`
  (pendiente 9.10).

**Decisión 3.** El asesor contestó de palabra, la semana del 5 al 9 de
octubre, sin ser categórico: «la de operones es una cosa» y GRN_experimental
«es la de redes». Queda así, con la misma frase en todos los documentos:

> Decisión 3 (abierta): respuesta verbal, probable (semana del 5 al 9 de
> octubre de 2026). GRN_experimental es la red regulatoria y no una fuente de
> operones. Falta confirmar por escrito si alguna relación se amplió por
> pertenencia a operón; hasta entonces la pertenencia solo anota.

La pregunta escrita, que manda el usuario, está en `operones-asesor.md` §8.

**Qué se escribió.** Dos documentos nuevos, enlazados entre sí:

- **`docs/operones-asesor.md`, para el asesor.** Contiene:
  - los dos catálogos y las cuatro fuentes;
  - las cifras y cómo entran al pipeline;
  - lo que decidimos por nuestra cuenta;
  - las decisiones D1 a D9 con nuestra recomendación (D8 y D9 son nuevas);
  - la pregunta de la decisión 3;
  - las correcciones al 25-sep.
- **`docs/guia-operones.md`, para quien mantenga los operones.** Contiene:
  - la historia en fechas;
  - los dos catálogos, los comandos con lo que piden y lo que escriben, y las
    tablas;
  - quién lee qué catálogo y el paso `operones` del flujo;
  - cómo regenerar `operones_base.tsv` en una máquina nueva, por tres vías;
  - las pruebas, las cifras con su archivo de origen y los huecos.

**Qué se corrigió:**
- **El guion del 25-sep** lleva una fe de erratas:
  - los operones con promotor: 1 350 → 1 390 → 1 574;
  - PGD no es Pathway Tools;
  - la regla de evidencia de BioCyc;
  - la D5 quedó superada y la base no sustituye al catálogo del paso 1;
  - la hebra se comprueba también en un clon limpio;
  - la D3, reformulada.
- **`CONTEXTO_OPERONES.md`** queda marcado como histórico, con una tabla de
  lo que dice contra lo que hay hoy.
- **Docstrings de `grn_operones`:**
  - la base no sustituye a `operones_pao1.tsv`;
  - las alternativas son subconjuntos estrictos y los solapamientos no se
    marcan;
  - la clave de `operones_descargas` es `(extraccion_id, url)`;
  - la regex propuesta lleva `\d+`.
- **La frase de la decisión 3** quedó igual en el catálogo, `decisiones.md`,
  `PROCEDENCIA.md`, el PLAN y los pendientes. `PROCEDENCIA.md` además pasa de
  97 % a 96.5 %.
- **Lo demás:**
  - `PLAN.md` gana el §1.4 (la reunión del 25-sep) y la fila 34 deja de decir
    «completar»;
  - `CLAUDE.md` lista las cinco tablas de operones;
  - el README enlaza los documentos nuevos;
  - las dos guías de máquina dicen cómo regenerar `operones_base.tsv`.

**Cifras recalculadas sin abrir la base**, solo leyendo `operones_base.tsv`,
el catálogo del 27-sep y las salidas de la corrida 4. Todas coinciden con las
del 27-sep y el 8-oct:
- base: 4 250 / 1 576 / 1 072 / 1 219, y huella `f399bd89da7d558d`;
- catálogo: 738 / 1 574 / 117 / 325;
- corrida 4: 363 / 103 / 447 / 7 136 / 23 445.

Dos copias del GFF de RefSeq, la local y la versionada, dan la misma huella
del contenido. Por eso `curar` sale igual en un clon limpio.

**La historia del 18 al 24-sep** quedó reconstruida de los cuerpos de los
commits, en `guia-operones.md` §0. Fueron siete commits el 18-sep y uno el
24-sep.

**Huecos encontrados al documentar, sin arreglar:** los pendientes 3.14 y
4.10 a 4.19. Los que más pesan:
- el paso `operones` del flujo no declara todas sus entradas, y por eso hoy
  hace falta `--forzar operones`;
- `reparsear` busca los crudos en la ruta de la máquina que los bajó.

**Un tropiezo con la regla de búsqueda.** Un `grep -rn --include=*.py` corrió
desde la raíz y recorrió `datos/` sin salida. La regla pide la herramienta
`Grep`. No mostró nada; se repitió con `Grep`.

**Verificado:**
- suites: la raíz, 922 OK (7 omitidas); `etapa2`, 528 OK;
- los `.py` tocados (solo docstrings y un comentario) compilan, y pasan las
  136 pruebas de `grn_operones` y la guarda de contaminación;
- ningún enlace relativo de los documentos tocados está roto;
- el diff contra `main` no trae correos, host, cuentas, IPs ni filas de la
  base curada;
- una revisión independiente leyó los dos documentos contra el código y las
  cifras, y encontró 13 errores, ya corregidos. Entre ellos:
  - solo el fixture de PGD es real;
  - ninguna prueba llama a `reparsear`;
  - el patrón de oro tiene 181 relaciones atestiguadas de 190;
  - `completa` = 1 también cuando el parseo falla;
  - el paso `operones` tampoco declara `genes_pao1.tsv` ni el GFF.

**Qué sigue:**
1. El usuario revisa las recomendaciones D1 a D9 y manda al asesor
   `operones-asesor.md`, con la pregunta de la decisión 3.
2. Cuando llegue la respuesta escrita, se sigue `guia-operones.md` §11.
3. Borrar las tres ramas ya fusionadas.

---

## 9 al 16 de octubre de 2026 — la pista D: el BioBERT reentrenado con la base curada

Del 9 al 15-oct se construyó `reentrenar` (`grn_verificacion/reentrenar.py`):
un orquestador desprendible que lleva la pista D de punta a punta en el
servidor del asesor y publica solo un informe filtrado. Las decisiones están
en `decisiones.md` y la guía en `entrenamiento-curada.md`.

### Tramo 1 y conciliación (15-oct)

El cotejo contra PLAN.md 2.4 detuvo el primer tramo 1 dos veces, y las dos
con razón:
- Las celdas de `Origen` son etiquetas largas. Por igualdad, todas caían en
  «otro» y las 544 filas de BioBERT habrían entrado como positivos (commit
  `7a8b01b`).
- Los «310 PMIDs» son 309 PMIDs y el único DOI (`0c81488`).

Después coincidió en los 14 conteos sin forzar nada.

### Protocolo (16-oct)

El tramo 1 mostró que `regulates` tiene 6 ejemplos de 2 artículos, ninguno en
dev ni en test, y que el test de la partición única tiene 4 artículos. El
usuario decidió excluir `regulates` en esta versión y evaluar con un protocolo
pre-registrado:
- 5 pliegues por artículo × semillas 42, 43 y 44;
- macro-F1 sobre etiquetas fijas;
- bootstrap por artículo;
- diferencia pareada contra la línea base de memorización.

El código va en `3ffb790` y `6f924e3`. Una revisión independiente encontró 5
defectos, corregidos con su prueba antes del commit; el más serio, un hash
corto con forma de PMID que habría dejado el informe sin publicar. El ensayo
sintético en la GPU real encontró 2 más.

El tramo 1 bis (`6f924e3`) dio 928 ejemplos de 96 artículos, con la línea
base fuera de pliegue en 0.3817, y quedó en el protocolo. Se commiteó en
`27b18f5` antes de entrenar.

### Tramo 2 (16-oct, 15:18 a 15:37 UTC)

Fueron 16 entrenamientos de cerca de un minuto, sin relanzamientos. El estado
terminó «ok» y el informe no trae desviaciones ni avisos. Las cifras están en
`resultados-curada-v1.md` y la ficha en `modelo-curada-v1.md`.

- **Macro-F1 0.4917**, IC95 [0.445, 0.5338], con sd 0.020 entre semillas.
- **La línea base de memorización da 0.3817.** La diferencia es **+0.1100**,
  IC95 [0.0221, 0.193]: **supera a la línea base**, según la regla escrita
  antes de entrenar.
- **La ventaja está en los pares nuevos:** 0.48 contra 0.23, en 831 de los 928
  ejemplos. En los pares ya vistos, recordar la etiqueta acierta todo.
- **Por clase:** `activates` 0.49, `no_relation` 0.70 (empata con la línea
  base) y `represses` 0.28. El signo es lo débil.

### Prueba en el flujo (16-oct, tarde)

Se clasificaron los 72 969 pares de la corrida 4 con el modelo nuevo: 2 min
52 s en la GPU. Después corrieron `red.py`, `evaluar_oro.py` y
`evaluar_signo.py`. Las salidas se quedan en el servidor (`~/grn-guillermo/
flujo/`) y aquí van solo conteos. Se compara con el modelo de *E. coli* sobre
la misma corrida (8-oct).

- **Predicciones:**
  - `activates` 14 872, `represses` 16 581, `regulates` 0 y `no_relation`
    41 516;
  - el modelo de *E. coli* dio 18 822, 12 330, 31 328 y 10 489.
- **Red:**
  - 1 025 aristas (contra 8 827), con 236 activaciones, **744 represiones** y
    45 conflictos;
  - pasan los umbrales solo 3 147 predicciones.
- **Oro**, con el denominador honesto:
  - exhaustividad 93/144 = 64.6 % (contra 95.1 %);
  - **acierto de signo 38/82 = 46.3 %** (contra 87.6 %);
  - debajo de «siempre activa» (70.7 %) y sin despegar del azar (p = 0.69).
- **Trampa del signo:** 51/93 sin umbral y 7/93 con umbral. No cuenta como
  evaluación para este modelo: sus pares entraron al entrenamiento y la trampa
  es casi toda de represiones.

**Lectura:** el modelo le gana a memorizar el par (validación cruzada), pero
en la red real está sesgado a la represión y el signo no sirve. Lo más
probable es que venga de los pesos de clase por la inversa de la frecuencia:
`represses` es la clase más chica, y en la validación cruzada su precisión
fue 0.25. **No reemplaza al modelo de *E. coli* así como está.**

Abierto:
- el 44 % con este modelo, que necesita la carpeta del flujo de la laptop
  (el bronce de la corrida 4);
- decidir si se entrena una v2 sin pesos de clase, o con pesos más suaves,
  como enmienda fechada del protocolo.

### Al cerrar

- **Pendiente del asesor:**
  - el aviso por escrito de la exclusión de `regulates` y de la conciliación;
  - si el modelo reemplaza al de *E. coli* en el flujo;
  - si autoriza la evaluación externa, el 44 % con `flujo.py --modelo`, que
    tiene que correr en el servidor.
- **Se borró** `~/grn-guillermo/ensayo` (datos sintéticos del ensayo).

### Los hashes de esta entrada cambiaron (16-oct, noche)

Los 14 commits hechos en el servidor quedaron firmados con la identidad del
`~/.gitconfig` de la cuenta compartida, que es de otra persona. Antes de
empujarlos se les puso el autor correcto con `git filter-branch`. Contenido,
mensajes y fechas no cambiaron: se comprobó con `git diff` vacío entre la
punta vieja y la nueva. Desde entonces el clon del servidor lleva la identidad
en su `.git/config`.

Cambiaron los hashes. Esta entrada, el protocolo y `resultados-curada-v1.md`
citan los viejos; equivalen a estos:

| viejo | nuevo | commit |
|---|---|---|
| `7a8b01b` | `a8c43b7` | validacion: el origen por palabra clave |
| `0c81488` | `2ecf620` | la base conciliada, 309 PMIDs y 1 DOI |
| `3ffb790` | `30f5f37` | el protocolo de evaluación (código) |
| `53f2d06` | `3c3a3be` | la guía, las decisiones y CLAUDE.md |
| `6f924e3` | `818537d` | el informe del tramo 1 con pliegues (tramo 1 bis) |
| `27b18f5` | `c48eeae` | el protocolo y la ficha (código del tramo 2) |
| `8e4f838` | `633b08f` | los resultados, la ficha y la bitácora |
| `7b0df11` | `646a426` | la prueba en el flujo |

El pre-registro no cambia: se comprueba por fecha, y la del commit del
protocolo sigue siendo 2026-10-16T09:17:56-06:00, anterior al primer
entrenamiento (15:18:06 UTC).

---

## 13 de octubre de 2026 — el paso 0 vuelve a abrirse: tramos por fecha, guardado por lote y exportación

**Qué pasó.** El asesor pidió una consulta sobre cultivos transgénicos
(1990–2026) para otro proyecto. En PubMed trae **83 638 resultados**, y
`esearch` solo entrega los primeros 10 000 de un conjunto: el programa fallaba
a propósito y pedía partir por año. Se corrió por año desde el tablero, con
«límite 1 000» para que arrancara. El diagnóstico, con conteos agregados de la
base: las 10 corridas «ok» de `Dr_edgardo_solicitudv1` consideraron exactamente
1 000 PMIDs cada una cuando PubMed reportaba 4 312–5 849 por tramo; los 5 540
documentos de 2021–2026 son muestras truncadas, cuatro tramos se corrieron dos
veces, y nada en la base decía que se había pedido con límite. Además,
`ingestar()` escribía una sola vez al final: una corrida de 420 lotes cortada
en el 400 perdía todo, contra el principio 2 de CLAUDE.md.

**Qué se construyó** (rama `etl-tramos-export`, sobre `flujo-biobert`; seis
commits, 922 pruebas en verde):

- `pubmed.tramos_por_fecha`: más de 10 000 resultados se parten por fecha de
  publicación con una petición de `esearch` por nodo (sin contar aparte), con
  el punto medio alineado al 31 de diciembre y mitades de días solo dentro de
  un año que rebase el tope; la unión no duplica, avisa si queda corta o si hay
  artículos en dos tramos (`[dp]` empata fecha impresa y electrónica), y un día
  indivisible falla con el día en el mensaje. `buscar_pmids` conserva su firma;
  las fechas aceptan `YYYY`, `YYYY/MM` y `YYYY/MM/DD`. Para 83 638 en 37 años
  son ~30-40 esearch frente a 419 efetch.
- `ingestar()` guarda y vincula cada lote en cuanto llega, vincula primero lo
  ya conocido, acepta `--pausa` (segundos entre lotes, 0 por omisión), recuerda
  la ventana horaria de NCBI en corridas de más de 100 peticiones, resume el
  progreso para caber en las 400 líneas del gestor, y cierra `'error'` con los
  contadores reales.
- `ejecuciones.parametros` (JSON: orden, límite, fechas, lote, pausa, tramos),
  con migración aditiva. `log` y la Bitácora del tablero lo muestran: es lo que
  habría delatado las corridas recortadas.
- `grn_etl/exportar.py`: el CSV y el JSONL salen de `cli.py`, y el paquete zip
  por consulta (`documentos.csv` con BOM para Excel, `documentos.jsonl`, el XML
  y el texto plano de PMC, el PDF solo con `--con-pdf`, y un `LEEME.txt` con la
  query, los conteos, lo registrado que falta en disco y el aviso de NCBI).
  Rutas desde pmid y pmcid validados, nunca desde `descargas.ruta`; escritura
  atómica; en flujo, sin cargar nada entero en memoria.
- Tablero: trabajo `exportar` (no exige correo; las rutas son del servidor),
  `GET /api/exportaciones[/<nombre>]` como cuarta familia de rutas que entregan
  archivos, botón «Exportar» por consulta con la casilla «Incluir PDF», tarjeta
  «Exportaciones» y campo «Pausa (s)» en el run.

**Verificado** con una partición simulada (120 PMIDs fechados, tope 50: cinco
tramos alineados al año, unión exacta, 22 peticiones), un corte en el lote 3 de
5 (quedan 4 documentos vinculados y la recorrida pide solo 6), y un zip
sembrado con un pmcid con travesía y una `descargas.ruta` apuntando a una llave
fuera de la carpeta: nada de eso sale en el paquete.

**Decisiones.** Sin `contar()`; alineado al año; PDF opt-in por peso y
licencias; el CSV suelto sigue en `salidas/` y sin BOM (contrato del README);
la carpeta de paquetes es `<datos>/exportaciones`, que `grn_etl` recibe como
ruta para no importar `grn_bronce.rutas`. La rama salió de `flujo-biobert` y
no de `main` porque `flujo-biobert` tiene diez commits sin fusionar que tocan
`servidor.py` y `web/index.html`; cuando se fusione, esta rama entra limpia.

**Qué sigue.** Fusionar `flujo-biobert` y luego esta rama; borrar
`Dr_edgardo_solicitudv1` desde el tablero (los 5 540 documentos se conservan);
`query add plantas_transgenicas --archivo queries/plantas_transgenicas.txt` y
correrla sin límite de noche o en fin de semana (~480 peticiones). La primera
corrida real dirá, con el aviso unión-vs-total, si la partición por `pdat`
pierde o duplica algo. Pendientes 5.5, 5.7, 5.8 y 5.12 de `docs/pendientes.md`
actualizados.

---

## 8 de octubre de 2026 — el flujo de punta a punta: bronce, BioBERT, sintaxis, capa y tablero

El 2-oct el asesor pidió «correr el flujo con lo que tenemos», y quedó
prometido automatizarlo para ver la capa con funciones biológicas, operones y
la oración, con el BioBERT conectado y las técnicas de NLP investigadas. Para
la reunión del 9-oct el orden fue: flujo + BioBERT, luego NLP, luego tablero,
luego entrenamiento. Se abrió `grn_verificacion/` (paso 2); `grn_red/` sigue
cerrado.

### Lo que se construyó

- **`python flujo.py`**, con `grn_comun/proceso.py`. Son ocho pasos:
  operones → bronce → pares → BioBERT → red → sintaxis → capa → evaluar.
  - Cada paso es un subproceso del CLI que ya existía, así que torch y spaCy
    viven cada uno en su intérprete.
  - Un paso se salta si su huella no cambió. La huella cubre sus entradas, su
    propio código y sus parámetros, y además sus salidas tienen que seguir
    ahí. `--forzar` rehace.
  - Por cada corrida del bronce y modelo hay una carpeta,
    `salidas/flujo/corrida4_run22/`, con `estado.json` (atómico, escrito
    después de cada paso), `flujo.log` y un candado. `flujo.log` guarda ahora
    también las líneas del propio orquestador; antes, una corrida toda «ya
    hecho» no dejaba rastro en él.
  - Cancelar mata el árbol entero, incluido el nieto `clasificar.py`. Los
    códigos de salida son 0, 1 (falló un paso), 2 (uso incorrecto) y 3
    (cancelado).
- **`grn_verificacion/`**, solo estándar:
  - `puente.py` lleva las candidatas del bronce a `clasificar.py` con
    `extraer_pares`, el mismo marcado del entrenamiento. Reutiliza
    predicciones por texto marcado idéntico, y solo del mismo checkpoint:
    misma huella de pesos y tokenizador, mismo `config.json`, `id2label` y
    `max_length`.
  - `capa.py` escribe `capa_pares.csv`, de 56 columnas: oración, funciones,
    operones, BioBERT y sintaxis.
  - `evaluar.py` recalcula el 44 %.
  - `validacion.py` y `entrenamiento.py` preparan el entrenamiento con la base
    curada, que corre en el servidor del asesor (ver más abajo).
  - El paso `biobert` deja su fila en `corridas` con `paso = '2'`.
- **`grn_bronce/sintaxis.py`** corre en un `.venv-nlp` aparte, con spaCy 3.7.5,
  numpy < 2 y `en_core_sci_md` 0.5.4, sin el paquete `scispacy`. Resuelve
  cuatro de los seis bloqueantes del 27-sep, esquiva el de la tabla (la salida
  es un JSONL) y deja diferido el del NER; el detalle está en
  `plan-sintaxis-bronce.md`.
  - Es el único módulo que importa spaCy.
  - Respeta el corte de oración congelado, porque fija `is_sent_start` antes
    del parser.
  - Emite una línea por oración y par no ordenado de entidades, sean o no TF.
- **El tablero gana la pestaña «Pipeline».** Se elige corrida y pasos, se
  corre, se cancela, se ve cada paso y se bajan las salidas.
  - Cancelar es cooperativo y pide un cuerpo JSON.
  - Las salidas se sirven por bloques, con el largo exacto.
  - El gestor atrapa `SystemExit`, que antes mataba el hilo en silencio con
    «terminó bien».
  - El fin de un trabajo se detecta por su identidad: un flujo todo «ya hecho»
    terminaba antes del primer sondeo y la página no se enteraba.
  - Se probó con 52 pruebas nuevas y un humo de punta a punta contra un
    servidor real, sin navegador. Falta que alguien lo use en uno.
- **`etapa2`, solo arreglos permitidos:**
  - `python etapa2/red.py` no arrancaba desde el 3-sep: importaba
    `grn_bronce` antes de `sys.path.insert`.
  - Puntos 36 y 37: `test_clasificar` fuerza «sin torch» y
    `test_extraer_pares` se salta sin los `.jsonl` del asesor.

### Lo que dio la corrida 4 con el modelo run22, en CPU

- **Pares:** 29 659 candidatas → 22 267 oraciones con par → **72 969 pares**,
  66 866 de XML y 6 103 de resumen. 5 828 son el par que orientó el bronce,
  1 604 son otro par de la misma oración y 65 537 no tienen par del bronce.
- **BioBERT:**
  - **59 676 predicciones (81.8 %) se reutilizaron del 27-ago** por texto
    marcado idéntico. Antes de confiar en eso se reclasificaron 14 de ellas.
    Después de la auditoría se reclasificaron 48 más: 24 del 27-ago, 12
    reutilizadas en esta corrida y 12 nuevas. Todas dieron la misma clase,
    con una diferencia máxima de probabilidad de 1e-6.
  - Las 13 293 nuevas tardaron 998 s de CPU.
  - El reparto: `activates` 18 822, `represses` 12 330, `regulates` 31 328 y
    `no_relation` 10 489. Pasan el umbral 55 636.
- **Red preliminar:** 8 827 aristas, 377 TF, 1 775 blancos y 537 conflictos.
  La del 27-ago, ya con el diccionario corregido, tenía 8 488 (8 653 antes de
  corregirlo).
- **Capa:** 72 969 filas de 1 444 artículos.
  - 17 326 oraciones tienen operón.
  - 38 307 pares tienen el blanco dentro de un operón de la base, y 3 605 un
    blanco que es operón.
  - Huella de `operones_base.tsv`: `f399bd89da7d558d`.
- **Idempotencia sobre datos reales:**
  - **La tercera corrida sale con los ocho pasos «ya hecho».**
  - La segunda rehízo el bronce y los pares, porque entre una y otra
    cambiaron entradas de su huella (el CLI del bronce ganó el subcomando
    `sintaxis`).
  - `pares.jsonl` salió idéntico byte a byte, así que BioBERT y la red se
    saltaron solos.
  - Una cuarta, después de tocar `grn_bronce/db.py`, rehízo solo el bronce: su
    CSV salió idéntico y los otros siete pasos se saltaron.

### El 44 %, recalculado con el BioBERT

Mismas 50 oraciones y reglas de `unir_juicios.py`: el dudoso va al
denominador. Unieron 50 de 50, y P0 reproduce 22 de 50.

| | valor | IC 95 % |
|---|---|---|
| P0, bronce solo | 22/50 = 44.0 % | 31.2-57.7 |
| P1, bronce + BioBERT con umbral | 16/37 = 43.2 % | 28.7-59.1 |
| P1', sin umbral | 18/42 = 42.9 % | 29.1-57.8 |
| R1, `si` retenidas | 16/22 = 72.7 % | 51.8-86.8 |
| E1, `no` descartadas | 6/24 = 25.0 % | 12.0-44.9 |
| invertidas descartadas | 1/6 | |
| S1, signo del BioBERT donde lo da | 11/11, con 2 represiones | 74.1-100 |
| línea base «siempre +» | 11/15 = 73.3 % | 48.0-89.1 |

**El filtro no sube la precisión.** Descarta una cuarta parte de las malas y
también una cuarta parte de las buenas. Con las líneas 14 y 27 pasadas a `no`,
quedan P0 = 40.0 % y P1 = 40.5 %: misma conclusión.

**El signo, donde lo da, acierta 11 de 11**, incluidas 2 de las 4 represiones.
Es la primera medición de signo sobre relaciones juzgadas de *P. aeruginosa*,
pero con n = 11, y deja 4 de 15 sin cubrir (3 `no_relation` y 1
`regulates`).

Las evaluaciones de `etapa2` apenas se mueven respecto al 27-ago:
- Oro honesto: exhaustividad 137/144 = 95.1 %, igual que entonces.
- Acierto de signo en el oro: 92/105 = 87.6 %, que despega de la clase
  mayoritaria con p = 0.005. El 27-ago era 90/104 = 86.5 %, con p = 0.0103.
- Trampa del signo: 36/93 = 38.7 % sin umbral y 34/93 = 36.6 % con umbral. El
  27-ago era 34/93 sin umbral y 33/93 con umbral.
- El fenotipo del mutante sigue en 2 de 24, con 14 inversiones.

### Sintaxis (punto 30) y disparador dominante (punto 18)

La ficha de los 6 invertidos (`ficha-invertidos-punto30.md`) se escribió antes
de correr. El usuario la confirmó después de la corrida, sin cambios.

- Esperaba 2 de 4 recuperables y salió **1 de 4** (la línea 20).
- La 8 la orienta mal la regla «RhlR-dependent».
- Ninguna de las 22 `si` se rompe (0/22) y 6 se confirman.
- No cumple el criterio (≥ 3 de 4 y 0 rotas): la dirección sintáctica queda
  como columna informativa. La regla no se ajustó con estas 50.

Sobre los 72 969 pares de la capa:
- 6 446 concuerdan con el orden del BioBERT, 4 103 lo invierten y 55 036
  quedan sin orientar.
- 7 384 no tienen dato: son la autorregulación de una entidad consigo misma
  (NalD → nalD), que la sintaxis no analiza. De los 8 000 pares con
  `autorregulacion = si`, los otros 616 son por operón (PhoB → phoBR) y sí
  tienen dato.
- **8 128 pares (11 %) quedan con una mención sin alinear a los tokens**: es
  lo primero que mejorar en la v2.

Disparador dominante, sobre los 1 186 pares dirigidos (techo 674):

| regla | signo único | mezcla | contradictorio | solo `?` | sin disparador con signo |
|---|---|---|---|---|---|
| bronce de hoy | 114 | 366 | 194 | 512 | — |
| control léxico: el disparador con signo (+ o −) más cercano | 537 | — | 137 | — | 512 |
| sintaxis: el disparador dominante en el árbol | 166 | 129 | 47 | 361 | 483 |

La primera medición del control léxico daba 200, 247, 104 y 635. El código
aceptaba también los «?», y un «regulates» cercano le ganaba a un «represses»
lejano. La auditoría lo encontró; corregido a la regla que se había escrito
antes de medir, da 537 de 674.

**Ojo: estas cifras miden consistencia, no acierto.** Que un par tenga un solo
signo en todas sus oraciones no dice que sea el correcto: eso se mide con
signos juzgados, como el S1 de arriba. Con esa salvedad, el control léxico es
el candidato barato para la v5: solo estándar, no pide `.venv-nlp` y cubre el
80 % del techo. La sintaxis deja menos contradicciones, pero pierde 483 pares
sin disparador.

### Entrenamiento con la base curada: preparado, no corrido

Es supervisión distante en el servidor del asesor; los comandos los corre el
usuario y la base nunca entra a una sesión de Claude. La guía es
`entrenamiento-curada.md`.

- Entra el `pares.jsonl` de esta corrida, que es corpus público.
- **Positivos:** el par por locus y el PMID en `Reference`.
- **Quedan fuera:** homología, `Origen = BioBERT` (sería circular) y signo `d`.
- **Negativos:** coocurrencias de los mismos PMIDs que no están en la base.
- **Reservados:** los PMIDs de la muestra de 50 y las 182 oraciones del
  conjunto ciego (`salidas/flujo/reservas.tsv`, 46 PMIDs).
- Hay 47 pruebas con un `.xlsx` sintético. Una de ellas vigila que la CLI no
  imprima oraciones.

### La auditoría antes de publicar

El repositorio tiene remoto público y el código se iba a clonar en el servidor
del asesor, así que antes del commit todo lo nuevo pasó por cuatro revisores en
paralelo:
- publicación;
- código;
- la guía del servidor contra los CLI reales;
- documentación contra el código y las cifras.

Cada hallazgo lo intentó refutar un verificador aparte. Se confirmaron 48: 2 de
publicación, 8 de la guía, 14 de código y 24 de documentación. Uno se rechazó.
Todos quedaron corregidos, con su prueba cuando eran de código.

Lo que importaba de verdad:

- **La caché del BioBERT identificaba al modelo solo por su `config.json`.**
  Dos reentrenamientos de la receta del run 22 lo escriben idéntico byte a
  byte, así que el modelo entrenado con la base curada habría heredado sin
  aviso las predicciones del limpio.
  - Ahora la firma lleva la huella de los pesos y del tokenizador.
  - Las metas viejas, del 27-ago y de este día, se sellaron a mano con esa
    huella, después de reclasificar 48 predicciones: 24 del 27-ago, 12 nuevas
    de este día y 12 reutilizadas. Las 48 dieron la misma clase, con una
    diferencia máxima de 1e-6.
- **`clasificar.py --reanudar` adoptaba lo que otro modelo dejó a medias.**
  Ahora la lista de pendientes queda atada al modelo, y los intermedios se
  borran al unir.
- **Dos checkpoints «run22» caían en la misma carpeta del flujo.** Ahora solo
  el de omisión se abrevia, y una carpeta de otro modelo detiene el flujo.
- **En Linux, cancelar no alcanzaba a `clasificar.py`**, que nacía en otra
  sesión. Ahora el nieto queda en el grupo del paso.
- **La reserva por oración dejaba pasar 16 pares del conjunto ciego**: 8 de sus
  182 oraciones llegan a la corrida 4 cortadas de otra forma. Ahora también se
  aparta por contención, con un mínimo de 40 caracteres, y los reservados por
  oración pasan de 500 a 516.
- **`particionar.py` callaba cuando a test le faltaba una clase entera.**
- **El control léxico del punto 18 aceptaba «?»**, contra la regla fijada antes
  de medir. Corregido; las cifras están en la tabla de arriba.
- **Lo demás:**
  - el CLI del paso 0 y el tablero ya abren la misma base cuando hay
    `GRN_DATOS`;
  - el tablero rechaza un `Host` que no sea el suyo (DNS rebinding);
  - en Windows, el reemplazo atómico aguanta a un lector unos segundos;
  - el paso evaluar declara sus referencias y vocabularios, y cada paso declara
    todo su código;
  - un evaluador opcional que falló se reintenta;
  - la guía del servidor ya no publica el host ni la cuenta, y da las cifras
    que hay que ver en cada paso.

**Una segunda pasada revisó los arreglos.** Fueron dos revisiones de código
independientes y una de documentación, cada una con su verificador. Se
confirmaron 16, ninguno rechazado, más 4 que aportó solo la segunda revisión
de código. Todos quedaron corregidos:
- **El chequeo de `Host` exigía el puerto del servidor.** Un túnel SSH a otro
  puerto local recibía 403. Ahora se revisa solo el nombre, que es lo que
  delata al DNS rebinding.
- **Pasos con código o recursos sin declarar.** La sintaxis no declaraba el
  código que comparte con los pares (la elección de ocurrencias, el léxico).
  Los pares no declaraban el marcado ni los locus por operón, y la evaluación
  tampoco declaraba los suyos.
- **La red y los evaluadores de etapa2 unían predicciones viejas con un
  `pares.jsonl` nuevo** si se pedían pasos sueltos sin BioBERT. Ahora el flujo
  lo impide antes de esos pasos.
- **Cifras viejas a la vista.** Si fallaban la capa o la evaluación, sus
  salidas anteriores quedaban a la vista y el tablero las pintaba. Ahora se
  borran antes de correr.
- **El meta del 27-ago tampoco traía la huella de su `pares.jsonl`.** Se le
  selló, después de comprobar sus 63 791 pares uno por uno.
- **Detalles menores:**
  - `particionar.py` no avisaba la clase vacía de `fold_0` en validación
    cruzada;
  - `--salida` con `~` no se expandía antes de la guarda del repositorio;
  - un `--base` que no es `.xlsx` imprimía su ruta;
  - el intérprete de spaCy pedido se cambiaba en silencio;
  - en Linux, matar al nieto que no encabeza su grupo tardaba 15 s;
  - dos documentos nombraban todavía la cuenta del servidor;
  - faltaban pruebas para el plan real del flujo y el `_rel` del CLI.

### Al cerrar

Suites:
- raíz: 859 OK (7 omitidas) con los dos Pythons;
- `etapa2`: 528 OK con el `.venv`, y con el del sistema (3 omitidas);
- `test_sintaxis` con el `.venv-nlp`: 40 OK.

Se commiteó en la rama `flujo-biobert` y se subió, para clonarla en el
servidor del asesor.

Pendiente:
- **Decisión 3** con el asesor: ¿ODB, BioCyc o PGD en la base curada?
- En el servidor:
  1. el reconocimiento (`nvidia-smi`, ambientes, ruta del `.xlsx`);
  2. la construcción y la partición por PMID;
  3. `barrido.py --solo 22`.
- **Elegir la regla de signo de la v5 (punto 18):** el control léxico o la
  sintaxis.
- La alineación de menciones de la v2 de sintaxis.
- El DDL de `validacion_interacciones`, `particion` y la tabla de sintaxis:
  todavía no está escrito. Se escribe y se confirma antes de aplicarlo.

---

## 28 de septiembre de 2026 — lo crítico del paso 1: dependencias, idempotencia y huellas

Se cerraron los puntos 3, 4 y 5 de la tabla «Crítico» del PLAN. El punto 1
resultó ya resuelto en código.

- **Punto 3, `pyproject.toml`.** Declara los extras `[bronce]` (openpyxl,
  PyMuPDF) y `[operones]` (openpyxl). El núcleo sigue sin dependencias. Una
  instalación en seco sin red, sin resolver dependencias, lo valida. Pide
  setuptools 64 o más, la primera con el `pip install -e` de PEP 660. PyMuPDF
  está aprobado pero no instalado en ningún entorno, porque el bronce no
  procesa PDF; sin red, `.[bronce]` no se instala hasta que haya de dónde
  bajarlo.
- **Punto 4, CLAUDE.md.** Decía que toda corrida «procesa solo las unidades
  sin resultado», y el bronce no lo hace. Es idempotente por corrida: si hay
  una corrida `ok` con el mismo método, versión y corpus no hace nada, y si
  no, reprocesa todo. Ahora lo dice así, y la regla por unidad queda como meta
  (punto 21).
- **Punto 5, huellas en `parametros`.** Cada corrida nueva guarda la huella de
  los siete recursos que lee la identificación:
  - `genes_pao1.tsv` y `operones_pao1.tsv`;
  - los cuatro vocabularios;
  - `secciones.tsv`.

  También guarda las clases de sección que quedan fuera y cuántas etiquetas
  caen en ellas (61); cuáles son lo fija la huella de `secciones.tsv`. La
  huella normaliza CRLF a LF (`procedencia.huella_texto`), para que un
  checkout viejo de Windows no parezca otra versión.
- **El aviso.** Si hay una corrida `ok` y los recursos cambiaron sin subir
  `VERSION`, `exportar` lo dice. Con la corrida 4, que es anterior al sellado,
  dice que no registró huellas y que no se puede saber.
- **Punto 1, la guarda.** Ya protegía la base curada y su carpeta, sin
  distinguir mayúsculas y entrando en subcarpetas. Para comandos rige la
  regla de CLAUDE.md.

**Lo que encontraron tres revisiones adversariales del cambio**, y ya está
corregido. Los dos primeros defectos venían de antes, pero el aviso nuevo los
volvía peligrosos, porque recomienda justo `--rehacer`:

- **`--rehacer` borraba la corrida anterior antes de identificar.** Si la
  nueva se cortaba, la vieja quedaba `ok` y vacía, y el siguiente `exportar`
  la daba por hecha. Ahora se borra solo cuando la nueva termina bien, y queda
  marcada `'rehecha'`, así que `exportar --corrida N` ya no la vuelca vacía.
- **Terminar bien no bastaba.** `identificar` atrapa el error de cada
  documento y sigue, así que una corrida con todos sus documentos en error
  también cierra `ok`, y `--rehacer` cambiaba una corrida completa por una
  vacía. Ahora, si algún documento falló, la anterior se conserva entera y
  `exportar` lo avisa; la nueva es la vigente, como cualquier corrida. La
  primera `--rehacer` que termina limpia borra todas las anteriores del mismo
  método, versión y corpus, no solo la inmediata: con un documento que falla
  siempre, cada intento sumaba una copia entera del corpus que nada volvía a
  ver.
- **Con `--corpus ""` (todos los documentos), cualquier corrida contaba como
  hecha.** `corrida_previa` omitía el filtro de corpus cuando era `None`, y
  `--rehacer` podía borrar la de otro corpus. El `exportar` sin flag usa
  `v0-agosto` y no estaba afectado. Ahora compara con `IS`, y «todos los
  documentos» es un corpus más.
- El resumen mostraba dos huellas distintas del mismo `operones_pao1.tsv` en
  un checkout con CRLF. Ahora las dos filas usan `huella_texto`.
- `setuptools>=61` admitía versiones sin el `pip install -e` de PEP 660.
- El comodín `recursos/*.tsv` de `pyproject.toml` habría metido
  `operones_base.tsv`, con datos de BioCyc, en cualquier wheel construido
  donde existe. Ahora se excluye por nombre.

Las pruebas nuevas están en `grn_bronce/test_corridas.py`. Con el código
anterior fallan nueve de las diez; la décima es una guarda del caso simétrico,
que ya funcionaba porque el `corpus_id = ?` viejo nunca empataba con NULL.
Además se comprobó con tres mutantes: si se quita la guarda de documentos
fallidos, si el borrado se mueve antes del volcado, o si solo se borra la
inmediata anterior, falla al menos una.

Queda un hueco anterior, sin tocar: `pares --corrida N` y `operones --corrida
N` no miran si la corrida existe ni su estatus. Con un id que no existe, o con
una corrida rehecha, escriben un CSV vacío sin avisar de la causa: `pares` da
el resumen en ceros y `operones` lo atribuye a una corrida de la versión 1. Y
`--corrida 0` cae en la última corrida `ok`, porque leen `args.corrida or` en
vez de `is not None`, como ya hace `exportar`.

**Pendiente, sin tocar: dos fallas de `etapa2` que no son de esta ronda**
(puntos 36 y 37 del PLAN). `etapa2` no tiene cambios; las dos se reproducen en
una copia limpia de HEAD.

- **Punto 36. Con torch importable, dos pruebas de `test_clasificar` fallan.**
  Son `test_el_orden_de_las_etiquetas_se_imprime_antes_de_correr` y
  `test_reanudar_adopta_una_salida_ya_completa`, de `PruebasMainSinTorch`,
  con `ValueError: Couldn't instantiate the backend tokenizer`. Ocurre en el
  `.venv` (torch 2.13 CPU, transformers 5.16.1).
  - Las dos esperan que `main()` muera en `import torch` y solo aceptan
    `ImportError` o `SystemExit`. Donde torch sí se importa, `main()` sigue
    hasta `cargar_modelo` con el checkpoint falso de la prueba: un
    `config.json` sin `model_type`, un `tokenizer_config.json` sin
    `tokenizer_class` y pesos vacíos.
  - Transformers 5 cae entonces a un tokenizador genérico que no lee
    `vocab.txt`. Con cualquier versión fallaría, a más tardar al cargar los
    pesos vacíos: no es una regresión de versión. Las pruebas nunca pudieron
    pasar donde torch se importa, y fallan desde que existe el `.venv`
    (27-ago); la bitácora del 11-sep ya las llamaba «los 2 errores de
    siempre».
  - Con el Python del sistema pasan porque ahí torch está roto: es la
    instalación que murió por `WinError 206` el 27-ago
    (`migracion-maquina.md`), sin `torchgen` y sin metadatos (`pip list`
    dice `torch None`).
  - **No afecta la clasificación real.** Un checkpoint guardado con
    `save_pretrained` trae `model_type`, y `modelo_limpio_run22`, el que se
    reentrenó en Colab sobre la partición limpia, carga con esas mismas
    versiones (`migracion-maquina.md`).
  - Arreglo recomendado, de prueba y por lo tanto permitido en `etapa2`
    congelada: envolver `C.main()` de `correr()` en
    `mock.patch.dict(sys.modules, {"torch": None, "transformers": None})`.
    Se probó en una copia: las 95 pruebas del módulo pasan con los dos
    Pythons. Saltarlas con `skipIf` las perdería justo donde torch existe.
- **Punto 37. En un clon limpio, `test_extraer_pares` falla.** Lee los
  `entity_marked_*.jsonl` del asesor en `etapa2/para_colab/`, que está en
  `.gitignore`, y no se salta si faltan: 1 error de `setUpClass` (sus cinco
  pruebas no corren, y `etapa2` cuenta 519 en vez de 524), 2 errores y 1
  falla, con cualquier Python.
- **Las guías de máquina dicen lo contrario.** `traspaso-maquina-nueva.md`
  instala torch y transformers, pone los `.jsonl` solo en la raíz (donde los
  lee `particionar.py`, no donde los busca la prueba) y pide parar si una
  prueba falla; `migracion-maquina.md` dice que si alguna falla «el
  problema es de la copia». Hoy las dos frenarían una máquina sana. Ahora
  llevan una nota que apunta a estos dos puntos.

Suites al cerrar: raíz, 633 OK (1 omitida) con los dos Pythons; `etapa2`, 524
OK (3 omitidas) con el del sistema y 2 errores, los del punto 36, con el del
`.venv`.

Todos los pendientes del proyecto quedaron juntos, con su fuente y comprobados
contra el código, en [`pendientes.md`](pendientes.md): 95 en nueve secciones.

Del bloque crítico quedan el punto 2, la nomenclatura de las dos referencias
en los documentos, y los puntos 36 y 37 de `etapa2`, descritos arriba.

Siguiente: la versión 5 del bronce, con el disparador dominante (punto 18) y
la bandera de autorregulación (punto 16), en una sola corrida nueva.

---

## 27 de septiembre de 2026 (noche) — el bronce dice qué operones tiene cada oración

Se pidió integrar la base de operones al pipeline para ver qué operones tiene
cada oración. **Antes se midió meterla al detector del paso 1, y no sirve**:
- sumar los operones de literatura resuelve 1 de los 103 faltantes y agrega
  208 menciones casi todas falsas;
- sumar todo lo que tiene nombre se come 343 menciones de genes y proteínas;
- reemplazar el catálogo pierde hasta 4 554 menciones.

La tabla completa está en `decisiones.md`, «La base de operones anota el
bronce, no lo detecta».

Lo que se hizo es **anotar sin tocar la detección**. Las candidatas ganan
`hay_operon` y `operones_en_oracion`: los operones nombrados más aquellos a
los que pertenecen sus genes, según `grn_bronce/recursos/operones_base.tsv`.
Ese recurso nuevo lo escribe `python -m grn_operones.cli catalogo --paso1`.
**No va a git**, decidido el 28-sep: lleva unidades de BioCyc, cuya licencia
restringe redistribuir los datos, y el repositorio es público. Cada máquina lo
genera, y el resumen del bronce guarda su huella.

`python -m grn_bronce.cli exportar --corrida 4` reexporta la corrida 4 **sin
volver a identificar**:

| | corrida 4 (17-sep) | reexportación (27-sep) |
|---|---|---|
| candidatas | 29 659 | 29 659 |
| 28 columnas originales | — | idénticas en todas las filas |
| menciones / de operón | 495 382 / 7 136 | igual |
| normalización a locus tag | 95.1 % | 95.1 % |
| candidatas con algún operón | 3 603 (nombrado) | **23 445** (nombrado o por pertenencia) |

La fila de la corrida 4 no cambió y no se creó corrida. `VERSION` no sube,
porque ninguna fila de la base cambió. El resumen guarda la huella de
`operones_base.tsv` (`f399bd89da7d558d`). Las 12 filas que solo existen al
identificar dicen «n/d»; la duración sale de las fechas de la corrida.

Los archivos del bronce ahora llevan la corrida en el nombre
(`bronce_identificacion_corrida4_20260927_*`). Así se perdió la corrida 3: dos
volcados del mismo día se pisaron.

`grn_operones` entra a la guarda de contaminación (`VIGILADOS`), como pide su
regla para todo paquete que produce filas del pipeline.

Documentación nueva: **`docs/catalogo-operones.md`**, que cuenta cómo se hizo
el catálogo fuente por fuente (pseudomonas.com a detalle), qué se tomó y qué
no, el modelo y el diccionario de datos.

Al escribirla salieron textos que había que corregir:
- «BioCyc no nombra» era falso: 94 TUs traen `common-name` y el parser no lo
  toma (queda pendiente);
- ODB son 9 479 filas de datos, no 9 480;
- el archivo de CDBProm se bajó del sitio del IIMAS, no lo entregó el asesor.

**Pendientes:**
1. Decisión 3: la pertenencia no se usa como rasgo del paso 2 evaluado contra
   la base curada hasta saber si esta usó ODB o BioCyc.
2. Tomar el `common-name` de BioCyc.
3. El plan de scispaCy se analizó y no se implementa: tiene seis bloqueantes.
   Entre ellos, métricas imposibles, un DDL que rompe `borrar_corrida`, y que
   scispaCy 0.5.4 no instala en Python 3.12. El análisis quedó en la
   conversación del 27-sep.

---

## 27 de septiembre de 2026 (tarde) — el catálogo maestro de operones

Con las cuatro fuentes dentro, se pidió un solo catálogo maestro. Se decidió
que fuera **un archivo de referencia** para el asesor y el laboratorio, **sin
tocar el paso 1**: `operones_pao1.tsv` sigue siendo el catálogo del bronce y
las métricas no se mueven.

`python -m grn_operones.cli catalogo` escribe en `salidas/`:
- `operones_<día>_catalogo.csv`;
- `operones_<día>_catalogo_fuentes.csv`;
- `operones_<día>_catalogo_leame.txt`;
- `operones_<día>_catalogo.xlsx`, con las hojas Catálogo, Fuentes y Léame.

Cada operón curado trae:
- sus genes en orden de transcripción;
- la evidencia de cada fuente;
- el ID y el nombre en ODB, BioCyc, PGD-DOOR y PGD-PseudoCAP;
- el promotor de CDBProm, con el gen y el score;
- si también está en el catálogo del paso 1.

**CDBProm va en columnas propias y no cuenta como fuente**, decidido hoy:
marca operones pero no los crea ni los confirma. openpyxl queda aprobado en
`grn_operones/`, solo para el `.xlsx` (CLAUDE.md).

| | |
|---|---|
| operones en el catálogo | 4 250 (1 576 de más de un gen) |
| conocidos / curados / predichos | 145 / 3 / 4 102 (96.5 % predicción) |
| sin nombre (solo BioCyc) | 2 992 |
| con solo el nombre sintético de DOOR | 1 131 |
| con promotor CDBProm | 1 574 |
| iguales en genes a una fila de `operones_pao1.tsv` | 325 de 3 030 |

**Hallazgo para la decisión 7 (punto 34).** Los mayores de los 103 operones
del corpus que faltan en el catálogo del paso 1 no son operones. exoSTY
(PA3841, PA0044, PA2191), rsmZY, phzMS, lasRI y cyaAB son genes separados en
el genoma que el texto abrevia juntos. De los 103, solo 3 tienen su conjunto
exacto en la base curada. Completar el catálogo con ellos metería uniones que
no se cotranscriben.

`MOTIVOS` ganó texto para las seis marcas que salían como código crudo
(`comp_con_cita`, `pendiente_revision`…). Eso también cambia la prosa de la
columna `motivo` en `operones_<día>_conflictos.csv`.

**Pendientes:**

1. **Preguntar al asesor la decisión 3: ¿`GRN_experimental` usó ODB o
   BioCyc?** Si sí, esas fuentes no pueden alimentar el paso 1 sin una
   guarda de contaminación. El catálogo como referencia no se ve afectado.
2. CLAUDE.md dice que las dependencias se declaran en `pyproject.toml`, y
   ese archivo no existe.

---

## 27 de septiembre de 2026 — entran los operones de PGD, y dos correcciones

El asesor pidió los operones de PAO1 tal como los muestra pseudomonas.com
(`feature/show/?id=109783&view=operons`).

**Del sitio no se pueden sacar.** Todo el host está detrás de un desafío
administrado de Cloudflare, incluidos `/downloads/` y `robots.txt`; su
`robots.txt` prohíbe la recolección automatizada sin permiso escrito; y no
existe un archivo bulk de operones, solo la vista HTML de cada gen. El detalle
está en `hallazgos.md`, tercera medición.

**Lo que sí entró.** La misma tabla que alimenta esa vista: la exportación
que el curador de PGD entregó al laboratorio Greene (Lee et al. 2023),
publicada con licencia BSD-3 en GitHub y fijada a un commit (`URL_PGD`).
`extraer --fuente pgd` la baja con una sola petición. Mientras la foto vigente
sirva (tiene filas y su crudo sigue en disco con su huella), no vuelve a
pedirla ni la cambia por otra: una tabla más nueva que entre por `--archivo`
o `--url` no se revierte a la de 2021 sin que alguien lo pida. La fila `metG-PA3483` coincide con la captura de la página campo
por campo.

**Corrección 1: el primer gen de cada operón.** `curar` marcaba
`promotor_cdbprom` sobre `locus_tags[0]`, pero BioCyc lista los genes en orden
descendente en las dos hebras y ODB en orden ascendente. En el silver del
25-sep, `locus_tags[0]` no era el primer gen transcrito en 515 de 1 082
operones multigénicos con hebra conocida. Ahora el primer gen lo decide la
hebra (`curar.primer_gen`). Con las mismas claves que el 25-sep, los operones
con promotor pasan de **1 350 a 1 390**: se ganan 139 y se pierden 99, entre
ellos PA0001–PA0004. **La cifra de 1 350 presentada en la reunión del 25-sep
era incorrecta.**

**Corrección 2: PGD y BioCyc son fuentes distintas.** PGD predice con DOOR
(Winsor 2011), no con Pathway Tools. `FUENTES_NO_INDEPENDIENTES` se eliminó, y
`n_fuentes` cuenta fuentes distintas. El guion del 25-sep («PGD y BioCyc
comparten el motor de Pathway Tools») decía algo falso.

| | 25-sep | paso 0 (primer gen) | con PGD |
|---|---|---|---|
| bronce | 5 823 | 5 823 | 7 113 (pgd 1 290) |
| unidades en silver | 3 742 | 3 742 | 4 250 (508 solo de PGD) |
| conocido / curado / predicho | 63 / 5 / 3 674 | igual | 145 / 3 / 4 102 |
| con dos o más fuentes | 17 | 17 | 738 (717 biocyc+pgd) |
| alternativas | 126 | 126 | 1 072 |
| con promotor CDBProm | 1 350 | 1 390 | 1 574 |
| no adyacentes | 39 | 39 | 55 |
| para revisar | 89 | 89 | 117 |

Qué explica los saltos:

- **Alternativas.** 946 de las 1 072 son nuevas. 942 son unidades solo de
  BioCyc (662 de un gen); 914 de ellas quedan dentro de un operón de PGD (902
  de DOOR), y 101 ya eran alternativas el 25-sep.
- **Curados.** Dos (PA0287 y PA0287|PA0288) suben a conocido por el PMID de
  PseudoCAP.
- **No adyacentes.** De los 16 nuevos:
  - 10 son clusters `PA####.N` (`PA4277.3|PA4277.2|PA4277.1`), porque
    `es_adyacente` ignora el sufijo y los ve con paso 0;
  - 4 tienen un locus que falta en `genes_pao1.tsv`;
  - 2 saltan un gen porque PGD lo deja fuera: `serC-pheA-hisC2-cmk` (DOOR,
    sin el pseudogén PA3164) y `dadAX` (PseudoCAP, sin PA5303).
- **Locus sin resolver.** Dieciséis locus de PGD no están en `genes_pao1.tsv`
  (PA0632, PA0822, PA2245…); la cobertura de mapeo de PGD es 99.6 %.

`exportar` produce además `operones_<día>_pgd.csv`: la vista de la página para
los 1 290 operones, 3 808 filas, una por gen. La descripción y el tipo son de
RefSeq, porque la tabla de PGD no los trae.

**Decisiones pendientes:**

1. Contar la literatura por PMID único. ODB, BioCyc y PseudoCAP pueden citar
   el mismo artículo, y hoy cuentan como fuentes distintas.
2. Pedir a PGD (pseudocap-mail@sfu.ca) la tabla del release 22.1, que es de
   2023, con permiso escrito. La que entró es de 2021.
3. `es_adyacente` con sufijo `.N`: hoy marca como no adyacentes clusters de
   ncRNA que sí lo son.
4. Riesgo conocido: `extraer --archivo` con una página de desafío guardada
   cerraría la extracción como completa con 0 filas y dejaría a PGD sin
   operones hasta el siguiente `extraer --fuente pgd`, que al ver una foto
   sin filas la rehace.

---

## 25 de septiembre de 2026 (mañana) — entra CDBProm por archivo local

El volcado real de CDBProm
(`Pseudomonas_aeruginosa_GCF_000006765.1_ASM676v1_upstream.txt`, bajado del
sitio del IIMAS el 18-sep) llevaba una semana en Descargas sin ingerirse,
mientras el guion de la reunión decía que lo tenía el asesor. Se corrió
`extraer --fuente cdbprom --archivo`, `curar` y `exportar`.

| | antes (24-sep) | después (25-sep) |
|---|---|---|
| descargas crudas | 5 | 6 |
| filas en bronze | 3 873 | 5 823 (cdbprom 1 950) |
| unidades de transcripción (silver) | 3 742 | 3 742 |
| con `promotor_cdbprom` | — | 1 350 |
| para revisar | 89 | 89 |

Del archivo: 1 972 líneas de datos, 1 950 aceptadas (una por locus tag, todas
en `genes_pao1.tsv`); 22 descartadas por sufijo de letra (`PA0103a`…
`PA5440a`), que la regex propuesta en la decisión 1 aceptaría: la regex vive
también en `grn_operones/fuentes.py:72`, un quinto sitio. Cadena D/R aunque el
encabezado diga F/R; rango de 80 pb y secuencia de 60 nt; ningún score bajo
0,5. Silver no cambió de tamaño: CDBProm marca, no crea.

**Decisión pendiente:** la clave de silver son los genes, así que dos unidades
con los mismos genes y distinto inicio colapsan y el promotor no dice a cuál
pertenece (`curar.py`, «limitación conocida»). Si el asesor quiere
distinguirlas, el inicio de transcripción entra en la clave. Queda como
decisión 4 en `docs/reunion-asesor-25sep.md`.

Materiales de la reunión en `salidas/reunion_25sep/` (figuras, presentación,
formulario de estudio y notas); la presentación y el formulario también como
artefactos en claude.ai.

---

## 17 de septiembre de 2026 (noche) — `virulence` se parte en tres, corrida 4

`virulence` juntaba cosas que se comportan distinto y medirla entera escondía
la diferencia. De las 1 417 candidatas que la activaban, el 53.5 % lo hacía
sólo por cuatro términos y el 46.5 % por algo concreto. Queda partida en tres,
que es donde estaba el corte:

| categoría | menciones | candidatas | sólo esa categoría |
|---|---|---|---|
| `virulence_molecule` | 5 453 | 1 005 | 698 |
| `virulence_general` | 2 547 | 291 | 174 |
| `virulence_phenotype` | 1 289 | 113 | 69 |

`acute infection` y `chronic infection` salieron a `infection_type`: son
escenario clínico, no mecanismo. Las tres juntas dan 1 352 candidatas, contra
las 1 417 de antes; los 65 que faltan son justo ésos.

**`virulence_general` queda marcada como señal débil en `PROCEDENCIA.md`.** Sus
cuatro términos son cómo el artículo resume, no lo que mide, y 174 candidatas
se activan sólo por ellos. Sirve para decir que la oración habla de virulencia;
no sirve como atributo de nodo, porque que una oración diga "pathogenicity" no
dice nada del gen que nombra.

### `infection_type`: se amplió, se midió, y se para ahí

Se añadieron 36 términos de tipo y sitio de infección, todos contados contra el
corpus antes de entrar. Tres candidatos se descartaron por no aparecer nunca
(`eye infection`, `catheter-associated infection`,
`community-acquired infection`), y se dejaron fuera `wound healing`,
`gut colonization` e `intestinal colonization`, que aparecen pero son procesos
y no tipos de infección.

**Resultado: 216 candidatas de 29 659, el 0.73 %.** Triplica la cobertura —eran
68— y aun así no llega al 1 % acordado, así que queda documentado como señal
débil y no se le da más trabajo.

Lo que explica la cifra, y es lo aprovechable: la categoría tiene **4 668
menciones (el 9.1 % de las de función) y sólo 216 candidatas**. `cystic
fibrosis` y compañía viven en el resumen y la introducción, donde se describe
el contexto clínico, y esas oraciones casi nunca traen dos genes distintos.
**El tipo de infección se enuncia donde no hay relación que extraer.** Si el
eje agudo-crónico hace falta, el sitio es una condición a nivel de documento en
el paso 2, no una categoría del bronce.

### Corrida 4

Menciones de función 47 123 → 51 160, ninguna sin categoría. Candidatas con
alguna función 6 554 → **6 665 (22.5 %)**; el alza son los términos de
infección nuevos. Las categorías no son comparables con la corrida 3 por
nombre: la misma mención cambia de etiqueta sin que cambie el texto, y por eso
la versión del método sube a 4.

### Decisión de cierre: las bombas de expulsión no entran como función

`MexAB-OprM` y las demás familias **se quedan como operón y como genes**, y no
se les da categoría de función. `efflux` —6 términos, 1 126 menciones— ya cubre
el concepto.

La razón es la misma que sacó a `regulation`: `mexAB-oprM` ya existe hoy en dos
capas, como operón del catálogo (PA0425-PA0427, 550 menciones) y como genes
sueltos. Añadirlo como función haría que **la misma mención produjera tres
filas en tres ejes distintos**, que es exactamente el solapamiento que se acaba
de deshacer. Un vocabulario que repite lo que otro ya dice no aporta señal: la
infla.

Quedan por medir **anaerobiosis y respiración microaerobia** y **metabolismo de
fosfato**. Antes de añadirlos se les aplica la regla de `PROCEDENCIA.md`:
menciones, candidatas y reparto por sección. Si se comportan como
`infection_type`, no entran.

### Deuda que sigue abierta al cerrar la semana

- Los acentos de `cli.py`, `exportar.py` y `PROCEDENCIA.md`, que hay que
  normalizar de una pasada y no a medias.
- El mapeo PA14 → PAO1 y, sólo después, el tokenizador (punto 35).
- Los 103 operones que le faltan al catálogo (punto 34).

---

## 17 de septiembre de 2026 (tarde) — `regulation` sale de las funciones, corrida 3

`regulation` era la categoría más grande de `funciones_semilla.csv` y la que
menos información propia aportaba. Los datos de la corrida 2 la cerraron: de
las 3 172 candidatas que la activaban **el 72 % no activaba ninguna otra
función**, el 87.8 % de sus menciones caía en oraciones que ya traían un
disparador, y **siete de sus términos estaban literalmente en
`disparadores.csv`** (4 460 menciones, el 31.1 %).

No se borró: se movió a `grn_bronce/recursos/contexto_regulatorio.csv`, con las
mismas dos columnas. La señal sirve, pero en otro eje — dice que la oración
**habla de regulación**, no de qué proceso biológico habla — y ese eje es
insumo del `tipo_relacion` del paso 2. Sus menciones se guardan con
`menciones.tipo = 'contexto_regulatorio'` y salen en su propia columna,
separadas de `funciones_biologicas`.

### Dos defectos silenciosos del emparejamiento, arreglados

Silenciosos porque la mención salía igual, sólo que sin categoría, o
directamente no salía: ninguno aparecía en los conteos.

**Mayúsculas.** La categoría se resolvía probando la superficie en minúsculas
y, si fallaba, la superficie cruda. Los 32 términos del catálogo que llevan
mayúscula (`exotoxin A`, `c-di-GMP`, `sRNA`, `type III secretion`, `lipid A`…)
sólo resolvían cuando el corpus usaba exactamente su capitalización:
`Exotoxin A` con E mayúscula salía con categoría vacía. **Recupera las 329
menciones**, 322 de función y 7 de contexto, y no queda ninguna sin categoría.

**Guiones.** `two component system` no emparejaba con `two-component system`.
**Aporta 2 243 menciones nuevas**: 1 339 de función y 904 de contexto.

Los dos se arreglan con la misma clave: minúsculas y `[-\s]+` colapsado a un
espacio, aplicada **a los dos lados**. Normalizar uno solo era el defecto.

De limpieza: ocho filas de `evidencia_experimental.csv` eran pares
guion/espacio del mismo término (`gel shift` y `gel-shift`, `rt-pcr` y
`rt pcr`…), escritas a mano justo porque el emparejamiento era literal. Se
quitaron; sus dos variantes tenían la misma `tecnica`.

### El punto 3 salió distinto de lo previsto, y es la corrección que importa

La lista de n-gramas del análisis anterior **sobreestimó los huecos**. El
filtro excluía un n-grama si era subcadena de un término más largo del
catálogo, pero no si lo *contenía*. Medido contra el corpus, de los términos
que se iban a trasladar:

| término | oraciones | ya detectadas |
|---|---|---|
| `mobility shift assay` | 55 | **55** (por `mobility shift`) |
| `mobility shift assays` | 51 | **51** |
| `shift assay` | 63 | 62 |
| `lacz transcriptional fusion` | 23 | **23** (por `lacz fusion`) |
| `directly binds` | 64 | **64** (por `binds`) |
| `western blot` | 119 | 50 |

Sólo **`western blot` era un hueco real** — `northern blot` estaba en el
catálogo y `western blot` no —, y añadirlo da evidencia a 69 oraciones que no
la tenían. Los demás se habrían duplicado, que es justo lo que el encargo
prohibía. `directly binds` sí se añadió pese a estar cubierto por `binds`: no
es la misma cadena sino una más específica, y la regla de coincidencia más
larga hace que 64 menciones registren el adverbio, que es la señal de unión
directa que pide el punto 6 del plan.

### Resultado, corrida 3

| | corrida 2 | corrida 3 |
|---|---|---|
| menciones de función | 60 134 | **47 123** |
| … sin categoría | 329 | **0** |
| contexto regulatorio | — | **15 268** |
| candidatas con alguna función | 8 652 (29.2 %) | **6 554 (22.1 %)** |
| candidatas con contexto regulatorio | — | 3 291 (11.1 %) |
| menciones de evidencia | 45 274 | 46 107 |

La caída de candidatas con función es la salida de `regulation`, no una
pérdida: **8 895 candidatas activan función o contexto**, contra 8 652 antes.
950 activan las dos. El neto es +243 por el arreglo de guiones.

### `pa14 pa14 pa14` no era un artefacto de tabla

Era un artefacto de **tokenización**, y tapaba un hallazgo mejor. Las 20
apariciones salen de locus tags de la cepa **PA14** (`PA14_23420`,
`PA14_59010`): el tokenizador parte por el guion bajo, se queda con `pa14` y
tira el número, así que tres locus tags seguidos en una enumeración se leen
como el mismo token tres veces. Siete oraciones candidatas en cinco documentos
(18927620, 24386415, 32459613, 33106346, 33995291).

**El defecto sigue ocurriendo, y hay que decir exactamente dónde.** El
tokenizador del análisis de n-gramas era de un script de un solo uso y no está
versionado, pero el del pipeline hace lo mismo: `etapa2/lexico.py::_TOKEN` es
`[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*`, que **no incluye el guion bajo**, así
que `PA14_23420` se parte igual en `PA14` y un `23420` que ya no empieza por
letra y no llega a token.

Lo que cambia es la consecuencia, y por eso no es urgente: **`PA14` no resuelve
a ninguna entrada del diccionario**, así que el pipeline no emite ninguna
mención. Comprobado: cero menciones con `texto = 'PA14'` en las corridas 2 y 3.
No fabrica falsos positivos; pierde en silencio. Las 195 menciones cuyo texto
empieza por `PA14` son locus tags PAO1 legítimos del rango `PA14xx`, otra cosa.

Lo que hay debajo sí importa: **377 locus tags `PA14_#####` distintos, 837
menciones en 83 documentos, y `genes_pao1.tsv` no reconoce ninguno.** El
diccionario es de PAO1 y esa es otra nomenclatura. Arreglar el tokenizador sin
añadir antes el mapeo PA14 → PAO1 no serviría de nada: produciría tokens
`PA14_23420` que el diccionario tampoco sabría resolver. Queda como punto 35
del plan, ligado al 17.

### Pendiente

No se añadió ningún término nuevo al vocabulario más allá de `western blot` y
`directly binds`: primero limpiar, luego ampliar. Los candidatos del análisis
de n-gramas siguen sin entrar.

---

## 17 de septiembre de 2026 — soporte de operones en el bronce, corrida 2

El bronce guarda ahora **las dos capas del operón**: la mención tal como el
artículo la escribió, y su expansión a los locus tag que contiene. El texto
dice `mexEF-oprN` y el grafo necesita PA2493, PA2494 y PA2495; ninguna de las
dos sustituye a la otra, así que van en columnas separadas y no mezcladas.

### Qué se corrió

`python -m grn_bronce.cli exportar --corpus v0-agosto`, que abrió la **corrida
2** (`baseline-deterministico` v2). La versión sube de 1 a 2 porque una fila
del bronce v1 y una de la v2 dicen cosas distintas del mismo texto. **La
corrida 1 se conserva intacta**: no se usó `--rehacer`, así que las dos están
en la base y se pueden comparar, y la muestra de 50 de
`etapa2/evaluacion/muestrear_candidatas.py` sigue anclada a la corrida 1.

Duración: 1 min 32 s sobre 2 361 documentos.

### Resultado

| cifra | valor |
|---|---|
| menciones de operón | **7 136** |
| operones distintos en el corpus | **363** |
| de ellos, en `operones_pao1.tsv` | 260 (6 689 menciones) |
| **fuera del catálogo** | **103** (447 menciones, 6.3 %) |
| oraciones candidatas con al menos un operón | **3 603** de 29 659 (12.1 %) |
| de ellas, con expansión no vacía | 3 390 (las otras 213 nombran un operón que el catálogo no conoce) |
| candidatas cuyo blanco es un operón | 393, sobre 74 operones distintos |

Los 103 que faltan son el entregable para el asesor y salen ordenados por
menciones con `python -m grn_bronce.cli operones --solo-faltantes`. Los de
arriba: `cyaAB` (53), `exoSTY` (53), `rsmZY` (45), `phzMS` (42), `lasRI` (20),
`sodAB` (18), `phzMSH` (16), `rhlABC` (14). Son concatenaciones que
`etapa2/lexico.py` acuña leyendo el texto cuando todos los miembros existen en
el diccionario, y que la tabla derivada por adyacencia no trae. **No expanden a
ningún gen**, y eso es deliberado: la expansión es solo por tabla.

### La corrida 2 es la 1 con otra etiqueta, y está comprobado

Mismas 273 062 unidades, mismas 488 221 menciones, mismas 29 659 candidatas,
mismas 5 833 con blanco. Los tipos se reparten distinto y suman igual: gen
67 591 + proteína 91 812 + operón 7 136 = **166 539**, exactamente el gen
71 865 + proteína 94 674 de la corrida 1.

La cobertura contra el oro **no se movió**: 149/176 = 84.7 % con denominador
honesto y 154/190 = 81.1 % sobre el total, con el mismo reparto de pérdidas
(12 / 8 / 7). Para que siguiera siendo comparable hubo que añadir `'operon'` a
los tres filtros `tipo IN ('gen','proteina')` de
`etapa2/evaluar_cobertura_bronce.py`, ahora en la constante `TIPOS_DE_GEN`.
Sin eso el evaluador habría dejado de ver 7 136 menciones y la cifra habría
bajado sin que el pipeline encontrara una relación menos. Es el modo de fallo
de siempre: el número sale igual de bien presentado y mide otra cosa.

**Diff de los dos CSV, columna por columna:** `genes`, `genes_locus_tag`,
`regulador_candidato`, `blanco_candidato`, `disparador`, `signo_sugerido`,
`score` y `oracion` cambian en **0** de las 29 659 filas.

### La única columna vieja que sí cambió: `proteinas`

Cambia en **1 468 filas** (4.9 %). Un operón capitalizado --`MexAB-OprM`--
empezaba por mayúscula, así que `_es_proteina()` lo mandaba a tipo `proteina` y
aparecía en esa columna; son 2 862 menciones, el 3.0 % de las 94 674 que tenía
la corrida 1. Un operón no es una proteína, así que sale.

**La superficie no se pierde**: sigue en `genes`, está en la nueva columna
`operones` y en la hoja de menciones con `tipo='operon'`. Queda fijado por
`grn_bronce/test_operones.py::test_un_operon_capitalizado_ya_no_cuenta_como_proteina`
para que no vuelva a ser un cambio silencioso.

### Dónde quedó la expansión

**`grn_bronce/operones.py`**, y es la única del proyecto.
`etapa2/evaluar_oro.py::cargar_operones()` y `miembros_de_tabla()` delegan ahí
en vez de repetirla; comprobado que el mapa de 3 030 filas sale idéntico al que
construía antes. Dos expansiones que se separan sin que nadie lo note dejarían
al evaluador y al bronce emparejando distinto.

Expone dos vistas de las mismas filas, no dos reglas: `miembros()` da símbolos
y locus tags juntos en minúsculas, que es lo que el emparejamiento del
evaluador necesita, y `locus_tags()` da solo los `PA####`, que es lo que llena
`genes_expandidos` porque el grafo se arma sobre locus tags.

### Salida

Dos columnas nuevas en `oraciones_candidatas`, **después de `proteinas`** para
no correr de sitio ninguna de las que ya existían: `operones` (la forma del
texto) y `genes_expandidos` (los locus tag del catálogo). Un CSV nuevo
`_operones.csv` y una cuarta hoja `operones` en el `.xlsx`, las dos desde
`db.operones_del_corpus()`. **Una oración sobre un operón de cinco genes sigue
siendo una fila y no cinco.**

De paso, los anchos de columna del `.xlsx` pasaron de letras fijas
(`"A"`, `"C"`, `"J"`...) a nombres de columna. Estaban atados a posiciones de
`COLUMNAS_CANDIDATAS`, así que insertar una columna los habría dejado
adornando la columna equivocada, en silencio.

### Dos defectos que salieron en la revisión y ya están arreglados

**`LIKE 'PA%'` no distinguía mayúsculas.** En SQLite `LIKE` es insensible para
ASCII y nadie activa `PRAGMA case_sensitive_like`, así que el numerador de la
tasa de normalización casaba también con los nombres de operón que empiezan por
`pa` minúscula: `parRS`, `panBC`, `panBCD`, `panCD`, `pabC-mltG`. En el corpus
son **78 menciones de `parRS`** contadas como locus tag sin serlo. Con
`GLOB 'PA*'`, que sí distingue, la tasa pasa de 95.12 % a 95.07 %: **el 95.1 %
publicado no se mueve**. Lo que sí se arregla es una incoherencia interna, que
era el síntoma preocupante: el mismo `id_normalizado='parRS'` era locus tag para
la métrica de la base y no lo era para la columna `genes_locus_tag` del CSV, que
filtra con el `startswith("PA")` de Python. El defecto es anterior a este
cambio.

**Un catálogo vacío pasado a propósito se descartaba en silencio.** `Catalogo`
define `__len__`, así que uno sin filas es *falsy*, y el
`catalogo = catalogo or Catalogo.cargar(...)` del exportador lo sustituía por el
real de 3 030 filas. Quien pidiera exportar sin expansión veía `en_catalogo=si`
y tres locus tag donde pidió nada. Ahora es `is None`.

Las dos correcciones están fijadas con pruebas que se comprobó que fallan contra
el código defectuoso; una prueba de regresión que no atrapa su regresión no
sirve de nada.

### Decisiones pendientes

- **`operones_pao1.tsv` es una predicción por adyacencia, no una lista de
  operones verificados.** Genes contiguos en la misma hebra suelen
  cotranscribirse, pero la regla no mira promotores ni terminadores ni
  transcriptoma. Expandir mete aristas en el grafo, y una expansión falsa mete
  aristas falsas. Anotado en `recursos/PROCEDENCIA.md`; decidir en el paso 3 si
  la expansión entra en la red o se queda como anotación.
- **Los 103 huecos del catálogo esperan criterio del asesor**: añadirlos a la
  tabla a mano, o aceptar que un operón sin expansión es un nodo sin resolver.
  Quedan como punto 34 de `PLAN.md`, con el listado completo en
  `salidas/operones_corrida2_20260917.csv`.
- **`PLAN.md` no traía el punto de operones.** La numeración llegaba a 30 y la
  sección 3.2 listaba los puntos 6 a 9. Resuelto el mismo día: la edición vivía
  fuera del repositorio y no se había aplicado. Ahora están los puntos 31 a 34 y
  la subsección 1.1 con la reunión del 11-sep; las dos subsecciones siguientes
  de la sección 1 se renumeraron a 1.2 y 1.3.

### Deuda: los acentos, y hay que arreglarlos de una vez

`grn_bronce/cli.py`, `grn_bronce/exportar.py` y
`grn_bronce/recursos/PROCEDENCIA.md` **no tienen un solo acento en todo el
archivo**, y eso incumple la regla de `CLAUDE.md`: el texto que lee una persona
--salida de terminal del CLI, encabezados, títulos y documentación-- lleva los
acentos correctos del español, y solo los identificadores van en ASCII.

Al añadir el soporte de operones se escribió sin acentos para no dejar los
archivos a medias, así que la deuda no creció en proporción pero sí en tamaño
absoluto. **La corrección es normalizar cada archivo entero de una pasada, no
acentuar las líneas nuevas**: un archivo con "operón" en una línea y "operon" en
la siguiente es peor que uno consistente, porque quien lo edite después no sabrá
cuál de los dos criterios seguir, y el diff de la normalización real quedará
enterrado entre las líneas ya tocadas.

Lo que hay que respetar al hacerlo: los identificadores **no** se tocan. Las
columnas `operones` y `genes_expandidos`, las claves del JSON, los nombres de
tabla y los `id=` del HTML siguen en ASCII sin acentos, como manda `CLAUDE.md`,
porque cambiarlos rompe el contrato tabular y la base. Lo que cambia es solo el
texto entre comillas que termina en pantalla o en un `.md`.

---

## 11 de septiembre de 2026 — precisión 44.0 %, evaluación versionada y guarda ampliada

Tres cosas en el día: los 50 juicios y la precisión del paso 1, la evaluación
versionada en `etapa2/evaluacion/`, y la guarda de contaminación ampliada, con
un hallazgo de CRLF que habría roto la reproducibilidad del muestreo.

### Los 50 juicios y la precisión del paso 1

**Qué se corrió.** `python etapa2/unir_juicios.py` sobre
`muestra_precision_50.csv` (50 candidatas de la corrida 1,
`baseline-deterministico` v1, semilla 20260904) y `juicio_consolidado.csv`,
llenado a mano el 11-sep sin ver el `signo_sugerido`. Los criterios del juez
están en `etapa2/evaluacion/criterios_juicio.md` (sus números de fila son
líneas del CSV, con el encabezado como línea 1).

**Resultado.** Las 50 filas juzgadas: `si` 22, `no` 24, `dudoso` 4.

| cifra | valor |
|---|---|
| **precisión de relación** | **22 de 50 = 44.0 %**, IC 95 % Wilson [31.2, 57.7] |
| acierto de signo | 1 de 1; sin intervalo, por debajo de 10 |

Los 4 dudosos están en el denominador y fuera del numerador, como manda el
script.

**Cómo se reparten los 24 `no`.** Seis son inversión de dirección: la oración
dice la relación al revés de como el bronce asignó regulador y blanco (líneas
8, 11, 20, 41, 44 y 50 del CSV). En esas seis el par es correcto y solo falla
la orientación. Contando el par sin dirección, la precisión subiría a 28 de 50
= 56.0 %. Es una lectura, no la cifra: el bronce emite pares dirigidos y así se
evalúa. El resto de los `no` son interacción proteína-proteína o co-regulación
sin vínculo, efectos negados en la oración, y casos sin relación.

**Por qué el signo casi no se evalúa.** De las 22 filas con relación, 7 llevan
`?` del juez (la oración no fija el sentido: «MexT-regulated», «under the
control of», pertenencia al regulón) y 14 llevan `signo_sugerido` sin resolver
(`?`, `+;?` o `-;?`). Queda una fila evaluable, y acertó. Cruzando lo sugerido
con lo juzgado en las 22: `+;?`→`+` 4, `-;?`→`-` 2, `+;?`→`-` 1, `+`→`+` 1,
`?`→`+` 6, `?`→`-` 1, `?`→`?` 7. Si el disparador dominante resolviera `+;?`
como `+` y `-;?` como `-`, habría 8 evaluables con 7 aciertos: todavía por
debajo del umbral de 10, y es un supuesto sobre cómo resolvería, no una
medición.

**Cómo leer el 44 %.** Es precisión de la candidata como relación dirigida,
leída solo desde su oración. El paso 1 entrega el *dónde*: una candidata «no»
sigue siendo una oración con dos genes y un disparador, que el paso 2 tiene
que descartar. La cifra dice cuánto ruido le llega al paso 2, no cuánto acierta
el pipeline. Va siempre junto al techo de cobertura (84.7 % contra el oro,
30.2 % contra la base curada con XML).

**Nota del juez.** Dos lecturas discutibles, líneas 14 (`mvfR → pqsA`, `si/+`)
y 27 (`rpoS → dinB` vía inducción del regulón en *E. coli*, `si/+`). Si se
cambiaran a `no`, la precisión sería 20 de 50 = 40.0 %.

### La evaluación, versionada

La muestra, el juicio, los criterios y el script del sorteo se versionaron en
`etapa2/evaluacion/`: antes vivían en `salidas/` (ignorado) y en la raíz (sin
rastrear), y el único número de precisión del paso 1 no estaba en el
repositorio. `muestrear_candidatas.py` es el script del 4 de septiembre,
recuperado de la sesión: población ordenada por id de candidata, sorteo con la
semilla 20260904 y barajado aparte con 20260905. `unir_juicios.py` apunta ahí
por omisión y da la misma cifra. En `PLAN.md`: 2.3 lleva la cifra, los puntos
15 y 29 quedan hechos, el 18 anota que el disparador dominante también
desbloquea la medición de signo, y entra el 30 (inversión de dirección).

**El hallazgo de CRLF.** La primera versión del script reproducía byte a byte
el archivo de `salidas/`, y con eso se dio por buena. Pero `csv` escribe CRLF
por omisión y `.gitattributes` guarda los CSV en LF, así que tras un checkout
limpio el archivo versionado y el regenerado habrían diferido en un byte por
línea: reproducible en esta máquina y en ninguna otra. Ahora escribe LF y
coincide byte a byte con el blob del commit. Es la misma trampa que el 3-sep
hizo fallar la prueba de divergencia del diccionario; la lección es que
«reproduce el archivo» hay que comprobarlo contra lo que git guarda, no contra
la copia local.

### La guarda de contaminación, ampliada

Es el punto 1 de la sección 3.1 del `PLAN.md`, la mitigación del incidente del
10-sep, en dos capas. La regla de usar la herramienta `Grep` y no un comando
quedó en `CLAUDE.md` (Confidencialidad), que es lo que se carga en cada
sesión. Y `test_contaminacion.py` protege también `GRN_experimental` y
`datos/validacion`, ya sin distinguir mayúsculas (`ORO_PSEUDOMONAS` no la
disparaba, aunque su comentario decía que sí) y entrando en subcarpetas
(`etapa2/para_colab/` y `etapa2/evaluacion/` quedaban fuera). La lista blanca
solo vale en el primer nivel del paquete. Dos pruebas nuevas fijan las
variantes que atrapa y el recorrido de subcarpetas.

Se comprobó con tres archivos sonda que nombraban `Datos/Validacion`,
`ORO_PSEUDOMONAS` y `grn_EXPERIMENTAL` desde subcarpetas: la guarda falló con
los tres, y se borraron. Lo que no atrapa (nombre concatenado, ruta por
variable de entorno, `glob`, `pathlib` por partes, archivos que no son `.py`)
está escrito en su docstring: protege contra el descuido, no contra la
evasión, y convertirla en análisis de flujo no vale lo que cuesta.
`settings.json` no se tocó. Suites: `etapa2` 524 pruebas con los 2 errores de
siempre de `test_clasificar`; raíz 412, OK.

---

## 10 de septiembre de 2026 — un `grep` recorrió `datos/validacion/`

**Qué pasó.** Al verificar las secciones 2.1 a 2.3 del `PLAN.md` nuevo con
agentes de solo lectura, uno de ellos buscó el script que sorteó la muestra de
50 con `grep -rn` sobre la raíz del repositorio. El recorrido entró en
`datos/`, incluida `datos/validacion/`. Según su propio reporte, filtró la
salida con `grep -v` y no se mostró nada de esa carpeta. Lo detectó el mismo
agente y lo avisó en su informe.

**El riesgo fue de recorrido, no de lectura de contenido.** El `--include`
limitaba la búsqueda a `.py`, `.md`, `.ipynb`, `.sh` y `.ps1`, así que el
`.xlsx` quedaba fuera del alcance de grep por construcción. Queda escrito para
que más adelante no se lea como una fuga.

**Por qué la regla no lo impidió.** Ninguna de las cuatro defensas cubre una
recursión desde la raíz:

- `CLAUDE.md` es una instrucción, no un bloqueo.
- `.claude/settings.json` niega `Read(./datos/validacion/**)` y
  `Bash(cat ./datos/validacion/*)`: frena la herramienta de lectura y un `cat`
  que nombre la ruta, pero no un `grep -r` lanzado desde la raíz, que llega a
  la carpeta sin nombrarla.
- La herramienta `Grep` respeta `.gitignore` y no entra en `datos/`; el `grep`
  de la shell sí.
- `test_contaminacion.py` vigila nombres dentro del código de los paquetes, no
  comandos.

**Mitigación: el punto 1 de la sección 3.1 del `PLAN.md`.** La preferente es
usar la herramienta `Grep` en vez del comando, porque negar comandos es frágil:
`rg`, `findstr`, `Select-String` o un script de Python esquivan la regla sin
querer. Como refuerzo, el mismo punto registra negar `Bash(grep *)` sobre rutas
de datos o exigir `--exclude-dir=datos`.

**Aplicado el 11 de septiembre**; el detalle está en la entrada de ese día.

---

## 3 y 4 de septiembre de 2026 — el paso 1 corre de punta a punta

**Qué se corrió.** `python -m grn_bronce.cli exportar --corpus v0-agosto`,
método `baseline-deterministico` versión `1`, corrida 1. **1 min 20 s** sobre
2 361 documentos.

**Resultado.** 273 062 oraciones persistidas, 488 221 menciones, **29 659
oraciones candidatas**, 95.1 % de normalización a locus tag. Salidas en
`salidas/bronce_identificacion_20260903.*` — tres CSV y un `.xlsx`, generados
por consulta a las tablas y no desde memoria.

**Antes de eso**, en la misma sesión: se fusionaron los dos `CLAUDE.md` y se
reestructuró el steering de Kiro, que vivía en cinco `.md` sueltos en la raíz
que Kiro nunca leyó. Se congelaron `CLAUDE.md`, `PLAN.md`, `.kiro/`, `docs/`
salvo esta bitácora, `servidor.py` y `trabajos.py`.

### Hallazgo: una colisión que `sensible_mayusculas` no puede arreglar

`tag` es **PA0010**, un gen real (DNA-3-metiladenina glicosidasa I). Sus **568
menciones** en el corpus son todas jerga de laboratorio: «epitope tag», «FLAG
tag», «Myc tag». Es la segunda superficie de gen más frecuente después de `fur`.

Lo que lo hace distinto de `folD`/fold: **la defensa existente no sirve**. El
símbolo del gen es minúscula `tag` y la palabra inglesa también, así que exigir
coincidencia exacta de mayúsculas no distingue nada. La fila ya está marcada
`sensible_mayusculas=true` por la cláusula de longitud y aun así entra.

Las salidas son: quitar `tag` del diccionario y aceptar perder el gen, o exigir
contexto (que no vaya precedido de «epitope», «FLAG», «His», «Myc», o de un
guion). Sin decidir. **Es una clase nueva y conviene buscar más antes de
elegir.**

### Cobertura del bronce sobre el oro, y la autorregulación

`etapa2/evaluar_cobertura_bronce.py`, nuevo. Mide **el techo del paso 1**: de las
relaciones canónicas, cuántas llegan a tener sus dos extremos juntos en alguna
oración candidata. Lo que no está ahí, el paso 2 no lo puede verificar porque no
lo va a ver.

Vive en `etapa2/` y no en `grn_bronce/` porque abre el patrón de oro, y el
paquete bronce no puede. Está registrado en la lista blanca de
`test_contaminacion.py` **como evaluador**, con la misma condición que
`evaluar_oro.py` y `verificar_oro.py`: nadie lo importa, no produce nada que el
pipeline consuma, y su salida es un informe.

| denominador | cubiertas | recall |
|---|---|---|
| honesto (atestiguada + signo resuelto + sin disputa) | 149 de **176** | **84.7 %** |
| sobre las 190, para comparar | 154 de 190 | 81.1 % |

**El denominador honesto sale 176, no ~169.** No es discrepancia de criterio: de
las 5 relaciones en disputa que documenta el README, **solo 1 se puede detectar**
(`RhlR→rpoS`, por la marca en la columna `alias`). Las otras 4 no están nombradas
en ninguna parte, así que no se pueden sacar del cómputo. El script avisa de eso
en cada corrida en vez de quedarse callado. Nombrarlas —hay un flag
`--disputadas` que las acepta— dejaría el denominador en 172.

**La autorregulación queda fuera de la coocurrencia actual y necesita regla
propia.** `grn_bronce/identificar.py` exige dos genes **distintos** por oración,
así que `MexT → mexT` no puede salir jamás: no es que no se encuentre, es que la
regla lo excluye por construcción. Son **11 filas del oro** (`AlgR→algR`,
`MexL→mexL`, `MexR→mexR`, `MexT→mexT`, `MexZ→mexZ`, `NalD→nalD`, `NfxB→nfxB`,
`AlgU→algU`, `AmrZ→amrZ`, `PchR→pchR` y `ExsA→exsCEBA`, donde ExsA es miembro de
su propio operón), 8 de ellas dentro del denominador honesto.

Es una **regresión respecto de `etapa2/extraer_pares.py`**, que sí las emitía con
`autorregulacion: true` precisamente «para que las 10 filas autorregulatorias del
patrón de oro no salieran de la evaluación». Sin decidir cómo se recupera.

#### Dos defectos propios, encontrados al medir

**El evaluador contaba la autorregulación como cubierta.** La primera versión
miraba la cobertura antes de detectar el caso, y como los dos extremos de
`MexT → mexT` resuelven al mismo conjunto de claves, **una sola mención de MexT
satisfacía los dos lados**. Daba 89.2 % en vez de 84.7 %: 4.5 puntos de más, el
5.7 % del denominador, en relaciones que el bronce no puede emitir. Corregido
decidiendo la autorregulación antes de mirar la cobertura.

**La prueba de divergencia del diccionario comparaba bytes crudos.** Falló
avisando de una divergencia que no existía: git en Windows convierte los finales
de línea al hacer checkout, y las dos copias diferían en 5 643 bytes sobre 5 643
líneas — exactamente un byte por línea. El contenido era idéntico. Ahora normaliza
los saltos antes de calcular la huella, y se comprobó que sigue atrapando
divergencia real añadiendo una fila falsa a una de las copias.

### Las 27 pérdidas, clasificadas por causa

`evaluar_cobertura_bronce.py --detalle`. De cada causa sale un ejemplo del
corpus, con su PMID; no se vuelca la referencia.

| causa | n |
|---|---|
| alias o símbolo del **blanco** ausente del diccionario | 11 |
| **autorregulación** | 8 |
| extremos en oraciones distintas | 7 |
| alias o símbolo del **TF** ausente del diccionario | 1 |

**Cuatro causas salieron en cero, y eso informa tanto como las que no:** oración
en sección excluida, oración fuera del rango de largo, evidencia solo en PDF no
parseado, y «otra». Es decir: **ni el filtro de METHODS ni el de longitud pierden
una sola relación canónica**, y ninguna pérdida se explica por el PDF sin
parsear. Los dos filtros que más sospecha levantaban resultaron inocentes.

Lo que queda es un reparto limpio: **12 de 27 son del diccionario** (no sabe
nombrar un extremo), 8 son la regla de autorregulación que no existe, y solo 7
son fallo genuino de la coocurrencia — los dos extremos están en el corpus pero
nunca en la misma oración. Ese último grupo es el único que arreglaría una
ventana de contexto.

### `pares_candidatos`: lo que el paso 2 recibiría

`grn-bronce pares`, nuevo subcomando, sobre la corrida 1:

| | |
|---|---|
| pares dirigidos distintos (TF → blanco, orientados) | **1 188** |
| con **2 o más documentos** | **307** (25.8 %) |
| oraciones que los sostienen | 5 833 |

Sin orientar —todo par de genes distintos que coocurre en una candidata— son
**17 191 pares**, de los cuales 3 948 (23.0 %) tienen dos o más documentos. La
diferencia entre 1 188 y 17 191 es lo que cuesta exigir disparador y un solo TF.

Ninguna de esas filas afirma que la relación exista. El conteo de documentos
distintos es la columna que importa: seis oraciones del mismo artículo siguen
siendo un artículo.

### `.gitattributes`, contra la causa y no el síntoma

`* text=auto eol=lf`, más `*.tsv` y `*.csv` explícitos. Ayer la prueba de
divergencia del diccionario falló por la conversión CRLF de git sobre contenido
idéntico; se arregló la prueba, pero la causa seguía ahí y habría vuelto a morder
en cualquier archivo con huella por contenido.

### Para la próxima semana, sin implementar

1. **Regla de autorregulación en `identificar.py`, con bandera propia.**
   `MexT → mexT` no puede salir hoy porque se exigen dos genes distintos por
   oración. Emitirlo marcado, como hacía `extraer_pares.py` con
   `autorregulacion: true`, **recupera 8 relaciones del denominador honesto** —
   de 149 a 157 sobre 176, o sea de 84.7 % a 89.2 %. Es la mejora más barata que
   hay sobre la mesa y su tamaño está medido.
2. **Columna `disputa` en `oro_pseudomonas.tsv`, alimentada por
   `verificar_oro.py`.** Hoy la documentación habla de 5 relaciones en disputa y
   solo 1 se puede detectar, por una marca en la columna `alias`; las otras 4 no
   están nombradas en ninguna parte, así que el denominador honesto sale 176 en
   vez de los ~169 que dice el README. Con la columna, el número dejaría de
   depender de una convención escrita a mano.
3. **Lista `requiere_contexto`, si hoy no alcanza.** Serían las 7 pérdidas cuyos
   dos extremos están en el corpus pero nunca en la misma oración: el único grupo
   que una ventana de ±1 podría recuperar. Conviene mirarlas una por una antes de
   decidir si la ventana vale lo que cuesta, porque ya está medido que ampliar la
   coocurrencia sin aserción es el mecanismo que produce el 16.8 % de precisión.

### El signo no se puede medir todavía, y por qué

La muestra de 50 para juicio humano se generó y se partió en dos vistas sin
anclaje: `juicio_relacion.csv` (sin ninguna columna de signo) y
`juicio_signo.csv` (sin disparador ni `signo_sugerido`). `etapa2/unir_juicios.py`
las une con la muestra y reporta la precisión de relación.

**El signo no se reporta.** De las 50 filas, solo **6** traen un signo único
resuelto. Y no es cosa de la muestra: sobre los **1 188 pares dirigidos** de la
corrida completa el reparto es el mismo problema a escala.

| `signo_sugerido` del par | pares | |
|---|---|---|
| solo `?` | 513 | 43.2 % |
| mezcla con `?` (`+;?`, `-;?`) | 366 | 30.8 % |
| **contradictorio** (`+` y `-` a la vez) | 195 | 16.4 % |
| único resuelto | **114** | **9.6 %** |

**Nueve de cada diez pares no tienen un signo utilizable.** La causa es la regla
de agregación: el bronce junta **todos** los disparadores de la oración en una
sola columna, y basta un genérico —`regulatory`, `binding`, `regulator`— para
que el par arrastre un `?` que se lo come todo. Peor: 195 pares salen
contradictorios porque una oración menciona una activación y una represión que
no van dirigidas al mismo par.

Publicar acierto de signo sobre un denominador de 6 daría un intervalo de Wilson
que no distingue nada. Queda registrado en la salida del script como
«denominador insuficiente», no como un cero ni como un hueco.

### Para mañana, anotado sin implementar

**Disparador dominante en `identificar.py`.** Una relación adopta el signo del
disparador **más específico de su oración**, no la unión de todos. «Más
específico» está por definir y es la decisión de fondo: probablemente el más
cercano al par regulador-blanco, con desempate por especificidad léxica
(`represses` gana a `regulatory`; un sintagma de dos palabras gana a una suelta).

Qué desbloquea, con las cifras ya medidas:

- **La cifra de acierto de signo**, hoy imposible: pasaría de 114 pares
  utilizables a un techo de 675, que son los que tienen algun disparador con
  signo (`solo ?` fuera).
- **Limpia `signo_sugerido` de los 1 188 pares dirigidos**, en particular los
  195 contradictorios, que hoy son ruido puro en la columna.

Lo que **no** desbloquea, y conviene no confundirlo: la inversión de signo de la
redacción desde el fenotipo del mutante sigue siendo del paso 2. Elegir bien el
disparador no arregla que «expression was increased in the mexT mutant» significa
represión.

### Pendientes anotados, no corregidos

Los seis primeros tocan archivos congelados; los demás son deuda del paso 1.

1. **`PLAN.md` sección 4** nombra los módulos del bronce como `menciones.py`,
   `candidatos.py`, `disparadores.py`, `indice.py`, `llm_local.py`. Los reales
   son `rutas.py`, `db.py`, `vocabulario.py`, `identificar.py`, `exportar.py` y
   `texto.py`. Actualizar al descongelar.
2. **`PLAN.md` describe mal `grn_etl/`**: lista `resolvers.py` y `downloader.py`,
   que no existen, y omite `trabajos.py` y `credenciales.py`. No menciona
   `servidor.py` ni `web/`.
3. **`grn_comun/` no está en `PLAN.md`.** Hizo falta para `procedencia.py`, que
   usan los tres pasos.
4. **El DDL aplicado se desvía del plan en cuatro puntos**, todos por motivo
   medido: `corridas` recupera `estatus`, `error`, `terminada_en` y contadores,
   que `ejecuciones` ya tenía y el plan perdía; `version` es TEXT para que
   `"3e-5"` no se vuelva `"3e-05"`; `texto_unidades` gana `contiguo`, por las
   594 oraciones que cruzan un encabezado borrado; y `oraciones_candidatas`
   gana `signo_sugerido`, `regulador_candidato` y `blanco_candidato`, que la
   hoja 1 necesita. Las columnas agregadas (`genes`, `funciones_biologicas`...)
   **no** se guardan: se derivan de `menciones` al exportar, para no tener dos
   copias que puedan dejar de coincidir.
5. **`palabras_comunes.txt` cita mal tres de sus cuatro locus tags** (`hemE` es
   PA5034, `minD` es PA3244, `pilI` es PA0410) y el número 191 de su cabecera
   no corresponde a nada: son 193 tocadas y 189 eliminadas.
6. **La corrección del diccionario del 27 de agosto añadió 24 aristas** además
   de quitar 189, y ningún documento lo explica.
7. **`lexico.py` sigue en `etapa2/`** y `grn_bronce` lo importa. Se copió el
   diccionario a `recursos/` con una prueba que falla si las dos copias
   divergen, pero el módulo no se movió: `etapa2/` está congelada.
8. **`transcriptional regulator` está en `disparadores.csv` y en
   `funciones_semilla.csv`**, así que produce dos menciones de la misma
   superficie. No es incorrecto —es las dos cosas— pero conviene decidirlo.
9. **El score no está calibrado.** Ordena; no debe usarse como umbral hasta
   medir si mejora la precisión.
10. **PDF sin procesar.** Los documentos con `pdf` estatus ok quedaron fuera;
    van después, con PyMuPDF.

### Una decisión que quedó sin poder cumplirse como se pidió

Se pidió poner en la hoja resumen **precisión y recall contra el oro que se usó
para el 31.7 %**. No se pudo, por tres razones que conviene dejar escritas:

- **El 31.7 % no salió de un patrón de oro.** Es precisión del estrato A de la
  red del paso 2, medida por muestreo estratificado con juicio.
  `evaluar_oro.py` prohíbe calcular precisión contra el oro, y con razón: cubre
  6 subsistemas, y una arista fuera de esa lista no está mal, solo no está
  listada.
- **Es de otro nivel.** La referencia lista pares regulador-blanco; esta capa
  produce oraciones. No hay denominador común.
- **El bronce no puede leer la referencia.** `test_contaminacion.py` prohíbe
  esa cadena en los tres paquetes, y partirla para colarla sería evadir la
  propia guarda.

La hoja lleva el tamaño de la referencia (190 pares, 6 subsistemas, 312
documentos citados) y dice explícitamente que las dos métricas no se calculan
ahí y por qué.

### Pendiente de confidencialidad, ya resuelto

La regla `deny: Read(./datos/**)` bloqueaba el corpus de PubMed, que es público
y es el insumo del paso 1. Se acotó a `datos/validacion/`, que es donde irán la
base curada v2 y los párrafos etiquetados cuando lleguen.

---

## Lo que se hizo antes

### Fase 0 — el ETL (17 y 18 de agosto)

Descarga de literatura de PubMed con estado persistente. Lo central del diseño
es que **no vuelve a descargar lo que ya tiene**: los documentos se guardan una
vez y se ligan a cada consulta que los trajo. Sobre seis consultas, la suma
ingenua habría sido 5 331 descargas; se hicieron 2 361.

| | |
|---|---|
| Artículos | 2 361 |
| Con resumen | 2 354 |
| Con texto completo (JATS de PMC) | 918 |
| Pruebas | 349, ninguna toca la red |

Se opera por CLI o por un tablero local. Solo biblioteca estándar de Python.

### Etapa 2 — el modelo, y el defecto que tenía (19 y 20 de agosto)

El asesor tenía un BioBERT ajustado para clasificar relaciones, entrenado en
*E. coli* y con macro-F1 reportado de 0.8721.

**Ese número medía memorización.** El corpus de entrenamiento tiene 1 562
ejemplos pero solo **694 ventanas de texto distintas**: cada ventana genera un
ejemplo por cada par de genes que contiene. Al partir a nivel de ejemplo, la
misma ventana quedaba en entrenamiento y en prueba. El 73.9 % de la prueba ya se
había visto.

Lo que se construyó:

- **`particionar.py`** — reparte agrupando por artículo más ventana, y marca la
  partición como rechazada si queda fuga. Sale en 1242/163/157, casi igual que
  la original, así que la comparación es directa.
- **El barrido rehecho**, 24 de 24 corridas en Colab. La misma configuración del
  servidor pasa de **0.8721 a 0.9335** sin contaminación. *Sube, no baja*: los
  hiperparámetros estaban bien; lo que estaba mal era la medición.
- **El patrón de oro** — 190 relaciones canónicas de *P. aeruginosa*, buscadas
  en nuestro corpus. 181 atestiguadas con oración textual, y 180 de esas
  verificadas una por una: existen literalmente.
- **La auditoría de signo** — 198 oraciones sobre los seis represores de bombas
  RND, de las cuales **93 tienen la respuesta conocida de antemano**.
- **El diccionario de PAO1** — 5 642 genes desde RefSeq, KEGG y UniProt, 572
  marcados como factor de transcripción. Cubre 43 de los 55 factores del patrón
  con fuentes públicas.
- **El programa local de inferencia** — del corpus salen pares, el clasificador
  les pone signo, se arma la red y se compara. Sin depender del servidor.

También quedó documentado, con el ataque que lo demuestra, que **el programa
detectaba al tramposo torpe y no al cuidadoso**: cinco formas de inflar una
cifra que seguían pasando.

---

## Lo que se hizo hoy (27 de agosto)

### El programa corrió con el modelo real, por primera vez

Lo que faltaba no era código: era `torch`, que no estaba instalado. Se resolvió
con un entorno virtual —el Python de la Microsoft Store deja la ruta en 138
caracteres y la instalación de torch muere con `WinError 206`— y **no hizo falta
máquina más grande**: 65 223 pares en **69.7 minutos** de CPU en la laptop.

```
2 361 documentos
  -> 65 223 pares candidatos
  -> 43 751 pasan umbrales
  ->  8 653 aristas · 376 TF · 1 744 blancos · 1 379 artículos
```

Para comparar: el servidor había inferido 789 aristas sobre 130 PDFs.

### Los dos números de signo, y por qué no se contradicen

| medida | valor | su línea base |
|---|---|---|
| Exhaustividad (patrón de oro) | 95.1 % | azar **99.4 %** — la cifra no mide el modelo |
| Acierto de signo agregado | 86.5 % | clase mayoritaria 76.9 % (**+9.6 pp**) |
| **Acierto de signo por oración** | **36.6 %** | sin información 17.1 % |
| ...solo fenotipo del mutante | **8.3 % (2 de 24)** | 14 errores son inversión de signo |

El modelo se inclina hacia `activates`. El patrón de oro es 80 activaciones de
104, así que ahí el sesgo se parece a acertar; la auditoría es toda represiones
y no se lo permite. **La auditoría se construyó para que el 86.5 % no se pudiera
citar solo, y funcionó.**

### El reparto de clases cambia al cambiar de especie

`regulates` pasa del 13.3 % en entrenamiento al **43.1 %** en inferencia: el
modelo se refugia en la clase sin signo. Y `no_relation` cae del 31.6 % al
14.7 %. Las dos cosas son medibles **sin una sola etiqueta**, y son la
dificultad de la transferencia entre especies hecha número.

### Dos guardianes, puestos antes de la cifra que protegen

De las cinco formas de inflar una cifra, las dos que se podían cometer por
descuido quedaron cerradas:

- **La cadena** (`procedencia.py`): `red.py` sella el sha256 de sus entradas y
  su salida, y las evaluaciones se niegan si no coincide. Antes, la misma red
  publicaba 80.6 % o 100.0 % según qué archivo se le pusiera al lado.
- **La cobertura del oro**: el indicador anterior *bajaba* al contaminar,
  porque era un cociente cuyo denominador crecía. El nuevo mide contra un
  conjunto fijo: honesto 0.619, contaminado 1.000.

**El primero se estrenó atrapando un error mío** —`red.py` sellaba un archivo
que aún no estaba en su sitio— y no distinguió de quién era la culpa, que es lo
que se le pedía.

---

## Lo que pidió el comité

| lo que pidieron | qué significa en concreto |
|---|---|
| Comparar contra lo que se tiene | Referencias externas y líneas base |
| Qué tan bueno es el score y si sirve | Metodología de evaluación |
| Cuántos errores comete y cuántos no | **Precisión y exhaustividad** |
| Buscar en PubMed Central, que hay PDFs | Ampliar el corpus |
| Generar la red para tomar decisiones | El entregable para el laboratorio |

### Dos cosas que se descubrieron al preparar la respuesta

**1. Contra una referencia externa, la exhaustividad es otra.** Medida contra
`collectf_pao1.tsv` —333 pares con sitio de unión medido experimentalmente,
curados por CollecTF y que no construimos nosotros— la recuperación es del
**37.8 %**, frente al 95.1 % contra nuestro propio patrón.

Se corrió el 27 de agosto con `evaluar_collectf()`, que ya existía en el
repositorio y nunca se había usado. **Y el resultado explica la diferencia**:
está desarrollado en la sección de más abajo, porque no es un número sino un
mecanismo.

**2. La precisión no se puede sacar del patrón de oro, y está bien que así
sea.** `evaluar_oro.py` prohíbe calcularla, con esta razón escrita en el código:

> El patrón de oro cubre 6 subsistemas con 190 relaciones. Una arista fuera de
> esos subsistemas no está mal: simplemente no está en la lista. Calcular
> precisión contra el oro contaría como falso positivo cada arista correcta que
> el oro no cubre, y el número sería una calumnia contra el pipeline, no una
> medición.

**La forma válida es muestrear la salida y juzgarla a mano.** Es lo estándar en
extracción de información cuando la referencia no es exhaustiva.

---

## La referencia externa: CollecTF, y por qué la exhaustividad depende del tipo de experimento

Es la respuesta a lo que el comité pidió con «comparar contra lo que se tiene».

`etapa2/collectf_pao1.tsv` son **333 pares con sitio de unión medido
experimentalmente**, curados por CollecTF a partir de artículos de unión
proteína-DNA. **No los construimos nosotros y no pasaron por nuestro corpus**,
que es justo lo que les da valor: el patrón de oro propio se armó quedándose con
las relaciones que el corpus atestigua, así que por diseño contiene lo que el
pipeline puede encontrar.

### El primer número, y por qué no es el que hay que citar

| referencia | exhaustividad |
|---|---|
| Patrón de oro propio (190 relaciones) | 95.1 % |
| **CollecTF (333 pares, externo)** | **37.8 %** (126 de 333) |

La caída era esperable por el sesgo de construcción. Lo que **no** era esperable
es lo siguiente.

### El pipeline no está repitiendo lo que se le enseñó

CollecTF se evalúa partido en dos: los factores que nuestro patrón de oro
menciona, y los que no.

| grupo | pares | exhaustividad |
|---|---|---|
| TFs que el patrón de oro cubre | 271 | 37.6 % |
| **TFs que el patrón de oro nunca menciona** | 62 | **37.1 %** |

**Son indistinguibles.** Si el pipeline solo encontrara aquello a lo que se le
apuntó, el segundo número se desplomaría. No lo hace: recupera relaciones de 12
factores que nadie le enseñó, al mismo ritmo que las de los 18 conocidos.

Ese corte estaba puesto en `evaluar_collectf()` desde antes, precisamente para
detectar circularidad. Detectó lo contrario, que es la buena noticia.

### Dónde se pierden las que no recupera

| qué pasó | pares | |
|---|---|---|
| Recuperada en la red | 126 | 38 % |
| Fue candidato pero no llegó a arista | 19 | 6 % |
| **El artículo está, pero el par nunca fue candidato** | **182** | **55 %** |
| El artículo no está en el corpus | 6 | 2 % |

**El 55 % de las pérdidas no son del modelo: son de la extracción de
candidatos.** El par nunca llegó a proponerse, así que el clasificador jamás lo
vio. Y afinando un nivel más sobre esos 182:

| | pares | |
|---|---|---|
| **El gen blanco no se nombra en el artículo** | **162** | 89 % |
| Los dos se nombran, pero nunca en la misma oración | 19 | 10 % |
| Ninguno aparece | 1 | 1 % |

### La explicación, y es limpia

El tipo de experimento lo dice todo:

| grupo | técnicas dominantes |
|---|---|
| Recuperadas | EMSA 21 %, reportero β-gal 14 %, mutagénesis dirigida 11 %, huella de DNAsa 8 % |
| Nunca candidatas | **ChIP-Seq 26 % + RNA-Seq 26 %** |

Las relaciones que el pipeline recupera vienen de **experimentos dirigidos a un
gen**: un artículo, uno o pocos blancos, discutidos en prosa. Las que pierde
vienen de **experimentos de genoma completo**, cuyos cientos de blancos se
publican en tablas suplementarias que nuestro corpus no contiene.

**Eso no es un fallo del modelo: es una propiedad de la minería de texto.**
Ningún clasificador recupera un gen que el artículo no nombra.

### El número que sí hay que citar

Descontando lo que no está en el texto —162 blancos no nombrados y 6 artículos
ausentes—, quedan **164 pares recuperables de prosa**, de los que el pipeline
recupera **126: el 76.8 %**.

| medida | valor | qué dice |
|---|---|---|
| Exhaustividad bruta contra CollecTF | 37.8 % | mezcla dos cosas distintas |
| **Sobre lo que el texto sí afirma** | **76.8 %** | lo que el sistema puede hacer |
| Sobre TFs nunca vistos en el oro | 37.1 % | no hay circularidad |

Las dos cifras hay que darlas juntas. La primera sola subestima al sistema; la
segunda sola esconde que **la mitad de la regulación conocida de PAO1 no está en
prosa y no se puede minar de texto**, que es un límite del enfoque y conviene
decirlo antes de que lo pregunten.

---

## La corrección del diccionario no movió ninguna métrica, y eso es el hallazgo

Al quitar `folD`, `hemE`, `pilI` y `minD` —los cuatro genes que emparejaban con
palabras inglesas— la cadena se volvió a correr entera.

| | antes | después |
|---|---|---|
| pares candidatos | 65 223 | 63 791 |
| aristas | 8 653 | **8 488** |
| entregable (estrato A) | 945 | **897** |
| exhaustividad contra el oro | 95.1 % | 95.1 % |
| acierto de signo agregado | 86.5 % | 86.5 % |
| acierto de signo por oración | 36.6 % | 36.6 % |

**189 aristas desaparecieron y el 100 % de ellas llevaba una de las cuatro
palabras.** Cero daño colateral: ninguna arista legítima se perdió.

**Y ninguna métrica se movió ni una décima.** No es una decepción: es la
demostración de por qué hacía falta medir precisión por muestreo.

El patrón de oro cubre 190 relaciones de 6 subsistemas. La auditoría de signo,
93 oraciones de 6 represores. **Ninguna de las dos contiene una sola arista de
`folD`, `hemE` o `pilI`**, así que 189 falsos positivos podían entrar y salir de
la red sin que ninguna cifra lo notara.

Esa es la respuesta concreta a la pregunta del comité sobre cuántos errores
comete el sistema: **las referencias miden lo que cubren, y no ven los errores
que caen fuera.** Solo el muestreo de la salida los ve, porque no parte de una
lista de lo que debería haber sino de lo que hay.

## Línea base: un LLM sin ajuste fino contra el BioBERT ajustado

Sobre las mismas 93 oraciones de la auditoría, con las 105 no evaluables
mezcladas como distractores y sin acceso a las respuestas:

| | BioBERT ajustado | LLM sin ajuste |
|---|---|---|
| las 93 evaluables | 36.6 % | **91.4 %** |
| redacción directa | 46.4 % | 91.3 % |
| **fenotipo del mutante** | **8.3 %** (2/24) | **91.7 %** (22/24) |

Contra la línea base sin información, p = 1.5 × 10⁻⁵⁵.

**El control que impide leerlo mal:** en las 105 co-menciones sin relación
afirmada el LLM reparte `regulates` 45, `no_relation` 42, `represses` 18. No
está contestando una sola clase.

**Y una objeción propia, medida y descartada.** El primer prompt le decía
explícitamente que el fenotipo del mutante invierte el signo —o sea, le
enseñaba el truco que BioBERT falla—. Se repitió con un prompt neutro, sin esa
regla ni la de la voz pasiva: **da exactamente lo mismo, y los dos difieren en 0
de las 93.** La ventaja no venía de la pista.

### Lo que esto cambia, y lo que no

No dice que el ajuste fino sea inútil: dice que **para resolver el signo en una
especie distinta de aquella en que se entrenó, un modelo general sin ajustar lo
hace mejor**. Encaja con todo lo demás medido: el `no_relation` aprendido es un
artefacto de marcado, y el reparto de clases se deforma al cambiar de especie.

Tres límites que van con el número. Son 93 oraciones de **un solo subsistema** y
todas de la misma clase: es un conjunto difícil a propósito, no representativo.
El costo a escala es otro orden de magnitud —63 791 pares que BioBERT hace en 72
minutos de CPU local—. Y el LLM evaluado es de la misma familia que el sistema
que preparó el conjunto, aunque los agentes clasificaron a ciegas.

**Esto convierte la cascada de decisión de idea en respuesta**, pero al revés de
como se dibujó: no es «el LLM como último recurso caro», sino «lo barato resuelve
el volumen y el LLM entra donde lo barato no es de fiar». Ahora hay con qué
decidir dónde poner esa frontera en vez de suponerla.

---

## La primera pasada de juicio, y lo que insinúa

Las 250 aristas de la muestra se juzgaron primero de forma automática, para que
la persona empiece por donde hay dudas en vez de por la fila 001. **No es la
medición** —esa la da la columna que llene la persona— pero lo que insinúa es lo
bastante fuerte para dejarlo escrito.

| estrato | juzgadas | «correctas» según la primera pasada |
|---|---|---|
| **A — el entregable** | 120 | **31 %** |
| B | 65 | 12 % |
| C | 65 | 18 % |

**160 de los 250 veredictos son `no`**: la evidencia mostrada no afirma ninguna
relación regulatoria.

### El modo de fallo es uno solo, y es mecánico

Las notas lo repiten con distintas palabras: *«co-blancos de un tercero»*,
*«vecindad genómica no es regulación»*, *«co-expresión, no regulación
afirmada»*, *«se listan como reguladores del mismo operón»*.

Es exactamente lo que cabe esperar de cómo funciona la extracción —dos genes en
la misma oración— en una literatura donde los genes de una misma vía se nombran
juntos constantemente. `RpoS → algU`, con 30 evidencias, se sostiene en frases
como *«The role of two sigma factors, AlgT and RpoS, in mediating...»*: los dos
nombrados como factores sigma, sin relación entre ellos.

### Se descartó la explicación cómoda

La sospecha inmediata era que la culpa fuera de la herramienta: las tres
oraciones que se muestran son las primeras del archivo, no las que mejor
respaldan la relación, así que un juez podría estar viendo evidencia floja de
aristas que la tienen fuerte.

Se midió: **de las 60 aristas del estrato A juzgadas `no`, solo en 3 (5 %) la
evidencia de mayor probabilidad no se había mostrado.** La selección no explica
el resultado.

### Lo que implicaría si la persona lo confirma

**El filtro del entregable no filtra lo que se creía.** El estrato A exige tres
o más artículos independientes y sin conflicto, y aun así sale en 31 %. Que
varios artículos mencionen dos genes juntos no es raro: es lo normal cuando
están en la misma vía. **Contar artículos no distingue una relación afirmada de
una coocurrencia frecuente.**

Eso apunta a filtrar por **calidad de la evidencia** —el tipo de redacción, la
probabilidad del modelo— y no por número de artículos.

Y sería el hallazgo más importante del proyecto, por encima del acierto de
signo: diría que la red tal como está es en su mayoría ruido, y que las tres
cifras que ya teníamos —exhaustividad, signo agregado, signo por oración— son
todas condicionales a que la arista exista, cosa que en dos de cada tres casos
no se cumple.

### Cómo queda la revisión

| | filas |
|---|---|
| dudosas (confianza baja o media) | 82 |
| control al azar de las que la pasada dio por seguras | 30 |
| **total a revisar** | **112 de 250** (~2.8 h) |

El control de 30 no es opcional: sin él, «el juez automático estaba seguro»
queda como supuesto sin comprobar. Con él se mide si esa confianza está
calibrada y el error se propaga al intervalo final.

`datos_etapa2/muestra_precision.tsv` trae `veredicto_auto`, `confianza_auto` y
`nota_auto` en columnas propias. **La columna `veredicto` está vacía en las 250
y es la única que cuenta** para lo que se publique.

## El plan

> **Al día del 27 de agosto por la noche.** De los cuatro pasos del bloque 1,
> tres están hechos y el cuarto queda preparado. Lo tachado no se borra: sirve
> para saber qué ya se contestó y con qué.

### Bloque 1 — medir, que es lo que preguntó el comité

| # | paso | estado | qué salió |
|---|---|---|---|
| 1 | `evaluar_oro.py --collectf` | **hecho** | 38.8 % contra la referencia externa, y **sin circularidad**: 37.1 % en los factores que el oro nunca menciona |
| 2 | Muestrear aristas y juzgarlas a mano | **preparado** | 250 aristas en `datos_etapa2/muestra_precision.tsv`, listas para llenar. **7 h de una persona** |
| 3 | Línea base de coocurrencia | pendiente | si el modelo supera a «aparecen juntos» |
| 4 | Línea base de LLM a ciegas | **hecho** | **91.4 % contra el 36.6 % del BioBERT**, y 91.7 % contra 8.3 % en la trampa |

**El paso 2 es lo único que bloquea la respuesta principal del comité**, y ya no
depende de programar nada: depende de que alguien lea 250 oraciones.

### Bloque 2 — subir el número

| # | paso | cuesta | qué mueve |
|---|---|---|---|
| 5 | La regla de inversión de fenotipo | 1 día | **36.6 % → ~51.6 %**, ya medido |
| 6 | **Añadir `Fur`, `Anr` y `Vfr` en su forma capitalizada** | 1 día | **1 536 menciones que hoy el pipeline no ve**, de tres reguladores centrales |
| 7 | Reentrenar con `<e1>/<e2>` como tokens y sin *lowercase* | 1 tarde de Colab | dos defectos conocidos del checkpoint |
| 8 | Calibrar umbrales sobre la auditoría | 1 día | 13 puntos de exhaustividad en juego |

El paso 5 es la capa 1 de la cascada propuesta, y es lo más rentable: de las 24
oraciones de la trampa, 14 son inversión pura.

#### Sobre el paso 6, que salió del trabajo de hoy

El informe tenía anotado *«tomar los sinónimos de proteína de UniProt en vez de
firmarlos a mano»* para cerrar los 12 factores que las fuentes públicas no
reconocen. **Se midió contra los 8 273 registros del caché y no funciona:**
`Anr`, `Fur` y `Vfr` aparecen, pero **en minúscula incluso en el campo de nombre
de proteína** («Transcriptional activator protein anr»). Los otros nueve no
están. Esa línea queda cerrada con datos, para que nadie la reintente.

Lo que sí funciona es otra cosa que el informe había descartado. Decía que
inventar la forma capitalizada *reintroduciría el falso positivo que la marca de
sensibilidad existe para matar*, y **ese razonamiento vale para emparejamiento
insensible a mayúsculas, no para una fila que ya es sensible**: ahí `Fur` no
puede casar con `fur`. Medido sobre los 918 textos:

| | ocurrencias exactas | qué resultaron ser |
|---|---|---|
| `Fur` | 481 | todas la proteína |
| `Anr` | 500 | todas la proteína |
| `Vfr` | 555 | todas la proteína |

Incluso las que empiezan oración. Son **1 536 menciones invisibles** para el
pipeline, de los reguladores maestros de hierro, anaerobiosis y virulencia.

**Cuidado con generalizarlo.** Se intentó como regla automática —*para toda fila
sensible con símbolo en minúscula, añadir la capitalizada*— y **excluye justo
estos tres**, porque `fur`, `anr` y `vfr` están en `palabras_comunes.txt`. La
exclusión mira la minúscula cuando lo que decide es si la **mayúscula** es
ambigua. Y aflojarla sin más daría `cat`→`Cat`, `era`→`Era`, `set`→`Set`, que sí
aparecen capitalizadas al inicio de oración.

**Por eso la propuesta no es una regla a priori sino una medición por
candidato**: contar las ocurrencias exactas de cada forma capitalizada en el
corpus y muestrearlas. Si son inequívocas, entra; si no, se queda fuera. Es
reproducible —cualquiera con el corpus lo rehace— y no depende de una firma.

Subiría la cobertura reproducible de **43/55 a 46/55** y quitaría tres filas de
la capa manual.

### Bloque 3 — el entregable del laboratorio

La red filtrada a lo que se puede defender, ya sobre la red corregida:

| subconjunto | aristas |
|---|---|
| todas | 8 488 |
| con signo resuelto | 4 025 |
| con signo, 3+ artículos independientes, sin conflicto | **897** |

Esas 897 son la «red para la toma de decisiones» que pidió el comité. **Lo único
que les falta es su precisión**, que sale del paso 2.

### Bloque 4 — lo de fondo, en paralelo

La **guía de anotación** antes de anotar nada, y luego anotar PAO1 con
asistencia de LLM y verificación humana.

---

## Sobre la cascada de decisión propuesta

**Lo que está bien:** ataca el fallo medido, escala por costo, y deja al LLM de
último recurso. Y el aviso de que los regex y la base de conocimiento se
escriben desde la literatura y nunca desde el patrón de oro es la disciplina
anticircularidad que a este proyecto le costó dos guardianes.

**Tres correcciones:**

1. **La capa 2 tiene un sesgo de selección.** «Si BioBERT coincide con el regex
   y tiene alta certeza, se acepta» quiere decir que solo se aceptan los casos
   donde dos métodos concuerdan, y esos subconjuntos siempre parecen exactos. Es
   el error del 86.5 % otra vez. Hay que reportar **siempre cobertura junto a
   exactitud**: «resolvió el X %, y en esos acertó el Y %».
2. **La cascada dificulta contestar al comité.** Si BioBERT solo decide cuando
   coincide con el regex, se mide un conjunto, no el modelo. Hace falta
   **ablación por capa** para saber qué aporta cada una.
3. **El 78 / 19 / 3 no está medido.** Son cifras de maqueta, y se pueden medir
   hoy con las 198 oraciones y los 65 223 pares.

**Una cosa que sí está resuelta y el diagrama daba por pendiente:** la capa 0 ya
funciona. Se comprobó que **las 8 653 aristas tienen un factor de transcripción
conocido como regulador, sin una sola excepción** — `extraer_pares.py` solo
propone pares cuyo regulador está marcado `es_tf` en el diccionario.

---

## Lo que no vamos a hacer, y por qué

**Automatizar el pipeline con Strands o con varios LLMs.** El pipeline es
determinista a propósito: el mismo corpus tiene que dar los mismos pares
siempre, o la medición no significa nada. Además `pip install` choca con la
restricción de biblioteca estándar. Donde los LLM sí valen es como línea base y
como asistentes de anotación, y así están en el plan.

*Revisado el 22-oct-2026:* sigue valiendo para el servicio social. El LLM
sobre la oración pasa a la tesis, detrás de una puerta y con veredictos en
caché; ver `decisiones.md`, «El LLM sobre la oración es trabajo de tesis».

**Ampliar el corpus con los PDFs de PMC, todavía.** Son 607 artículos y la vía
existe —el servidor procesó 130 con GROBID—, pero no tiene sentido ampliar el
corpus antes de saber si lo que ya se extrae es correcto. Va después del
bloque 1.

**Calcular precisión contra el patrón de oro.** No es una omisión: sería un
número falso, por las razones de arriba. Si alguien lo intenta, el programa se
niega y explica por qué.

## 1-dic-2026: el corpus amplio, corridas 31 y 32

Desviación 6 de `docs/protocolo-mejoras-nov.md`. Corpus `amplio-20261127`
(14 637 artículos: agosto más la búsqueda amplia; 5 639 con XML y 1 153 solo
con PDF) y `amplio-base-20261201` (más los 15 que solo cita la base). La
corrida 31 (A) recupera con dirección **868 de 1 560 filas (55.6 %)** contra
793 (50.8 %) de la corrida 29; techo 978 (62.7 %); 17 982 aristas, 4 917
nuevas y ninguna perdida. La 32 (B), aparte: 870 (55.8 %). Todo en la laptop,
sin nube; la laptop se reinició sola a media corrida y se retomó de la caché.
La descarga de PDF de la búsqueda amplia quedó en 4 452 de 11 241 y sigue
pendiente; las 4 917 aristas nuevas no tienen veredicto del jurado.

## 14-dic-2026: qué texto nos falta y por qué; plan al 8 de enero

La reunión del 11-dic salió bien y dejó cinco encargos: ser más visuales,
mostrar el flujo animado, construir la página web, mejorar el desempeño y
aplicarlo a otra bacteria. Hay hasta el 8-ene-2027. El plan está en
`docs/plan-enero.md`, **como borrador sin aprobar**: nada de lo que cuesta
nube se lanzó. Este día se fue en una sola pregunta: de dónde puede salir más
texto.

**La partición del corpus amplio** (`amplio-20261127`, 14 637 artículos; cada
uno en una sola fila; si tiene copia en OpenAlex y además está en PMC, cuenta
como OpenAlex):

| Dónde está el texto | Artículos | Estado |
|---|---|---|
| XML de PMC | 5 639 | lo tenemos |
| PDF abierto (Europe PMC 647, Unpaywall 299) | 946 | lo tenemos |
| OpenAlex, ya registrado | 275 | lo tenemos |
| OpenAlex, por bajar | 1 409 | 193 bajados, sin registrar |
| Libre para leer en PMC | 1 236 | 4 por el servicio nuevo; 1 232 solo a mano o con permiso |
| Libre en la editorial (estimado) | 274 | a mano |
| Sin copia abierta localizada | 4 858 | suscripción o permiso |

Con texto completo: 6 860 (46.9 %). «Libre en la editorial» es una regla, no
una comprobación: artículos de la Microbiology Society con más de 36 meses.

**Lo que se hizo.**

1. *OpenAlex sobre el corpus amplio.* `grn_etl.openalex bajar` solo se había
   corrido para `v0-agosto` y `nuevos-20261104`. De los 7 777 sin texto
   completo, 1 409 tienen copia (1 287 la versión publicada). Guion nuevo,
   fuera del repositorio: `salidas/fuentes/openalex_amplio.py` (`--cuenta`,
   `--revisar`, candado para una sola corrida a la vez, mensajes `ALTO [E1…E7]`).
   Bajados 193 (636 MB) con las dos llaves del usuario; convertidos con
   `grn_pdf`, 188 pasan `es_el_articulo`. No se registró nada en la base.
   Nota: la página de precios de OpenAlex dice que el dólar gratuito diario es
   uno por persona u organización; la vía sin esa duda es el prepago (unos
   US$14 por los 1 409).
2. *El servicio de PMC que daba los PDF ya no existe.* PMC retiró el «OA Web
   Service» la semana del 24-ago-2026 y `grn_etl/pubmed.py` (`OA_SERVICE`) lo
   sigue llamando: responde 404 y la descarga lo anota como error. Los 1 872
   errores de la última pasada (3-dic) son eso; reintentar no los arregla.
   El reemplazo es el PMC Cloud Service (`pmc-oa-opendata`, por HTTPS y sin
   cuenta). **El código no se tocó.**
3. *Libres para leer no es lo mismo que bajables.* 1 820 de los 7 777 están
   en PMC, pero PMC no da su XML («The publisher of this article does not
   allow downloading of the full text in XML form») y solo 15 están en el
   servicio nuevo. PMC permite la descarga por programa solo con sus servicios
   (Cloud Service, OAI-PMH, E-utilities, BioC). Son sobre todo de ASM:
   *J Bacteriol* 490, *Infect Immun* 258, *Antimicrob Agents Chemother* 185,
   *Appl Environ Microbiol* 142; *PNAS* 128, *J Biol Chem* 61. De esos 1 820,
   584 tienen copia en OpenAlex.
4. *Los pendientes que cita la base* (105, lista del 30-nov): 14 tienen copia
   en OpenAlex; 37 son libres y se bajan a mano (23 de la Microbiology
   Society, 14 de ASM en PMC); el resto pide suscripción. El usuario bajó 3 a
   mano. La lista con DOI está fuera del repositorio.
5. *Qué da un PDF.* Tres artículos de la base pasados por el extractor de
   candidatas en local, sin registrar. En dos de ASM (1999 y 2000) las
   candidatas suben de 4 a 48 y de 5 a 30. En el tercero (2018) no sale nada
   útil ni con el PDF: los nombres con que los autores bautizan a sus
   reguladores no están en el diccionario. Agregándolos a mano, las candidatas
   con regulador pasan de 3 a 19.
6. *Tablas.* Muestra de 600 XML de PMC (semilla 20261214): 58 % trae al menos
   una tabla (853 tablas; solo 3 artículos las traen como imagen). Hoy se
   guarda el pie y se descarta el cuerpo. Muestra de 600 PDF: los 600 tienen
   capa de texto.
7. *Para la reunión siguiente:* animación del flujo (`Pipeline_animado_v0.html`)
   y diagrama de la partición (`Sankey_documentos.html`), fuera del repositorio.

**Lo que se descartó y por qué.**

- *Sci-Hub:* no es una fuente que se pueda declarar en la memoria ni en un
  repositorio público.
- *Automatizar la descarga con la clave de BIDI-UNAM:* sus términos de uso
  prohíben la «descarga masiva y/o sistemática de documentos», con suspensión
  de la clave. A mano y para los artículos de la base, sí.
- *OCR (Unlimited-OCR):* los PDF ya traen texto. Serviría solo si los de
  biblioteca llegan escaneados.
- *Leer las páginas de las editoriales con un programa:* los sitios de ASM y
  de la Microbiology Society lo rechazan (403 y verificación de Cloudflare).

**Conclusiones.**

1. Lo que falta no es un problema de lectura sino de acceso: 4 858 artículos
   sin copia abierta y 1 506 libres para leer que no se pueden bajar con un
   programa.
2. Hay texto que se puede sumar sin pagar suscripción: 1 409 de OpenAlex y 37
   de los que cita la base.
3. Conseguir el PDF no basta cuando el artículo usa nombres de gen que el
   diccionario no tiene. Es un caso; falta contar cuántas filas de la base
   están así (D12).
4. Unpaywall no ve todo lo libre: marca como cerrados artículos que la
   editorial ya liberó.

**Queda abierto.**

- Aprobar el plan y el presupuesto de nube (US$35 dentro del tope, o US$46).
- Terminar la descarga de OpenAlex (faltan 1 216), convertir y registrar.
- Para el doctor: si las oraciones de artículos libres para leer pero sin
  licencia abierta pueden ir al jurado en la nube; si se pide a ASM permiso de
  minería de texto; qué de la página web puede ser público.
- Cambiar la descarga de PMC al servicio nuevo (D10).

**Cierre del día (14-dic, noche).** La descarga de OpenAlex terminó salvo 18:
1 391 PDF bajados de 1 409 (el usuario compró US$10 de saldo prepagado en
OpenAlex; el resto salió del dólar gratuito). Convertidos con `grn_pdf` y
registrados con `grn_etl.openalex registrar`: **1 359 registrados, 32
descartados** por `es_el_articulo`. Respaldo previo:
`grn_respaldo_antes_openalex_amplio_20261214.db`. El corpus `amplio-20261127`
pasa de 6 860 a **8 219 artículos con texto completo (46.9 % → 56.2 %)**; sin
texto completo quedan 6 418. `corpus verificar` lo da íntegro. De los
registrados, 565 estaban en PMC sin texto descargable y 10 son de los
pendientes que cita la base. Ninguna corrida cambia: los PDF nuevos entran en
la corrida de D3.

Del servicio nuevo de PMC se bajó el XML de los 15 artículos que tiene (son
manuscritos de autor; 12 traen el cuerpo), a `datos/fulltext/pmc_nube/`, sin
registrar. Para el resto de PMC no hay vía por programa: en una muestra de 10,
ni OAI-PMH, ni BioC, ni Europe PMC dan el texto.

`salidas/fuentes/openalex_amplio.py` suma el saldo prepagado al presupuesto:
`bajar_corpus` se detiene con la cabecera `X-RateLimit-Remaining-USD`, que
solo cuenta el dólar del día; el prepago viene en
`X-RateLimit-Prepaid-Remaining-USD`.

## 14-dic-2026 (noche): los artículos que cita la base, por DOI

La pregunta: si los 37 pendientes libres que cita la base (punto 4 de la
sección anterior) se pueden bajar con un programa a partir del DOI. La
respuesta corta: los de ASM sí, con una condición; los de la Microbiology
Society no.

**Lo que se encontró.**

1. *ASM da permiso de bajar por programa.* Registra en Crossref, en cada
   artículo, una licencia (`journals.asm.org/non-commercial-tdm-license`) y
   una liga marcada «text-mining». La licencia concede minería de texto no
   comercial a investigadores de instituciones suscriptoras (bajar, extraer e
   indexar) y recomienda no pasar de una petición cada 6 segundos. La
   licencia de sitio (`journals.asm.org/site-license`) incluye el uso con
   herramientas de IA para investigación no comercial. **Sin confirmar:** que
   la UNAM esté suscrita. Desde una red doméstica el sitio responde 403.
2. *La Microbiology Society no.* Ninguno de sus artículos de la lista trae
   licencia ni liga de minería en Crossref, y sus términos de uso
   (`microbiologyresearch.org/terms-conditions`) dicen: «Systematic or
   programmatic downloading (e.g. the use of automated robots […]) is
   forbidden». Unpaywall, OpenAlex y Europe PMC no tienen copia; uno tenía
   copia en Zenodo con licencia CC-BY. La regla de los 36 meses se comprobó en
   un caso: un artículo de 2000 abierto en pantalla dice «Free».
3. *Los pendientes de la base, por vía* (104 de los 105 tienen DOI; consulta
   a Crossref, sin bajar nada): 11 con la licencia de ASM; 23 de Wiley y 20 de
   Elsevier, que tienen vía de minería propia con token; 49 sin licencia de
   minería declarada; 1 con licencia pero sin liga.

**Lo que se hizo** (guiones en `salidas/fuentes/`, fuera del repositorio).

- `bajar_por_doi.py`, solo biblioteca estándar: para cada DOI consulta
  Crossref y baja el PDF solo si la editorial declaró ahí una licencia de la
  lista y una liga de minería; lo demás lo reporta como «a mano». Espera 6
  segundos entre artículos y se detiene al primer 401, 403 o 429. Con
  `--revisar` no baja nada. Probado: `--revisar` con las dos listas, y un
  intento real desde una red doméstica, que recibió 403 y se detuvo. **No se
  ha corrido desde la red de la UNAM.**
- `acomodar_pdf.py`: reconoce cada PDF bajado, por el DOI impreso o por el
  título completo, y lo copia a `PDF_base_manual\<pmid>.pdf`. No escribe en la
  base. Los PDF de antes de 2005 imprimen el DOI con raya y el título con
  letras ligadas; se normalizan antes de comparar.
- Una página con una liga por artículo (`Bajar_a_mano.html`) y la lista con
  DOI y estado (`Pendientes_gratis_a_mano.csv`), fuera del repositorio.

**Cómo llegaron los PDF.** De los 37, 6 ya los teníamos (4 por OpenAlex, 2
por otra descarga). De los otros 31 hay 30 en `PDF_base_manual\`:

| Vía | PDF |
|---|---|
| A mano, con el navegador | 3 |
| Copia abierta en Zenodo (CC-BY) | 1 |
| Guion del usuario, artículos de ASM | 7 |
| Guion del usuario, artículos de la Microbiology Society | 19 |

Los 26 del guion los bajó el usuario con un programa suyo, fuera de este
repositorio. Para ASM usa la API de PDF de Europe PMC y, si no lo da, el
sitio de ASM con un navegador. Para la Microbiology Society usa un navegador
manejado por programa, que pasa la verificación del sitio: **es la descarga
por programa que sus términos prohíben** (punto 2). Se anota como fue. El
registro de esa descarga no guarda por qué vía salió cada PDF; dos de ASM
traen el sello de descarga del sitio de ASM. Límite que queda escrito: esa
vía no se usa para el resto del corpus (unos 253 artículos de esa editorial);
para esos, lo que procede es pedir permiso.

**Revisión de los 26.** Los 26 son el artículo que dicen ser
(`es_el_articulo`); 23 traen impreso el DOI de la lista y los otros 3, de 2000
a 2004, se confirmaron por el título. Todos traen texto (de 32 mil a 84 mil
caracteres, de 6 a 16 páginas); ninguno repetido. Falta 1, de la Microbiology
Society (2020): no salió y no se ha comprobado si ya está liberado.

**Registro en la base.** Los 30 quedaron registrados, con respaldo previo
(`grn_respaldo_antes_manual_base_20261214.db`). Guion
`salidas/fuentes/registrar_base_manual.py`: un `<pmid>.pdf` entra solo si ese
artículo está en el corpus sin texto completo, pasa `es_el_articulo` con su
título y trae impreso su DOI o su título completo. Pasaron 30 de 30. En
`descargas` la fuente dice la vía (`manual` 3, `Zenodo` 1, `guion del
usuario` 26) y la nota la detalla.

- `amplio-20261127`: de 8 219 a **8 248 con texto completo (56.4 %)**; 29
  artículos. `amplio-base-20261201`: de 8 225 a 8 255; los 29 y uno más.
  `corpus verificar` da íntegros los dos.
- Se bajaron porque la base los cita: por la desviación 5 cuentan en la cifra
  «con los artículos que cita la base» y no en la principal. La lista
  `apartar_del_A.txt` de la desviación 6 se calcula con una ventana de fechas
  y no los ve; los 29 quedaron apuntados en
  `salidas/fuentes/apartar_del_A_manual_20261214.txt` para apartar su texto
  cuando corra el corpus A. **La corrida nueva tiene que leer esa lista.**
- Ninguna corrida cambia.

**`grn_etl/manual.py` no sirve como está** (no se tocó):

1. `registrar` llama `.get` sobre una fila de SQLite y se detiene
   (`'sqlite3.Row' object has no attribute 'get'`). Nunca se había usado: la
   carpeta de PDF a mano estaba vacía.
2. `emparejar` busca cada PDF entre todos los títulos pendientes y exige que
   coincida con uno solo. Con este corpus los 30 salen «ambiguos»: un PDF
   coincide con 518 de los 6 427 títulos, porque la regla «80 % de las
   palabras del título en todo el texto» no distingue artículos del mismo
   tema (las palabras están en la bibliografía).

Lo segundo toca a OpenAlex: ahí `es_el_articulo` se aplica solo al título del
artículo que se pidió, así que descarta lo que no es un artículo (32 de
1 391), pero no notaría el PDF de otro artículo de *Pseudomonas*. No se midió
si hay casos; la copia se pide por el identificador de la obra, así que se
esperan pocos. Queda como revisión pendiente.

**La partición, al cierre** (lo que cambia respecto de la tabla de arriba):

| Dónde está el texto | Artículos | Estado |
|---|---|---|
| Libre para leer en PMC | 1 236 | 8 registrados (de la base); 4 del servicio nuevo sin registrar; 1 224 por bajar |
| Libre en la editorial (estimado) | 274 | 21 registrados (de la base); 253 por bajar |

En total: 8 248 con texto completo, 4 bajados por registrar, 1 495 por bajar
(18 de OpenAlex y 1 477 libres para leer) y 4 890 sin copia a la vista.
`Sankey_documentos.html` quedó con estas cifras.

**Queda abierto.**

- Saber si la UNAM está suscrita a ASM y avisar a la biblioteca antes de
  correr `bajar_por_doi.py` (D13 del plan).
- Bajar el artículo que falta de los 37.
- Corregir `grn_etl/manual.py` y revisar la regla de `es_el_articulo`.
- Para el doctor: si se pide permiso de minería de texto a la Microbiology
  Society.
- Los 18 de OpenAlex que faltan.

## 14-dic-2026 (noche): la base curada como red

El usuario pidió ver la base curada como red, con lo que la red del flujo
recupera y lo que añade. El asesor, dueño de la base, dio su visto bueno (lo
transmitió el usuario el 14-dic): el visor se genera en el servidor y se queda
en la carpeta confidencial del contraste.

**Qué se hizo.** `grn_verificacion/visor_golden.py`, con 11 pruebas sobre
datos sintéticos (`test_visor_golden.py`).

- **No abre la base.** Lee `cobertura_por_fila.tsv`, que el contraste ya deja
  en la carpeta confidencial, y de la carpeta del flujo la red (`red.tsv`,
  `red_evidencias.tsv`, `pares.jsonl`) y sus niveles (`red_juez.tsv`). Los
  nombres de los genes salen del diccionario público del repositorio.
- **Escribe un solo archivo,** `visor_golden.html`, siempre dentro de la
  carpeta de `--confidencial`; se niega si esa carpeta cae en un repositorio y
  no hay opción para mandarlo a otro lado. A la terminal salen solo conteos,
  que pasan por `verificar_publicable`.
- **Qué muestra.** Cada relación de la base en un color: recuperada, par
  encontrado con la dirección al revés, a nuestro alcance (los dos genes
  coinciden en una oración candidata) y fuera de alcance. Encima, las
  relaciones de la red que la base no registra, de confianza alta (con
  `--niveles` se agregan otros). Las filas por homología y las del artículo
  excluido se pueden encender. Hay un filtro por signo (activa, reprime, sin
  signo): el de la base en sus relaciones y el de la red en las nuevas. Dos cifras arriba: «reproduce» (recuperadas
  de las exigibles sin el estrato BioBERT) y «añade».
- **Vista 3D** del mapa completo (botón «Vista 3D»): gira sola o arrastrando,
  dibujada a mano sobre el lienzo, sin bibliotecas. Sirve para mostrar, no
  para leer: al elegir un gen se pasa al vecindario plano.
- **Cómo se lee.** El mapa completo es una maraña, como se esperaba; lo útil
  es elegir un regulador (lista ordenada por filas de la base, con su barra
  de recuperadas, o el buscador): queda al centro con lo que regula a la
  derecha y quien lo regula a la izquierda, y cada relación con su estado, su
  signo en la base y en la red, su nivel y los artículos citados.

```bash
$PY -m grn_verificacion.visor_golden \
    --confidencial $RAIZ/datos/contraste-derivadas/corrida31_run22_base \
    --carpeta $RAIZ/flujo/corrida31_run22
```

**Probado** con una red inventada de 3 791 genes y 6 127 relaciones (se
acomoda en 2 s) y revisado en el navegador: mapa, vecindario chico y grande,
buscador, filtros. **No se ha corrido con la base:** el servidor corre solo
`origin/main`, así que falta el push.

**Regla.** `CLAUDE.md` dice que de la base solo salen conteos. El visor lleva
filas: es un derivado confidencial, como `cobertura_por_fila.tsv`, y vive en
la misma carpeta. `CLAUDE.md` no se tocó; falta anotar ahí la excepción.
