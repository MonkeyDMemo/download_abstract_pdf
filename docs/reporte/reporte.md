# Memoria técnica: red de regulación génica de *P. aeruginosa* PAO1 extraída de la literatura

<!-- portada
subtitulo: Memoria técnica del servicio social
encabezado: Memoria técnica · GRN de P. aeruginosa PAO1 desde la literatura
autor: Guillermo Resendiz
asesor: Dr. Edgardo Galán-Vásquez
institucion: IIMAS, UNAM
version: v0.9 (borrador) · 1-dic-2026
-->

## Ficha técnica

| Campo | Valor |
|---|---|
| Objetivo | Extraer relaciones regulador → blanco (dirección y signo) de PubMed y PMC, cada una con su oración de evidencia, y medir su calidad |
| Organismo | *P. aeruginosa* PAO1, identificadores locus tag `PA####` |
| Corpus | v0-agosto: 2,361 artículos; 2,354 con resumen; 959 con XML JATS de PMC; 1,013 PDF abiertos (PMC, Europe PMC, Unpaywall y OpenAlex) convertidos a texto; 1,695 con texto completo y 666 solo con resumen. Corpus amplio (`amplio-20261127`, 1-dic): 14,637 artículos (agosto más la búsqueda amplia del tema en PubMed); 5,639 con XML, 1,153 solo con PDF y 7,845 solo con resumen |
| Diccionario | 5,642 genes (RefSeq, KEGG, UniProt); 572 marcados como factor de transcripción (FT). Capa aparte de 266 nombres de gen de la exportación pública de operones de PGD |
| Operones | 4 fuentes (PGD, ODB, BioCyc, CDBProm) y un catálogo maestro |
| Clasificador | BioBERT heredado, ajustado en *E. coli*; macro-F1 0.9335 en su prueba sin fuga |
| Salida principal | `red.tsv` oficial (corrida 4, congelada): 8,827 aristas y 1,809 nodos (`nodos.tsv`, `red.graphml`, `manifiesto.json`). Red más reciente (corrida 29, con todo el texto y la capa de nombres): 13,065 aristas y 2,365 nodos, con el juicio del jurado y un nivel de confianza por arista. Red del corpus amplio (corrida 31): 17,982 aristas y 2,901 nodos; 2,754 de confianza alta y 2,743 sin juicio |
| Referencias para evaluar | base curada del laboratorio (5,584 filas; 2,077 exigibles), muestra ciega (tanda 1: 198 de desarrollo; tanda 2: 100 de prueba), patrón de oro (190), CollecTF (333 pares) |
| Núcleo | Python ≥ 3.8, solo biblioteca estándar, SQLite |
| Entornos aparte | `.venv` (torch, transformers) para BioBERT; `.venv-nlp` (spaCy) para la sintaxis; `.venv-pdf` (PyMuPDF) para el texto de los PDF; `.venv-ouroboros` (Strands): Ollama en el servidor y Amazon Bedrock desde la laptop |
| Pruebas | 2,153 en la raíz, 540 en `etapa2/` y 395 en `grn_ouroboros/` |
| Estado al 1-dic | recall dirigido contra la base curada: 41.2 % (corrida 4) → 50.8 % (corrida 29) → **55.6 % (corrida 31, corpus amplio)**, con techo de 62.7 %. El agente curador sumado a la corrida 29 también da 55.6 % (exploratorio; no se ha corrido sobre el corpus amplio). Confianza alta: 2,516 aristas en la corrida 29 (548 de las 1,560 filas, 35.1 %) y 2,754 en la 31. Jurado de subagentes en la tanda 2: 75.0 % de precisión, retiene 84.6 %. Tanda 3 (100 relaciones del agente curador) con el experto. Nube: unos US$66.4 de un tope de US$67 |

## 1. Objetivo y alcance

**Objetivo.** Automatizar la primera lectura de la curación: el sistema propone
pares regulador → blanco con su evidencia y un anotador experto los revisa.

**Dentro del servicio social:**

- pasos 0 a 3 del pipeline: ETL, bronce, clasificación y red;
- contraste contra la base curada;
- precisión medida con una muestra ciega en dos tandas: desarrollo (198) y
  prueba (100);
- texto de los PDF abiertos de los artículos sin XML;
- Ouroboros, un juez LLM que marca la red: el agente local v0 y el jurado v1
  de tres agentes en la nube;
- mejoras de cobertura en noviembre: más texto completo, la capa de nombres
  de gen y los niveles de confianza, cada una con su regla escrita antes de
  medir (`docs/protocolo-mejoras-nov.md`).

**Exploratorio, para la tesis:** el agente curador, que lee el artículo
entero (sección 7). Sus cifras se reportan aparte; la red oficial no
depende de él.

**Fuera (tesis):** LLM sobre el residuo del clasificador, material
suplementario, ajuste fino del juez (LoRA), agentes con herramientas y puerta
de decisión, otros organismos.

## 2. Arquitectura

<!-- figura: panorama | Figura 1. Pipeline completo: fuentes, pasos 0 a 4 y las dos evaluaciones. El jurado (Ouroboros) da a cada arista un nivel de confianza y no filtra la red. -->
```mermaid
flowchart TB
  PM["PubMed<br/>resúmenes"]:::fuente
  PMC["PMC y Unpaywall<br/>texto completo: XML y PDF"]:::fuente
  DB[("Paso 0 · ETL<br/>grn.db: 2,361 artículos")]:::paso
  DIC["Diccionario de genes<br/>y operones de PAO1"]:::fuente
  OC["Paso 1 · Bronce<br/>29,659 oraciones candidatas"]:::paso
  BB["Paso 2 · Clasificación<br/>BioBERT entrenado en E. coli"]:::paso
  RED["Paso 3 · Red<br/>8,827 aristas con su evidencia"]:::paso
  CUR["Evaluación A<br/>contraste con la base curada"]:::ev
  CIEGA["Evaluación B<br/>muestra ciega con experto"]:::ev
  OU["Paso 4 · Jurado Ouroboros<br/>3 agentes: nivel por arista, no filtra"]:::expl
  PM --> DB
  PMC --> DB
  DB --> OC
  DIC --> OC
  OC --> BB --> RED
  RED --> CUR
  RED --> CIEGA
  RED -.-> OU
  OU -. "concordancia" .-> CIEGA
  classDef fuente fill:#F6F6FA,stroke:#9A9AB0,color:#1F2133
  classDef paso fill:#EFEBFC,stroke:#7A6BD1,color:#1F2133
  classDef ev fill:#E8F6EE,stroke:#3E9B6A,color:#1F2133
  classDef expl fill:#FFF6E5,stroke:#C8962E,stroke-dasharray:5 3,color:#1F2133
```

| Módulo | Función |
|---|---|
| `cli.py`, `grn_etl/` | paso 0: consultas, descarga de resúmenes y texto completo, esquema SQLite |
| `grn_bronce/` | paso 1: menciones, oraciones candidatas, sintaxis opcional |
| `grn_operones/` | base de operones y catálogo maestro |
| `etapa2/` | clasificador heredado (congelado), patrón de oro, evaluadores |
| `grn_verificacion/` | puente al BioBERT, capa, evaluación, contraste, muestra ciega, precisión ciega, concordancia |
| `grn_red/` | paso 3: consolidación con reglas como parámetros, paquete de la red |
| `grn_comun/` | huellas SHA-256, procesos hijos |
| `flujo.py` | encadena los pasos, idempotente por huella |
| `servidor.py`, `web/index.html` | tablero local: ETL, pipeline, revisión |
| `revision.py`, `revision_portatil.py` | anotación ciega y página portátil para el experto |
| `grn_pdf/` | texto de los PDF (PyMuPDF, en `.venv-pdf`), con el formato del XML |
| `grn_ouroboros/` | juez LLM (Strands): Qwen3-8B en Ollama (servidor) o modelos abiertos en Bedrock (laptop), con candado de modelo y tope de gasto |
| `grn_verificacion/juez.py` | paso `juez` del flujo: hoja para el agente, unión de su veredicto con la red y nivel de confianza |
| `grn_verificacion/jurado.py` | votos del jurado y barrido del umbral |
| `visor_red.py` | visor HTML autocontenido de una red, con su evidencia y el veredicto del agente |

<!-- figura: donde | Figura 2. Dónde corre cada parte y qué viaja entre máquinas. De la base curada solo salen conteos; a la nube, solo oraciones públicas. -->
```mermaid
flowchart TB
  subgraph L["Laptop"]
    direction TB
    COD["Código y pruebas"]:::paso
    FLU["flujo.py y tablero"]:::paso
  end
  subgraph G["GitHub · público"]
    direction TB
    REPO["Código, documentos<br/>y cifras agregadas"]:::fuente
  end
  subgraph S["Servidor del laboratorio · GPU"]
    direction TB
    CONF["Base curada y contraste<br/>confidencial"]:::ev
    OLL["Ollama y Ouroboros v0"]:::expl
    RESP["Respaldos de las tandas"]:::ev
  end
  subgraph N["Amazon Bedrock · nube"]
    direction TB
    JUR["Jurado de 3 agentes<br/>gpt-oss-120b, gpt-oss-20b, Qwen3-235B"]:::expl
  end
  L -- "solo oraciones públicas" --> N
  L -- "git push" --> G
  G -- "git pull --ff-only" --> S
  S -- "solo conteos" --> L
  classDef fuente fill:#F6F6FA,stroke:#9A9AB0,color:#1F2133
  classDef paso fill:#EFEBFC,stroke:#7A6BD1,color:#1F2133
  classDef ev fill:#E8F6EE,stroke:#3E9B6A,color:#1F2133
  classDef expl fill:#FFF6E5,stroke:#C8962E,stroke-dasharray:5 3,color:#1F2133
```

## 3. Cronología: cómo se construyó

<!-- figura: cronologia | Figura 3. Fases de construcción, agosto a diciembre de 2026. -->
```mermaid
timeline
  title Construcción del pipeline, 2026
  Agosto : F0 · ETL idempotente : F1 · Auditoría del BioBERT heredado, partición sin fuga, patrón de oro y diccionario
  Septiembre : F2 · Paso 1, bronce de punta a punta, precisión 44 % : F3 · Operones y vocabularios, corridas 2 a 4
  Octubre 1-16 : F4 · flujo.py integrado y tablero : F5 · BioBERT reentrenado con la base curada, v1
  Octubre 17-31 : F5 · v2, decisión g : F6 · Contraste y muestra ciega, tanda 1 : F7 · Ouroboros v0 y prompt congelado : F8 · Tanda 2 en anotación
  Noviembre 1-4 : F9 · Tanda 2 a la mitad, artículos nuevos, agente en el flujo y visor
  Noviembre 5 : F10 · Jurado de agentes, texto de los PDF y red con niveles de confianza
  Noviembre 6-25 : F11 · OpenAlex y reintentos, corridas 25 y 27, dónde está el límite
  Noviembre 25-27 : F12 · Agente curador, capa de nombres, corrida 29
  Nov 28 - Dic 1 : F13 · Jurado de subagentes y servidor MCP : Corpus amplio, corrida 31
```

| Fase | Fechas | Qué se agregó | Por qué | Resultado |
|---|---|---|---|---|
| F0 · ETL | 17–18 ago | Descarga de PubMed y PMC con estado en SQLite; un documento por PMID, ligado N–N a las consultas | Las consultas se solapan y NCBI limita por IP | 6 consultas: 2,361 descargas en vez de 5,331; 349 pruebas |
| F1 · Auditoría del modelo | 19–27 ago | `particionar.py` (por artículo y ventana); patrón de oro de 190 relaciones; auditoría de signo (198 oraciones); diccionario de PAO1; CollecTF como referencia externa | El macro-F1 de 0.8721 medía memorización: 73.9 % de la prueba ya se había visto | Sin fuga: 0.9335. Quitar 4 genes que chocan con palabras del inglés eliminó 189 aristas, todas falsas |
| F2 · Bronce | 3–11 sep | Paso 1: segmentación, menciones, oraciones candidatas, todo persistido en tablas | Separar el «dónde» (paso 1) del «qué afirma» (paso 2) | 29,659 candidatas en 1 min 20 s; techo sobre el oro: 149/176 (84.7 %); precisión del bronce: 22/50 (44.0 %) |
| F3 · Operones y vocabularios | 17–28 sep | Operón como mención y su expansión a locus; `regulation` fuera de funciones; `virulence` partida en tres; 4 fuentes de operones; huellas e idempotencia del paso 1 | El texto dice `mexEF-oprN` y el grafo necesita PA2493–PA2495 | Corrida 4 (método v4), la vigente |
| F4 · Flujo integrado | 2–13 oct | `flujo.py` de punta a punta, la capa y la pestaña Pipeline; ETL por tramos de fecha | Correr todo con un comando y reanudar | 72,969 pares clasificados (81.8 % reutilizados); `esearch` limitado a 10,000 resuelto por año |
| F5 · BioBERT v1 y v2 | 9–21 oct | `reentrenar.py` en el servidor: BioBERT ajustado con la base curada (v1; v2 sin pesos de clase) | Probar si datos de PAO1 superan al modelo de *E. coli* | Ninguna versión lo supera: queda el de *E. coli* (decisión g) |
| F6 · Evaluación | 22–24 oct | `cli muestra` (sorteo), rúbrica, contraste con exigibles y techo, tanda 1 anotada, protocolo de la tanda 2 con huellas, signo como parámetro | Medir precisión y recall con un diseño que no permita ajustar después | Precisión 53.0 % → 61.3 %; recall dirigido 41.2 % |
| F7 · Ouroboros v0 | 24–27 oct | Juez LLM con Strands y Qwen3-8B en Ollama; calibración; tanda 1 con 3 configuraciones; prompt congelado; tanda 2 corrida | Explorar un filtro automático antes del experto | Filtro: 94.3 % de precisión (66/70) en la principal |
| F8 · Cierre | 23–30 oct | Página portátil de revisión (ceguera y tiempo por tramo), portada del tablero, desviación 1, esta memoria | Que el experto anote sin ver predicciones y que el proyecto se entienda | Tanda 2 en anotación (50/200 al 30-oct) |
| F9 · Prueba e integración | 1–4 nov | Tanda 2 medida a la mitad (enmienda 4); descarga de artículos nuevos con su protocolo; Ouroboros como paso `juez` del flujo; visor de la red | Probar lo construido sobre datos que no se usaron para desarrollarlo, y verlo de punta a punta | La red mejora al bronce también en prueba; el agente filtra mejor que la red; 40 artículos nuevos corridos de punta a punta |
| F10 · Jurado y texto completo | 4–5 nov | Proveedor Bedrock con candado de modelo y tope de gasto; Qwen3-235B solo (enmienda 5); tanda 2 cerrada en 100 (desviación 2); jurado de 3 agentes (enmienda 6); conversor de PDF; corrida 20 con PDF; jurado sobre la red y niveles de confianza | Subir precisión y cobertura sin más anotación experta | El jurado cumple su regla: 72.9 % con 89.7 % de retención; recall dirigido 44.2 %; 1,829 aristas de confianza alta |
| F11 · Más texto y el límite | 6–25 nov | PDF por OpenAlex (corrida 25); reintento de descargas (corrida 27); jurado por herencia (solo lo nuevo); reglas de dirección y signo con el jurado; conteos de dónde está lo que falta (`cobertura_articulo`, `cli tablas`) | Subir la cobertura con más texto y saber qué la limita | Recall dirigido 46.9 % y 47.2 %. Voltear flechas y poner signo con el jurado no mejoran; las tablas explican 6 de cada 100 filas que faltan |
| F12 · Agente curador y nombres | 25–27 nov | Lector por artículo con Strands (dos modelos, citas comprobadas por programa); capa de 266 nombres de gen; segundo reintento (288 PDF); corrida 29 | Recuperar relaciones repartidas en el artículo y genes que el diccionario no nombraba | Corrida 29: 50.8 %. Con el agente: 55.6 %, y 128 filas más con el signo correcto |
| F13 · Subagentes, MCP y corpus amplio | 28 nov–1 dic | Jurado de subagentes (v3) y servidor MCP; jurado completo de la corrida 29; búsqueda amplia del tema en PubMed (14,516 artículos) y, aparte, los artículos que cita la base; corridas 31 y 32 | Dar un nivel a toda la red y traer el texto que faltaba, sin elegir artículos con la base | Corrida 31: 55.6 % y techo de 62.7 %; 4,917 aristas nuevas, de las que el jurado confirma el 16 % de las que juzgó |

**Incidentes con efecto en el diseño:**

- **10-sep.** Un `grep -rn` desde la raíz entró a `datos/validacion/`. Se
  agregaron guardas de contaminación (`test_contaminacion.py`) y la regla de
  buscar solo con herramientas acotadas.
- **23-oct.** Se corrió en el servidor código de ramas sin revisar. Las cifras
  coincidieron, pero se fijó la regla: en el servidor solo corre `origin/main`
  tras `git pull --ff-only`.
- **30-oct.** Una sesión de Claude vio un respaldo parcial de la tanda 2. Se
  registró como desviación 1 (anexo B).
- **5-nov.** La primera región de Bedrock (us-east-1) no ofrecía el modelo. Se
  corrigió con una fe de erratas antes de correr cualquier hoja.
- **5-nov.** El nivel de confianza contaba como «alta» las aristas que el
  jurado voltea. Se corrigió antes de reportarlo: van al nivel «al revés».
- **25-nov.** Se dijo que lo que falta estaba en tablas; medido, son 6 de
  cada 100 filas. Se corrigió en todo el material.
- **27-nov.** El plan proponía ampliar el diccionario desde Pseudomonas
  Genome DB, que es una vía cerrada por regla del proyecto (desafío de
  Cloudflare y `robots.txt`). Se usó en su lugar la exportación pública de su
  curador.
- **30-nov.** Para probar un juez mayor se agregó DeepSeek-V3.2 a la lista
  blanca sin que el modelo estuviera aprobado por nombre. Una revisión
  externa lo señaló; la prueba salió negativa y la lista se cerró otra vez
  el mismo día (solo Qwen y gpt-oss).
- **1-dic.** La laptop se reinició sola a media corrida 31. Se retomó desde
  la caché, sin repetir la clasificación; un proceso largo no debe depender
  de una sola máquina sin respaldo.

## 4. Metodología por etapa

### 4.1 Paso 0 · ETL

- **Fuentes:** E-utilities (`esearch`, `efetch`) para los resúmenes; XML JATS
  de PMC para el texto completo; PDF de PMC OA o Unpaywall si no hay XML.
- **Modelo de datos:** SQLite `datos/grn.db` con 5 tablas: `consultas`,
  `ejecuciones`, `documentos` (único por PMID), `consulta_documento` (N–N) y
  `descargas` (estado del texto completo por PMID y tipo).
- **Idempotencia:** no se baja dos veces un PMID ni su texto completo; una
  corrida interrumpida se retoma.
- **Límites de NCBI:** 3 peticiones/s sin API key y 10 con ella. `esearch`
  entrega como máximo 10,000 resultados por consulta, así que las consultas
  grandes se parten por año.
- **PDF abiertos (5-nov):** se buscaron para los 1,279 artículos sin texto
  completo: 157 nuevos, 667 sin copia abierta y 455 con el servicio de PMC
  caído (por reintentar). Hay 341 PDF en total.
- **Comandos:** `cli.py query add`, `run`, `fulltext --tipo xml|pdf`,
  `estado`, `export`.

### 4.2 Texto de los PDF

- **Qué hace:** `grn_pdf` convierte cada PDF a texto con el mismo formato que
  el XML (secciones y párrafos), con PyMuPDF en `.venv-pdf`, fuera del núcleo.
- **Validación:** en los 96 artículos que tienen PDF y XML, el texto del PDF
  recupera el 96.8 % de las oraciones del XML (mediana por artículo, 98.9 %)
  y el 97.6 % de las oraciones candidatas. El ruido, oraciones que no están en
  el XML, es 3.0 % (1.7 % en las candidatas). El peor artículo recupera el
  53 %.
- **En el bronce:** `--con-pdf` agrega el texto de los PDF de los artículos sin
  XML como otro método, en una corrida aparte (la 20). La corrida 4 y su red
  siguen congeladas.

### 4.3 Paso 1 · Bronce

- **Segmentación:** el texto (resumen y XML) se parte en unidades; se guardan
  todas (273,062), pasen o no el filtro, para que cambiar un umbral sea una
  consulta y no una relectura del corpus.
- **Menciones:** genes y operones con el diccionario (488,221 menciones; 95.1 %
  normalizadas a locus tag), además de disparadores (verbos de regulación),
  funciones biológicas, tipo de evidencia, contexto y organismo.
- **Oración candidata:** de 40 a 700 caracteres, con 2 a 8 genes distintos y
  fuera de las secciones excluidas. El tope de 8 descarta listas de genes.
- **Puntaje:** fórmula escrita a mano, sin calibrar; solo sirve para ordenar.
  Disparador entre los dos genes: 0.40 (en otra parte de la oración: 0.20);
  un solo FT: 0.20; evidencia: 0.15; pocos genes intercalados: hasta 0.15.
- **Signo sugerido:** el que dice el léxico del disparador. Va marcado como no
  verificado y no se usa aguas abajo.
- **Versión:** método `baseline-deterministico`, versión 4 (corrida 4). Cada
  corrida guarda las huellas de los recursos que leyó.
- **Con PDF:** la corrida 20 (`baseline-deterministico+pdf`) da 37,405
  oraciones candidatas: 8,278 salen de los PDF y las del XML son idénticas a
  las de la corrida 4.

### 4.4 Operones

- 4 fuentes: Pseudomonas Genome DB (vía el GitHub del laboratorio Greene), ODB,
  BioCyc y CDBProm (archivo local).
- Catálogo maestro como referencia; el bronce usa `operones_pao1.tsv`.
- El bronce guarda la mención tal como está escrita (`mexEF-oprN`) y, en otra
  columna, su expansión a locus (PA2493, PA2494, PA2495).

### 4.5 Paso 2 · Clasificación

- BioBERT heredado de `etapa2/`, ajustado en *E. coli*. Predice si la oración
  afirma una relación entre el par y de qué tipo: `activates`, `represses` o
  `regulates` (sin signo).
- `grn_verificacion/puente.py` marca los pares con el mismo formato del
  entrenamiento.
- Se reutiliza una predicción si coinciden el texto marcado y la huella de los
  pesos del checkpoint.
- Corre en `.venv` con torch y transformers.

### 4.6 Paso 3 · Red

`grn_red/consolidar.py` agrupa las predicciones por par. **Por omisión
reproduce `etapa2/red.py` byte por byte**; las reglas son parámetros:

| Parámetro | Valores | Por omisión |
|---|---|---|
| `autorregulacion` | `excluir`, `marcar` | `excluir` |
| `nivel_soporte` | columna `candidata` (1 artículo) o `soporte_multiple` (≥ 2) | sin columna |
| `operones` | `nodo`, `expandir` | `nodo` |
| `mayoria`, `umbrales`, `min_evidencias`, `min_articulos` | los de `red.py` | los de `red.py` |
| `signo_lexico`, `voto_articulo` | reglas de respaldo del signo | apagadas |

- **Perfil recomendado:** autorregulación marcada, nivel de soporte y operones
  expandidos. Sale a `red_recomendada.tsv` (10,592 aristas, 9,012 pares) y no
  toca `red.tsv`.
- **Paquete:** `nodos.tsv` (1,809 nodos), `red.graphml` y `manifiesto.json`.

### 4.7 Flujo e idempotencia

```
operones → bronce → pares → biobert → red → red_recomendada → sintaxis → capa → evaluar → paquete → juez
```

- `python flujo.py --corrida 4`; salidas en `salidas/flujo/corrida4_run22/`.
  La corrida 20, con PDF, sale a `salidas/flujo/corrida20_run22/`.
- El paso `juez` escribe la hoja para el agente y, cuando ya hay juicio, une
  el veredicto con la red; si no lo hay, dice qué falta correr.
- Cada paso se salta si no cambiaron sus entradas (incluido su código) ni sus
  salidas. `estado.json` se escribe después de cada paso: la corrida se reanuda.
- La sintaxis (spaCy) es opcional; sin `.venv-nlp` se marca como omitida.

## 5. Evaluación

<!-- figura: evaluacion | Figura 4. Diseño de la evaluación: contraste con la base curada y muestra ciega en dos tandas. -->
```mermaid
flowchart TB
  subgraph B["B · Muestra ciega (experto)"]
    direction TB
    POB["Oraciones candidatas<br/>sorteadas al azar"]:::fuente --> T1["Tanda 1 · desarrollo<br/>200 oraciones"]:::paso
    POB --> T2["Tanda 2 · prueba<br/>100 oraciones de otros artículos"]:::paso
    T1 --> M2["Se mide y se ajusta"]:::ev
    T2 --> M3["Se mide con todo congelado"]:::ev
  end
  subgraph A["A · Contraste con la base curada (servidor, confidencial)"]
    direction TB
    BASE[("Base curada<br/>5,584 relaciones")]:::fuente --> EXI["2,077 exigibles:<br/>sin homología ni el artículo excluido"]:::paso
    EXI --> EST["1,560 sin el estrato BioBERT:<br/>no se mide contra el propio modelo"]:::paso
    EST --> M1["Se compara con la red:<br/>cobertura, dirección y signo"]:::ev
  end
  classDef fuente fill:#F6F6FA,stroke:#9A9AB0,color:#1F2133
  classDef paso fill:#EFEBFC,stroke:#7A6BD1,color:#1F2133
  classDef ev fill:#E8F6EE,stroke:#3E9B6A,color:#1F2133
  classDef expl fill:#FFF6E5,stroke:#C8962E,stroke-dasharray:5 3,color:#1F2133
```

### 5.1 La base curada del laboratorio

- **Qué es:** relaciones regulatorias de PAO1 curadas a mano en el laboratorio
  del asesor. *Por completar con el asesor: quién la curó, en qué periodo y
  con qué criterios.*
- **Estructura:** 5,584 filas, 8 columnas: `Source`, `Target`, `Interaction`,
  `Reference`, `Source_Locus_id`, `Target_Locus_id`, `Origen`,
  `Contributions`. Vive solo en el servidor; aquí van conteos.
- **`Interaction`** codifica solo el signo: `+` 4,060 · `-` 598 · `?` 909 ·
  `d` 14 · ilegible 3.
- **`Origen`** dice en qué versión de la base está la fila: Histórica 4,824 ·
  BioBERT 544 · Ambos 216. Las de BioBERT las propuso el modelo del asesor,
  entrenado con la misma receta que el clasificador de la red.
- **`Reference`:** 309 PMIDs y 1 DOI. 2,850 filas (51 %) llevan la etiqueta
  de homología: la relación se infirió (p. ej., desde la cepa PA14) y el
  artículo citado no la reporta.
- **Locus:** 5,578 filas con los dos locus válidos; 3,006 locus distintos.

**Denominador exigible** (regla versionada en `grn_verificacion/contraste.py`):

| Paso | Filas |
|---|---|
| Filas con los dos locus válidos | 5,578 |
| − homología (el artículo citado no reporta la relación) | 2,850 |
| − filas que citan solo el artículo excluido (PMID B: sin XML; el bronce no lee PDF) | 651 |
| **Exigibles** | **2,077** |
| de ellas, con su artículo en el corpus | 1,562 (859 con XML, 703 solo resumen) |
| de ellas, sin el estrato BioBERT (cifra principal) | 1,560 (Histórica 1,359 + Ambos 201) |

### 5.2 Contraste con la base curada

- **Exigible:** ver la tabla anterior. Una fila que no es exigible no se le
  puede pedir a la red.
- **Estratos:** el recall se reporta por estrato de `Origen`. La cifra
  principal excluye las 517 exigibles de origen BioBERT: medir la red contra
  propuestas de un modelo con la misma receta es circular y sale alto por
  construcción.
- **Métricas:** recall dirigido, recall en cualquier dirección, orientación,
  signo (con y sin abstención), techo y candidatas nuevas.
- **Techo (regla a):** fracción de filas cuyos dos locus aparecen juntos en
  alguna oración candidata. Es el máximo que la red puede recuperar.
- **Intervalos:** IC 95 % de Wilson.
- **Dónde:** solo en el servidor (`grn_verificacion.cli contraste`); a la
  laptop baja `CONTRASTE.md` con conteos.

### 5.3 Muestra ciega

- **Unidad:** una oración candidata con su par, sin decir cuál es el regulador.
- **Sorteo:** `cli muestra` con semilla fija. Tanda 1: 200 ítems (198
  anotados). Tanda 2: 200 ítems de una población de 2,670, sin los PMIDs de la
  tanda 1; se miden los primeros 100, en el orden del sorteo (desviación 2).
- **Rúbrica** (`docs/rubrica-anotacion.md`): `relacion` (sí, no, dudoso),
  `direccion`, `signo`, `tipo` (directa, indirecta), `negada`, `especulativa`.
- **Ceguera:** la llave que liga ítem y predicción se guarda aparte. La tanda 2
  se anota en una página HTML autocontenida que no lleva ni llave, ni PMIDs, ni
  predicciones.
- **Métricas:** precisión (ítems con `relacion = si` y la dirección correcta,
  sobre los propuestos), retención de las verdaderas y diferencia pareada
  red − bronce con IC 95 %. En la tanda 2 también se mide el tiempo por ítem.

### 5.4 Curación experta para validar

La precisión depende del juicio de un anotador. Esta sección dice quién es,
cómo se preparó y qué tan confiable es su juicio.

- **Anotador principal:** licenciado en Biología (UNAM), con formación en
  genética y citogenética. No es especialista en regulación transcripcional
  bacteriana.

<!-- privado: anotador -->

- **Tarea:** juzgar lo que afirma la oración, con las etiquetas de la rúbrica.
  La rúbrica pide no usar conocimiento externo al texto, lo que reduce la
  dependencia de la especialidad.
- **Condiciones:** ciego a la hipótesis y a las predicciones; no sabe que su
  juicio se compara con el sistema; remunerado por hora.
- **Preparación:** la rúbrica (`docs/rubrica-anotacion.md`) y la guía
  (`docs/guia-anotacion.md`). **No hubo sesión de calibración** antes de
  ninguna tanda. Después de la tanda 1, la guía incorporó las fallas
  observadas: negación, mutantes que invierten el signo y relaciones de otro
  organismo.
- **Tanda 1:** 198/200 ítems, anotados en CSV y sin tiempo por ítem. Solo se
  normalizaron códigos (dirección vacía con `no` o `dudoso` → `ninguna`;
  signo `0` → `?`). Avisos de consistencia: 5 ítems `si` con `negada = si` y
  16 `si` o `dudoso` sin signo o sin tipo.
- **Tanda 2:** página HTML autocontenida (`revision_portatil.py`). Valida las
  combinaciones de la rúbrica antes de guardar, guarda en el navegador, mide el
  tiempo por tramo (los tramos de más de 15 min no se suman) y exporta CSV y
  respaldo. La anotación se cerró en 100 ítems (desviación 2).
- **Control de calidad:** una segunda anotadora revisa 50 ítems de la tanda 1
  (sorteados con semilla 20261024) para medir el acuerdo entre personas (κ por
  campo, exploratorio). Pendiente de entrega.
- **Limitaciones:** un solo anotador principal, sin calibración y sin
  especialidad en regulación bacteriana. El κ entre anotadores es la medida de
  su confiabilidad.

### 5.5 Controles contra sesgo

| Riesgo | Control |
|---|---|
| Fuga entre entrenamiento y prueba | `particionar.py` agrupa por artículo y ventana; rechaza la partición si queda fuga |
| Memorización de pares | estrato sin pares de entrenamiento; análisis de par visto contra no visto |
| Ajuste después de ver resultados | tanda 2 con protocolo, redes, prompt y corridas congelados con su huella antes de anotar |
| Sesgo del anotador | anotación ciega; página sin llave ni predicciones |
| Contaminación con la base curada | guardas en `test_contaminacion.py`; la base no sale del servidor |
| Ajustar el jurado viendo la prueba | diseñado solo con la tanda 1, congelado con huellas en la enmienda 6 y medido una vez en el corte de 100 |
| Datos fuera del laboratorio | a la nube van solo oraciones públicas; candado que rechaza Claude; llaves de AWS solo en la laptop; tope de gasto por corrida |
| Reproducibilidad | huellas SHA-256 en cada corrida; flujo idempotente; caché por entradas en Ouroboros |

## 6. Resultados

<!-- figura: embudo | Figura 5. Embudo de la corrida 4: de artículos a aristas. -->
```mermaid
flowchart TB
  A["2,361 artículos en el corpus congelado v0-agosto"]
  B["2,354 con texto: 918 con texto completo de PMC"]
  C["273,062 unidades de texto · 488,221 menciones de genes"]
  D["29,659 oraciones candidatas, con un posible regulador y un blanco"]
  E["72,969 pares que evalúa el clasificador"]
  G["8,827 aristas en la red, cada una con su evidencia"]
  A --> B --> C --> D --> E --> G
```

### 6.1 Muestra ciega, tanda 1 (desarrollo)

| Filtro | Precisión | Retención de las verdaderas |
|---|---|---|
| Ninguno (bronce) | 53.0 % (105/198) | — |
| Red (BioBERT de *E. coli*) | **61.3 %** (87/142) | 82.9 % (87/105) |

- Diferencia pareada red − bronce: [+3.7, +12.6] puntos.
- Lectura: 142 oraciones en vez de 198 (−28 %).
- Sin los artículos de entrenamiento de las versiones curadas (169 ítems):
  *E. coli* 73/121 = 60.3 %; v2 70/112 = 62.5 %. Los intervalos se solapan:
  la v2 no supera a *E. coli*.
- 27 % de las relaciones verdaderas salen invertidas en el bronce: la
  dirección es la mayor fuente de error.

### 6.2 Contraste con la base curada

Sobre las 1,560 filas exigibles sin el estrato BioBERT. La base coincide con
PLAN.md 2.4 en los 14 conteos en las dos corridas:

| Medida | Corrida 4 (oficial) | Corrida 20 (con PDF) |
|---|---|---|
| Recall dirigido | 41.2 % (642/1,560) [38.7, 43.6] | **44.2 % (689/1,560)** [41.7, 46.6] |
| Recall en cualquier dirección | 43.2 % (674/1,560) | 46.2 % (721/1,560) |
| Techo (regla a) | 46.2 % (720/1,560) [43.7, 48.6] | **49.0 % (764/1,560)** [46.5, 51.4] |
| Orientación correcta, de las encontradas | 95.3 % (642/674) | 95.6 % (689/721) |
| Signo, cuando la red da signo | 87.2 % (319/366); «siempre activa»: 76.5 % | 88.2 % (321/364); «siempre activa»: 78.6 % |
| Signo, con la abstención como error | 52.7 % (319/605); «siempre activa»: 74.0 % | 49.5 % (321/649); «siempre activa»: 74.9 % |
| Candidatas nuevas | 7,849 pares que la base no registra | 8,948 |

- La red de la corrida 4 recupera 674 de 720 posibles (93.6 % del techo), y la
  de la corrida 20, 721 de 764 (94.4 %). La pérdida está antes del
  clasificador: lo que falta no aparece en las oraciones del corpus.
- **El texto de los PDF sube la cobertura:** +47 filas dirigidas y +2.8 puntos
  de techo. Comparar grupos de artículos distintos (con XML contra solo
  resumen) había sugerido lo contrario; agregar texto a los mismos artículos
  es la medida directa. El contraste todavía cuenta los artículos con PDF como
  «solo resumen».

### 6.3 Resultados negativos

- **Reentrenamiento con la base curada:** v1 sesgada a represión; v2 sin
  pesos de clase empata con «siempre activa» en signo. Ninguna reemplaza al
  modelo de *E. coli*.
- **Signo:** con la abstención como error pierde contra «siempre activa». Las
  reglas `signo_lexico` y `voto_articulo` quedan apagadas y se miden en la
  tanda 2.
- **Tablas:** de las 672 filas de los 5 artículos más citados por la base,
  0 están en tablas del XML; 55 % viene de artículos sin texto completo y 34 %
  no aparece en el texto (probable material suplementario).
- **Sintaxis (spaCy):** orienta 10,299 de 76,453 pares (13.5 %); queda
  informativa.
- **Un modelo 30 veces mayor como juez único** (Qwen3-235B en Bedrock,
  enmienda 5): en el corte de 100 filtra con 78.8 % (26/33), pero retiene el
  66.7 %. No cumplió la regla (retener ≥ 80 %) y no juzgó la red solo.
- **Un juez más grande** (DeepSeek-V3.2 en Bedrock, 30-nov, una sola
  prueba): en la tanda 1, solo, filtra con 94.7 % (71/75) y retiene 67.6 %,
  con κ 0.31; los seis jueces que ya había van de 0.32 a 0.44. Como séptimo
  voto casi no cambia nada. Un modelo mayor no fue mejor juez aquí.
- **Reglas simples, en la tanda 1:** marcar las enumeraciones de genes atrapa 2
  de las 93 oraciones falsas, y el número de artículos de la arista no sirve
  como filtro (2 a 4 artículos: 72 % de precisión; 5 o más: 48 %).
- **De las 93 falsas de la tanda 1,** 39 están al revés, 31 no tienen relación
  y 23 son dudosas: la dirección sigue siendo la mayor fuente de error.

### 6.4 Tanda 2 (prueba): 100 ítems

El experto anotó 100 de 200 ítems y la anotación se cerró ahí (desviación 2):
**la cifra de prueba es la de estos 100**. El corte se registró antes de medir
(enmienda 4 de `docs/protocolo-tanda2.md`): son las filas 1 a 100 de la hoja,
en el orden fijado en el sorteo, y las redes coinciden con sus huellas
congeladas. El jurado se diseñó después con la tanda 1, se congeló en la
enmienda 6 y se midió aquí una sola vez.

| Filtro | Precisión con dirección | Retención de las verdaderas | Diferencia contra el bronce (IC 95 %, bootstrap pareado) |
|---|---|---|---|
| Ninguno (bronce) | 39.0 % (39/100) [30.0, 48.8] | — | — |
| Red oficial | 47.8 % (32/67) [36.2, 59.5] | 82.0 % (32/39) | [+2.3, +15.5] |
| Ouroboros principal | 71.7 % (33/46) [57.5, 82.7] | 84.6 % (33/39) | [+22.7, +43.6] |
| Ouroboros con think | 77.1 % (27/35) [61.0, 87.9] | 69.2 % (27/39) | [+26.2, +51.0] |
| Qwen3-235B solo (enmienda 5) | 78.8 % (26/33) | 66.7 % (26/39) | [+27, +52] |
| **Jurado v1 (enmienda 6)** | **72.9 % (35/48)** [59.0, 83.4] | **89.7 % (35/39)** | [+24.2, +44.4] |

- **El jurado cumple su regla** (precisión ≥ 71.7 % y retención ≥ 80 %) y desde
  el 5-nov es el juez del paso `juez`. Con 100 ítems no se distingue del
  agente local en precisión (72.9 % contra 71.7 %); gana en retención (89.7 %
  contra 84.6 %), dirección (72 % contra 61 %) y signo (53 % contra 38 %).
- **Exploratorio, visto después de medir:** exigir los 3 votos daría 82.4 %
  (28/34) con 71.8 % de retención; 2 de 3, 76.7 % (33/43) con 84.6 %. No vale
  como resultado.
- **Se sostiene:** la red mejora al bronce (el intervalo no incluye 0) y
  retiene más del 80 % de las verdaderas, como en la tanda 1.
- **Baja el nivel:** unos 13 puntos en el bronce y en la red respecto a la
  tanda 1. La tanda 1 es de desarrollo; además, la tanda 2 tiene menos `si`
  (57 % contra 73 %), y la guía incorporó las fallas de la tanda 1.
- **Signo, no se sostiene:** con la abstención como error, la red da 11/24
  contra 18/24 de «siempre activa»; cuando da signo, 11/18 contra 14/18. Las
  reglas de respaldo llegan a 13/24 (`signo`) y 14/24 (`signo_conservador`,
  `signo_articulo`).
- **Tiempo del experto:** mediana de 89.5 s por oración (201 min en 98).

### 6.5 Prueba con artículos nuevos

Protocolo: `docs/protocolo-prueba-nuevos.md` (enmiendas 1 y 2, anteriores a
descargar). Mide el pipeline congelado sobre artículos dados de alta en
PubMed después de armar el corpus.

| Paso | Resultado |
|---|---|
| Congelamiento | modelo, umbrales, red y 10 recursos del bronce coinciden con `congelado-prueba-nuevos.json` |
| Descarga (alta en PubMed del 19-ago al 4-nov-2026) | 40 artículos distintos, solo resumen: 26 + 22 + 2 por consulta |
| Contaminación | 0 cruces con el corpus, las reservas, las tandas, las juzgadas, la base curada y las particiones de entrenamiento |
| Bronce (corrida 16) | 425 oraciones, 36 candidatas |
| Clasificación y red | 109 pares, 95 sobre el umbral, 61 aristas, 36 genes |
| Contra la red de agosto | 34 aristas confirman pares conocidos (11 con el mismo signo), 27 son nuevas |
| Juicio del jurado (paso `juez`) | 4 confirmadas, 3 invertidas, 54 rechazadas (el agente v0: 13, 6, 5 dudosas, 34 y 3 sin juicio) |

- **Sin cifra de calidad propia.** La muestra del protocolo se sortea entre
  las oraciones con el par del bronce, y en 40 resúmenes son 7; con la
  desviación 2 no se anotan. La calidad del jurado es la de la tanda 2.
- **Errores visibles:** coocurrencias en listas («LuxR homologs: LasR, RhlR
  and QscR»), reguladores fuera del diccionario («Gp53 represses ftsZ, fleQ,
  pslA and amrZ»; Gp53 es de un fago) y listas de genes regulados juntos
  («co-treatment downregulated lasR, rhlR, pslA, pelA and fliC»). El agente v0
  confirmaba esta última; el jurado rechaza las tres y corrige el signo de
  LasR → rhlR (activa; la red decía «reprime»).

### 6.6 La red con PDF y el jurado (corrida 20)

| | Corrida 4 (oficial) | Corrida 20 (con PDF) |
|---|---|---|
| Artículos con texto completo | 918 (XML) | 918 (XML) + 245 (PDF) |
| Oraciones candidatas | 29,659 | 37,405 |
| Aristas · nodos | 8,827 · 1,809 | 10,054 · 2,004 |
| Recall dirigido contra la base curada | 41.2 % | 44.2 % |

- **El juicio:** el jurado leyó la oración de mayor probabilidad de cada arista
  (10,054) y una segunda en las 1,848 aristas sin respaldo con 2 o más
  artículos (1,844 oraciones). Costó US$21.33 (US$18.37 + US$2.96), sin
  errores ni límites de AWS; la caché evitó pagar dos veces la misma pregunta.
- **Niveles de confianza** (paso `juez`, con los votos):

| Nivel | Qué es | Aristas | En la base curada, por arista |
|---|---|---|---|
| Alta | confirmada por los 3 jueces en alguna oración | 1,829 | 31.1 % |
| Media | confirmada con 1 o 2 votos | 823 | 23.2 % |
| Al revés | el jurado respalda la flecha contraria | 735 | 23.9 % |
| Sin respaldo | rechazada, dudosa o sin juicio | 6,667 | 5.5 % |

- La última columna se calcula sobre las 9,927 aristas con locus de PAO1, de
  las que el 12.9 % está en la base. La base no se usó para diseñar el
  jurado, así que es una señal independiente. Una arista fuera de la base no
  es falsa: puede ser nueva.
- **La confianza alta** es el 18 % de las aristas y reúne el 44 % de las que
  están en la base.
- **La segunda oración** sacó de «sin respaldo» a 327 aristas de las de
  agosto, y el 31.5 % está en la base, como las de confianza alta.
- **«Al revés»** se lee «revisar la dirección», no «falsa»: el 24 % de esas
  aristas está en la base en la dirección escrita.
- **«Sin respaldo»** quiere decir que su mejor oración no la sostiene, no que
  la relación sea falsa.

### 6.7 Más texto y mejoras de noviembre (corridas 25 a 31)

Cada mejora tuvo una regla escrita antes de medir (`docs/protocolo-mejoras-nov.md`,
desviaciones 1 a 6) y se midió una vez contra la base curada en el servidor.
Las corridas conviven; la red oficial sigue siendo la corrida 4.

| Corrida | Qué agrega | Candidatas | Aristas | Recall dirigido (de 1,560) | Techo |
|---|---|---|---|---|---|
| 4 (oficial) | XML de PMC | 29,659 | 8,827 | 642 (41.2 %) | 46.2 % |
| 20 | 341 PDF | 37,405 | 10,054 | 689 (44.2 %) | 49.0 % |
| 25 | PDF bajados con OpenAlex | 45,494 | 11,214 | 732 (46.9 %) | 52.1 % |
| 27 | reintento de descargas | 48,828 | 11,443 | 737 (47.2 %) | 52.6 % |
| 29 | 288 PDF más y la capa de 266 nombres | 56,889 | 13,065 | 793 (50.8 %) | 56.9 % |
| **31** | **corpus amplio: 12,276 artículos más (6.8)** | **108,907** | **17,982** | **868 (55.6 %)** | **62.7 %** |

- **Lo que sube la cobertura es el texto.** De la corrida 4 a la 31 hay 14.4
  puntos más (9.6 hasta la 29), sin cambiar el clasificador. En la corrida 29 entraron juntos el
  texto y los nombres: de sus 1,765 aristas nuevas, 1,036 tienen en un extremo
  un gen que solo nombra la capa, pero la ganancia no se reparte entre los dos.
- **El signo no mejora:** cuando la red da signo acierta 86 %, y decir
  siempre «activa» sigue ganando con la abstención como error (73 %).
- **Niveles de confianza en la corrida 29.** El 27-nov se juzgaron por
  herencia solo las oraciones nuevas (US$3.28) y quedaron 205 aristas sin
  juicio. El 30-nov se completó: el jurado de subagentes en las 1,765
  oraciones de las aristas nuevas y el jurado v1 en las 4,628 que no tenían
  veredicto (US$15.08). Ya no queda ninguna arista sin juicio. Contraste
  medido una vez, con su enmienda antes:

| Nivel | Aristas (27-nov → 30-nov) | Filas de la base que recupera | Signo de acuerdo |
|---|---|---|---|
| Alta | 2,185 → **2,516** | 480 (30.8 %) → **548 (35.1 %)** | 85.0 % |
| Alta y media | 3,218 → **3,488** | 591 (37.9 %) → **638 (40.9 %)** | 85.0 % |
| Toda la red | 13,065 | 793 (50.8 %) | 85.6 % |

  La confianza alta es el 19 % de la red y trae el 69 % de lo que se
  recupera (el 27-nov, 17 % y 61 %): es por donde conviene empezar a curar.

**Lo que no funcionó:**

- Voltear las flechas que el jurado marca al revés: 2 filas más.
- Poner el signo con el jurado: de 49.7 % a 55.5 % con la abstención como
  error; no le gana a «siempre activa».

**Dónde está el límite** (conteos en el servidor, sin sacar la base):

| De cada 100 filas exigibles | |
|---|---|
| Ya las cubre una oración del artículo citado | 22 |
| Citan un artículo sin texto completo | 48 |
| Hay texto completo y la relación no está en el artículo, ni en el texto ni en tablas | 21 |
| Podrían estar en una tabla | 6 |
| Otras (oraciones distintas, autorregulación) | 3 |

- La base cita 92 artículos que el corpus de agosto no tiene; 79 están en
  una búsqueda amplia de PubMed sobre el tema. Esa búsqueda se bajó entera
  (no los 79: la selección no usa la base) y es la corrida 31 (6.8). De las
  362 filas que solo citan artículos de fuera, 158 citan alguno de esos 79;
  las otras 204 cuelgan de, a lo más, 13 artículos que esa búsqueda no
  encuentra.
- Lectura: lo que falta está fuera del texto que tenemos (artículos que no se
  han bajado y, probablemente, material suplementario), no en un mejor modelo.
- **Con la corrida 29** (28-nov, conteo en el servidor): 992 de las 1,560
  filas citan un artículo que el corpus tiene con texto completo (eran 968),
  206 uno que solo tiene resumen (eran 230) y 362 solo artículos de fuera.
  Con el texto completo en mano, los dos genes están en una misma oración en
  35 % de esas filas; en 39 % el artículo solo nombra al regulador.

### 6.8 El corpus amplio (corridas 31 y 32)

En vez de bajar los artículos que la base cita, se bajó una búsqueda amplia
del tema en PubMed y se corrió todo con el método de la corrida 29, sin
cambiar ninguna regla. Las desviaciones 4 a 6 de
`docs/protocolo-mejoras-nov.md` se escribieron antes de bajar, de congelar y
de medir. La corrida 32 agrega los 15 artículos que solo cita la base y **se
reporta aparte**: elegir artículos por estar en la base y medir contra ella
es en parte circular.

| | Corrida 29 | **Corrida 31 (corpus amplio)** | Corrida 32 (aparte) |
|---|---|---|---|
| Artículos | 2,361 | 14,637 | 14,652 |
| Con texto completo | 1,695 | unos 6,800 | unos 6,800 |
| Oraciones candidatas | 56,889 | 108,907 | 109,015 |
| Aristas | 13,065 | **17,982** | 17,994 |
| Recall dirigido (de 1,560) | 793 (50.8 %) [48.4, 53.3] | **868 (55.6 %)** [53.2, 58.1] | 870 (55.8 %) |
| Signo, cuando la red da signo | 85.6 % (369/431) | 86.5 % (409/473) | 86.5 % (410/474) |
| Techo | 887 (56.9 %) | **978 (62.7 %)** | 979 (62.8 %) |
| Filas que citan un artículo del corpus | 1,198 | 1,356 | 1,559 |

- **75 filas más y ninguna arista perdida.** Las 4,917 aristas nuevas salen
  solo de artículos que no estaban en agosto. Los intervalos de 50.8 % y
  55.6 % apenas se tocan.
- **La descarga no había terminado al congelar:** se habían intentado los PDF
  de 4,452 de 11,241 artículos. Lo que falta entra en una corrida posterior.
- **La corrida 32 casi no cambia la cifra.** Con sus 15 artículos, 203 filas
  más citan un artículo del corpus, pero el techo sube una sola fila. Es
  compatible con que esas relaciones vengan de tablas o de material
  suplementario; no se comprobó. De los 303 artículos que cita la base, 105
  siguen sin texto completo (15 están en PMC y 90 no tienen copia abierta).
- **El jurado sobre lo nuevo.** Con lo que quedaba del presupuesto (US$4.57)
  el jurado v1 leyó la mejor oración de las aristas nuevas con signo: 2,181
  de 2,235. **Confirma 351 (16.1 %)**: 241 en confianza alta y 110 en media;
  156 al revés. En la corrida 29, alta y media son el 26.7 % de la red: lo
  nuevo trae menos relaciones confirmadas que lo de agosto. Tener dos
  artículos o más no ayuda (56 de 371).

| Nivel | Corrida 29 | Corrida 31 | De ellas, aristas nuevas |
|---|---|---|---|
| Alta | 2,516 | **2,754** | 241 |
| Media | 972 | 1,080 | 110 |
| Al revés | 908 | 1,064 | 156 |
| Sin respaldo | 8,669 | 10,341 | 1,676 |
| Sin juicio | 0 | 2,743 | 2,734 |

- **Sin juicio** quedan las 2,680 aristas nuevas `regulates` y 54 con signo
  que no cupieron en el presupuesto.
- **Las aristas que ya estaban heredan su veredicto:** 13,040 de 13,065
  conservan su nivel. De las otras 25, 14 lo pierden porque la oración
  juzgada ya no está entre sus evidencias y 11 lo ganan con una oración
  recién juzgada.
- **No se midió** cuántas filas de la base recupera la confianza alta de la
  corrida 31, ni se corrió el agente curador sobre el corpus amplio.

## 7. Ouroboros: el agente v0, el jurado v1, el agente curador y el jurado de subagentes

<!-- figura: ouroboros | Figura 6. Ouroboros: agente Strands con Qwen3-8B local; salida validada contra el esquema o abstención. -->
```mermaid
flowchart LR
  H["Hoja de la muestra<br/>oración y par"] --> AG["Agente Strands<br/>prompt v0 congelado"]
  AG <--> LLM["Qwen3-8B Q4_K_M<br/>Ollama · GPU del servidor"]
  AG -.-> HT["buscar_locus<br/>herramienta opcional"]
  AG --> VAL{"¿Respuesta válida y<br/>fragmento literal?"}
  VAL -- sí --> AN["Anotación con las<br/>etiquetas de la rúbrica"]
  VAL -- no --> AB["Abstención<br/>cuenta como error"]
  AN --> CON["Concordancia<br/>con el experto"]
  AB --> CON
```

- **Qué es:** un anotador automático que contesta las mismas hojas que el
  experto, con las etiquetas de la rúbrica.
- **En el flujo:** desde el 4-nov es el paso `juez`. Juzga oraciones de
  evidencia de la red y deja su veredicto en `red_juez.tsv`. **Marca, no
  filtra**: `red.tsv` no cambia y sus cifras no dependen del agente. Desde el
  5-nov juzga el jurado v1 (abajo).
- **Entorno:** `.venv-ouroboros` (Python 3.12.11; strands-agents 1.62.0,
  evals 1.7.0, tools 0.8.10, ollama 0.6.3); Ollama 0.40.9 en el servidor
  (RTX 3070, 8 GB); `qwen3:8b` Q4_K_M, digest `500a1f067a9f`. El juez nunca
  es Claude.

| Configuración | think | T | `num_ctx` | `num_predict` | Caché KV |
|---|---|---|---|---|---|
| principal (pre-registrada) | no | 0 | 4,096 | 512 | f16 |
| con think | sí | 0.6 (top_p 0.95, top_k 20) | 8,192 | 4,096 | q8_0 |

Con think y caché f16, 8,192 de contexto no caben en 8 GB (6.15 GiB, solo 5.33
en VRAM). Con q8_0 y flash attention entra completo (5.24 GiB).

**Tanda 1** (198 ítems; abstención = error):

| Configuración | Relación (κ) | Dirección (κ) | Signo (κ) | Filtro: precisión | Retiene | Abst. | s/ítem |
|---|---|---|---|---|---|---|---|
| principal | 60.1 % (0.316) | 72.2 % (0.562) | 58.6 % (0.433) | 94.3 % (66/70) | 62.9 % | 8 | 4.2 |
| `buscar_locus` | 63.6 % (0.329) | 73.2 % (0.571) | 61.1 % (0.463) | 88.1 % (74/84) | 70.5 % | 11 | 4.1 |
| con think | 62.1 % (0.353) | 72.2 % (0.585) | 63.6 % (0.507) | 96.0 % (72/75) | 68.6 % | 6 | 16.9 |

**Tanda 2, corte de 100** (corrida el 27-oct, antes de que empezara la
anotación; abstención = error):

| Configuración | Relación (κ) | Dirección (κ) | Signo (κ) | Filtro: precisión | Retiene | Abst. |
|---|---|---|---|---|---|---|
| principal | 62.0 % (0.358) | 61.0 % (0.408) | 38.0 % (0.156) | 71.7 % (33/46) | 84.6 % | 5 |
| `buscar_locus` | 64.0 % (0.378) | 61.0 % (0.402) | 39.0 % (0.170) | 69.4 % (34/49) | 87.2 % | 3 |
| con think | 62.0 % (0.374) | 63.0 % (0.447) | 46.0 % (0.250) | 77.1 % (27/35) | 69.2 % | 3 |

Como filtro, en la tanda 2 el agente supera a la red sobre los mismos ítems:
71.7 % contra 47.8 % de precisión, con retención parecida (84.6 % contra
82.0 %). El acuerdo campo por campo es moderado en relación y bajo en signo y
tipo.

**Amazon Bedrock.** `--proveedor bedrock` corre el mismo agente con modelos
abiertos en la nube (us-west-2), desde la laptop:
- **Candado de modelo:** solo los de la lista blanca (Qwen, gpt-oss); rechaza
  Claude, y una prueba falla si cambia el modelo por omisión.
- **Lo que sale:** solo la hoja (oración y entidades), de artículos publicados.
- **Gasto:** `--tope-usd` detiene la corrida antes del tope, y la caché por
  entradas evita pagar dos veces la misma pregunta.

**Qwen3-235B solo (enmienda 5).** Con el prompt v0: 25 de 27 idénticas en la
calibración (el 8B, 11); en la tanda 1, filtro 97.3 % (72/74) con 68.6 % de
retención; en la tanda 2, 78.8 % con 66.7 %. Es más estricto que el experto:
no cumplió la regla de retención y no juzga solo.

**El jurado (v1, enmienda 6):**
- **Jueces:** gpt-oss-120b y gpt-oss-20b (razonamiento medio, T 1.0) y
  Qwen3-235B (T 0). Ninguno es Claude.
- **Prompt v1** (`anotador_v1.md`, sha256 `e1885012…`): el v0 más la guía del
  experto. La relación indirecta cuenta; la dirección es quién afecta a quién;
  un mutante que cambia la expresión de otro gen es relación.
- **Contexto:** la oración anterior y la siguiente (`grn_ouroboros.cli
  contexto`).
- **Votos** (`grn_verificacion.cli jurado`): `si` con al menos 1 voto de 3; la
  dirección, la mayoritaria entre los `si`, que puede voltear la del bronce.
  El umbral lo eligió en la tanda 1 una regla fijada antes de ver resultados:
  la mayor precisión que retenga al menos el 80 % de las verdaderas.

| Hoja | Relación (κ) | Dirección (κ) | Signo (κ) | Filtro: precisión | Retiene | Abst. |
|---|---|---|---|---|---|---|
| Tanda 1 (desarrollo) | 73.2 % (0.463) | — | — | 93.6 % (88/94) | 83.8 % | 0 |
| Tanda 2 (prueba) | 70.0 % (0.451) | 72.0 % (0.574) | 53.0 % (0.367) | 72.9 % (35/48) | 89.7 % | 0 |

- **Costo:** ~US$0.47 por 200 oraciones con los tres jueces; la red con PDF
  completa, US$21.33.
- **Nivel de confianza:** con los votos, cada arista queda en alta, media, al
  revés o sin respaldo (6.6).


### 7.1 El agente curador (exploratorio, para la tesis)

- **Qué es:** un lector por artículo. Recibe el artículo en bloques de
  oraciones numeradas (sin métodos, referencias ni agradecimientos) y
  devuelve relaciones regulador → blanco con efecto, citando las oraciones
  por su número. Strands en Bedrock, con dos lectores: gpt-oss-120b y
  Qwen3-235B, prompt `curador_v0.md`. Ninguno es Claude.
- **Comprobación por programa:** una relación solo entra si cita oraciones
  que existen, si los dos nombres están en ellas y si los dos llevan a un
  locus de PAO1 (o el blanco a un operón del catálogo). Desde el 27-nov, si
  falta un nombre y está en la oración inmediatamente vecina, el programa la
  agrega; y la capa de nombres resuelve 266 genes más.
- **No aprende de la base curada** y se diseñó con el patrón de oro propio
  (312 artículos). La base solo se usó para medir, una vez por prueba, con la
  regla escrita antes (`docs/agente-curador.md`).
- **Regla:** aporta si, unido a la red, gana al menos 47 filas dirigidas (3
  puntos) o 60 con signo correcto, y pasa dos guardas: el signo nuevo le gana
  a «siempre activa», y el jurado confirma una muestra de 200 relaciones al
  menos como confirma la red.

| Prueba | Red de referencia | Red + los dos lectores | Filas ganadas | Signos correctos ganados | Jurado sobre la muestra |
|---|---|---|---|---|---|
| 26-nov (corrida 27) | 737 (47.2 %) | 786 (50.4 %) | 49 | 102 | 188/200 |
| 27-nov (corrida 29, cita completada y nombres) | 793 (50.8 %) | **867 (55.6 %)** | **74** | **128** | 185/200 |

- **Aporta en las dos pruebas.** El aporte más firme es el signo: los
  lectores solos aciertan 528 de 555 (95 %), y el signo que agregan a la red
  acierta 91 %.
- **Reservas:** el jurado es de las mismas familias que los lectores, así
  que es una segunda opinión y no un juez independiente; la base ya se usó
  varias veces para medir.
- **Tanda 3 (en curso):** para tener la precisión medida por un humano, 100
  relaciones que el agente agrega a la red (las que no tienen ningún par en
  la red de la corrida 29), sorteadas con semilla fija de 9,845 válidas, de
  86 artículos, para el mismo experto, a ciegas (`docs/protocolo-tanda3.md`).
  La regla de lectura se fijó antes: al menos 72.9 % (lo que deja pasar el
  jurado en la tanda 2) es «tan confiable como el jurado»; menos de 47.8 %
  (la red sin filtro), «no más confiable que la red». El jurado v1 (US$0.24)
  y el jurado de subagentes (7.2, US$0.38) ya leyeron la hoja; sus
  respuestas no se miran hasta medir.
- **Cuatro filtros leyeron la hoja de la tanda 3** antes que el experto: el
  jurado v1, el de subagentes, «al menos 4 de 6» (los tres jueces de cada
  uno) y «4 de 7» (con DeepSeek-V3.2). El principal es «4 de 6», congelado
  con la tanda 1 (enmiendas 4 a 6 de `docs/protocolo-tanda3.md`); los otros
  son descriptivos. Los seis votos no son independientes (son los mismos
  tres modelos): en la tanda 1, «4 de 6» queda entre «2 de 3» y «3 de 3» del
  jurado v1, que en la tanda 2 dieron 76.7 % y 82.4 %. Se dirá «supera 80 %»
  solo si el límite inferior del intervalo lo rebasa, y siempre junto a la
  cifra del agente sin filtro.
- **Costo:** lectura completa del corpus US$6.95; la segunda prueba solo
  leyó lo nuevo (US$0.72). Jurado de cada muestra, US$0.48.

### 7.2 El jurado de subagentes (exploratorio)

Un juez de la rúbrica hecho de agentes de Strands con tareas chicas
(`grn_ouroboros/subagentes.py`, `docs/jurado-subagentes.md`):

| Subagente | Modelo | Qué decide |
|---|---|---|
| Nombres | Qwen3-235B | qué es cada entidad en el texto, con lo que el diccionario dice de su nombre (locus, producto, operón) |
| Lector y segundo lector | Qwen3-235B y gpt-oss-20b | la anotación completa, con el prompt v1 |
| Dirección | gpt-oss-120b | solo quién regula a quién y el signo |
| Coordinador | gpt-oss-120b | el veredicto, con los informes |
| Evidencia | Qwen3-235B | cuántas oraciones de otros artículos sobre el mismo par coinciden o contradicen; corre después del veredicto y no lo cambia («respaldo en el corpus») |

- **Los documentos se consultan, no se aprenden:** ningún modelo se entrena;
  no usa la base curada ni los juicios del experto.
- **Desarrollo en la tanda 1** (contra el experto, solo conteos):

| Versión | Precisión | Retiene |
|---|---|---|
| v1: un lector y coordinador | 97.4 % (75/77) | 71.4 % |
| v2: más un segundo lector | 97.4 % (74/76) | 70.5 % |
| **v3: voto de lector, segundo lector y coordinador, 1 de 3** | **95.6 % (87/91)** | **82.9 %** |
| Jurado v1 (referencia) | 93.6 % (88/94) | 83.8 % |

- El coordinador resultó más estricto que el experto; votar sus tres jueces
  no costó nada (las respuestas ya estaban). La v3 se congeló y se mide una
  vez en la tanda 3; su regla: reemplaza al jurado v1 como juez exploratorio
  si iguala su precisión y retiene al menos 80 %. La diferencia en la tanda 1
  está dentro del ruido y se eligió con esos datos.
- **Costo:** US$0.0028 por oración en la fase de humo; US$1.28 en total por
  las fases 1 a 3 (de un tope de US$5.30).
- **Prueba en la tanda 2** (enmienda 8 de `protocolo-tanda2.md`, escrita
  antes; las 100 oraciones que el experto ya había anotado, una vez):

| | Precisión (dirección de la red) | Retiene |
|---|---|---|
| Jurado de subagentes v3 | **33/44 = 75.0 %** [60.6, 85.4] | **84.6 %** |
| Jurado v1 | 35/48 = 72.9 % | 89.7 % |
| Sin filtro | 39/100 = 39.0 % | — |

  Pasa su regla (al menos 72.9 % y retiene al menos 80 %), pero los dos
  jurados empatan dentro del ruido. Por eso se usa donde importa más y el
  v1 donde hay muchas oraciones: el de subagentes cuesta unas dos veces más
  por oración.

### 7.3 El servidor MCP

`grn_ouroboros/mcp_servidor.py` expone la red y el juez a cualquier agente
que hable el Model Context Protocol (Claude Desktop, Hermes, Strands), y es
la base de la plataforma (Regulotron):

| Herramienta | Qué devuelve |
|---|---|
| `buscar_locus(nombre)` | el locus de PAO1, con sinónimos y la capa de nombres |
| `relaciones_de(gen)` | las aristas de la corrida 29 que tocan el gen, por nivel de confianza |
| `evidencia_del_par(regulador, blanco)` | las oraciones del corpus con ese par, con su PMID |
| `juzgar_oracion(oración, entidad_1, entidad_2)` | el veredicto del jurado de subagentes v3; apagado por omisión |

- **Solo lectura.** Nadie cambia la red desde el MCP, y el servidor no conoce
  la base curada, las tandas ni los juicios del experto.
- **El juez cuesta y se pide:** `--con-juez`, con tope de gasto por proceso y
  caché (la misma pregunta no se paga dos veces). Solo se le manda texto
  publicado.
- **En el servidor del laboratorio** corre por HTTP en 127.0.0.1, sin el juez
  (allí no hay llaves de AWS); se entra por un túnel SSH. Comprobado el
  29-nov desde la laptop por el túnel. El juez allí necesita el modelo local
  o una cuenta de AWS del laboratorio.

## 8. Decisiones

Formato: se decidió X; la alternativa Y se activa con el parámetro Z.

| Decisión | Alternativa | Parámetro | Motivo |
|---|---|---|---|
| Red oficial con el BioBERT de *E. coli* | v1 o v2 reentrenadas | modelo del paso 2 | ninguna lo supera sobre los mismos ítems |
| `red.tsv` es la red que se mide | perfil recomendado | `consolidar --perfil recomendado` | el recall es el mismo y no cambia la entrada de la evaluación |
| Autorregulación excluida | marcarla | `autorregulacion=marcar` | sin sintaxis no se distingue de una doble mención |
| Operón como nodo | expandir a sus genes | `operones=expandir` | conserva lo que dice el texto |
| Reglas de signo de respaldo apagadas | prenderlas | `--signo-lexico`, `--voto-articulo` | se miden en la tanda 2 |
| Denominador del contraste: 2,077 | otra regla de exigibles | regla versionada | fija la cifra entre corridas |
| El juez marca cada arista con un nivel y no filtra | entregar solo la confianza alta | columna `nivel` de `red_juez.tsv` | la red medida no cambia; lo decide el asesor |
| Juez del paso `juez`: el jurado v1 | el agente local v0 | `--proveedor ollama` | cumplió la regla de la enmienda 6, con más retención, dirección y signo |
| Principal de Ouroboros sin think | con think | `--config con_think` | pre-registrada antes de medir |
| Jurado en la nube, solo con oraciones públicas | todo local | `--proveedor` | el agente local tarda ~4 s por oración; el jurado cuesta ~US$0.50 por 200; el juez nunca es Claude |
| Tanda 2 en 100 ítems | 200 | — | la anotación experta se cerró por costo (desviación 2); las mejoras se diseñan con la tanda 1 y se miden una vez |
| Texto de los PDF en una corrida aparte (20) | reemplazar la corrida 4 | `bronce exportar --con-pdf` | la red medida en la muestra ciega sigue congelada |
| Una oración por arista para el jurado, y una segunda en las sin respaldo con 2 o más artículos | todas las oraciones | `juez --max-por-arista` | las 56,890 oraciones costarían ~US$134; así, US$21 |
| Jurado por herencia: una oración ya juzgada conserva su veredicto en la corrida nueva | juzgar todo otra vez | `jurado_herencia.py` | US$1 a 3 por corrida en vez de ~US$25 |
| Nombres nuevos en una capa aparte (`alias_adicionales.tsv`), reconocidos solo como `kinB` o `KinB` | editar `genes_pao1.tsv` | `exportar --alias-adicionales` (método `+alias`) | `etapa2/` está congelada; sin distinguir mayúsculas, `pcr2` casaba con el vector pCR2.1 |
| Pseudomonas Genome DB no se raspa | navegador automático | — | desafío de Cloudflare y `robots.txt`; la anotación completa se pide a su curador |
| El agente curador marca y suma, no reemplaza la red | red solo del agente | `etapa2/red_curador.py --unir-con` | se mide unido a la red y la red oficial no cambia |
| Precisión del agente curador con 100 relaciones anotadas por el experto (tanda 3) | solo el jurado | — | el jurado es de las mismas familias que los lectores |
| Jurado de subagentes v3: voto de tres jueces, 1 de 3 | el coordinador solo (v1, v2) | `jurado-subagentes --version`, `separar-subagentes` | el coordinador solo retenía 71 % en la tanda 1 |
| La evidencia de otros artículos no cambia el veredicto | que el juez la use | — | la rúbrica juzga lo que dice el texto, no si la relación es cierta |
| Servidor MCP de solo lectura, juez apagado por omisión | juez siempre prendido | `mcp_servidor --con-juez --tope-usd` | el juez gasta con las llaves de quien lo corre |
| El corpus amplio va en una corrida aparte (31), con el método de la 29 | reemplazar la corrida 29 | `exportar --corpus amplio-20261127` | las corridas publicadas no se pisan; la oficial sigue siendo la 4 |
| La cifra con los artículos que cita la base se reporta aparte (corrida 32) | sumarla a la principal | corpus `amplio-base-20261201` | elegir artículos por estar en la base y medir contra ella es en parte circular |
| En la corrida 31 el jurado lee solo las aristas nuevas con signo | todas las nuevas | — | no alcanzaba el presupuesto de la nube; las `regulates` quedan sin juicio |
| Lista blanca del juez: solo Qwen y gpt-oss | dejar DeepSeek-V3.2 | `agente.validar_modelo_bedrock` | su prueba no mejoró al jurado |

Detalle de cada decisión: `docs/decisiones.md`.

## 9. Reproducción

*La receta se verifica en un clon limpio en una versión posterior.*

| Requisito | Para qué |
|---|---|
| Python ≥ 3.8 | núcleo, sin dependencias |
| `.venv` con torch y transformers | paso 2 (BioBERT) |
| `.venv-nlp` con spaCy y `en_core_sci_md` | sintaxis (opcional) |
| `.venv-reporte` con python-docx | generar esta memoria |
| `.venv-pdf` con PyMuPDF | texto de los PDF |
| Servidor con GPU, Ollama y `.venv-ouroboros` | Ouroboros v0 |
| Laptop con `.venv-ouroboros` y credenciales de AWS | el jurado en Bedrock |

```
python cli.py query add pa_regulacion --archivo queries/pa_regulacion.txt
python cli.py run pa_regulacion
python cli.py fulltext --tipo xml
python flujo.py --corrida 4
.venv-pdf/Scripts/python -m grn_pdf.cli convertir
python -m grn_bronce.cli exportar --con-pdf
python flujo.py --corrida 20
python -m grn_bronce.alias generar --pgd PAO1-operons-2021-07-19.csv
python -m grn_bronce.cli exportar --con-pdf --alias-adicionales --rehacer --conservar-anteriores
python flujo.py --corrida 29 --reusar-de salidas/flujo/corrida27_run22
python cli.py query add pa_tema_amplio --archivo queries/pa_tema_amplio.txt
python cli.py run pa_tema_amplio
python cli.py fulltext --tipo xml --nombre pa_tema_amplio
python cli.py fulltext --tipo pdf --nombre pa_tema_amplio
python -m grn_bronce.cli exportar --corpus amplio-20261127 --con-pdf --alias-adicionales
python flujo.py --corrida 31 --reusar-de salidas/flujo/corrida29_run22
python -m unittest discover
python visor_red.py --carpeta salidas/flujo/corrida4_run22 --salida visor.html
.venv-ouroboros/Scripts/python -m grn_ouroboros.cli jurado-subagentes --version 2 --hoja H --salida S --tope-usd 1
.venv-ouroboros/Scripts/python -m grn_ouroboros.mcp_servidor            # stdio
.venv-ouroboros/Scripts/python -m grn_ouroboros.mcp_servidor --http     # 127.0.0.1:8765/mcp
```

El corpus `amplio-20261127` es la unión de `v0-agosto` y la consulta
`pa_tema_amplio` (`grn_etl.db.crear_corpus`, con la lista de PMID).

El paso `juez` necesita correr Ouroboros entre dos pasadas: el agente v0 en el
servidor o el jurado en Bedrock. Los comandos están en `docs/ouroboros-v0.md`,
«Integrado al flujo» y «El jurado (v1)».

| Verificación | Valor esperado |
|---|---|
| Oraciones candidatas, corrida 4 | 29,659 |
| Aristas en `red.tsv` | 8,827 |
| Oraciones candidatas y aristas, corrida 20 | 37,405 y 10,054 |
| Oraciones candidatas y aristas, corrida 29 | 56,889 y 13,065 |
| Oraciones candidatas y aristas, corrida 31 | 108,907 y 17,982 |
| Pruebas de la raíz | 2,153 OK (127 omitidas) |
| Recall dirigido (servidor) | 642/1,560 (corrida 4); 689 (corrida 20); 793 (corrida 29); 868 (corrida 31) |

Contraste y muestra ciega en el servidor: `docs/servidor-cierre.md`.
Ouroboros: `docs/ouroboros-v0.md`. El agente curador (`grn_ouroboros.cli
curar`): `docs/agente-curador.md`.

## 10. Limitaciones y trabajo futuro

- **Recall limitado por el corpus:** el techo es 62.7 % en la corrida 31
  (56.9 % en la 29 y 46.2 % en la oficial). Con los conteos de la corrida 29,
  casi la mitad de lo que falta cita artículos sin texto completo, y una quinta parte no está en el artículo citado
  (probablemente en material suplementario). Las tablas explican 6 de cada
  100.
- **Dirección:** 27 % de inversiones en el bronce. El jurado acierta el 72 %
  de las direcciones en la tanda 2, pero su inversión por arista no es
  confiable.
- **Signo:** la red no supera a «siempre activa» en la tanda 2; el jurado
  acierta el 53 % (κ 0.367).
- **Tanda 2 de 100 ítems:** solo distingue diferencias de unos 15 puntos, y
  sus cifras ya se conocían cuando se diseñó el jurado, aunque sus oraciones y
  juicios no se usaron (desviación 2).
- **Artículos nuevos sin cifra de calidad propia.**
- **El jurado lee una o dos oraciones por arista:** «sin respaldo» no quiere
  decir «falsa».
- **Pendientes técnicos:** 666 artículos de `v0-agosto` siguen sin texto
  completo (unos 600 no están en PMC; el servicio abierto de PMC no respondió
  en 108 intentos del último reintento); el contraste cuenta los artículos
  con PDF como «solo resumen»; `n_articulos` sale corto en las aristas con el
  tope de 200 oraciones; una prueba de la descarga por OpenAlex falla con el
  Python 3.8 del servidor (no toca el contraste).
- **La capa de nombres solo nombra genes que están en un operón** de la
  exportación de PGD; la anotación completa se pidió a su curador.
- **La base curada ya se usó varias veces para medir** las mejoras y el
  agente, cada vez con una regla escrita antes; las mejoras se diseñaron sin
  mirarla, pero sus cifras son de desarrollo, no de prueba independiente.
- **Un solo anotador experto;** acuerdo entre anotadores en curso (50 ítems,
  segunda anotadora).
- **El agente curador aún sin cifra de prueba,** y sin correr sobre el
  corpus amplio: se mide con la tanda 3;
  con 100 ítems el margen es de unos ±10 puntos. El jurado de subagentes ya
  tiene la de la tanda 2 (75.0 %), que empata con el v1.
- **La red del corpus amplio no está juzgada entera:** 2,743 de sus 17,982
  aristas no tienen veredicto, y de las nuevas que sí se juzgaron el jurado
  confirma el 16 %: lo nuevo trae más ruido que lo de agosto. La descarga de
  PDF de la búsqueda amplia no ha terminado y 105 artículos que cita la base
  siguen sin texto completo.
- **Al heredar el jurado entre corridas,** 25 aristas cambiaron de nivel
  entre la 29 y la 31 (probablemente por el tope de 200 oraciones por par;
  no se comprobó).
- **Tesis:** el agente curador con revisión humana, clasificador propio
  entrenado con las oraciones que calificó el jurado, completar el texto del
  corpus amplio (PDF y biblioteca de la UNAM), material suplementario, ajuste fino del juez
  (LoRA) y sus herramientas, otros organismos.

## Anexo A. Glosario

| Término | Definición |
|---|---|
| Arista | relación regulador → blanco en la red, con sus oraciones y artículos |
| Bronce | oraciones candidatas del paso 1; no verificadas |
| Exigible | fila de la base con sus dos locus válidos, que no viene de homología y no cita solo el artículo excluido |
| Techo | fracción de exigibles con sus dos locus en alguna oración candidata |
| Estrato BioBERT | filas de la base que propuso el modelo del asesor; fuera de la cifra principal |
| Huella | SHA-256 de un archivo o de un conjunto de entradas |
| Idempotente | correrlo dos veces no repite trabajo ni cambia el resultado |
| Jurado | tres agentes LLM que juzgan la misma oración; el veredicto sale por votos |
| Jurado de subagentes | juez hecho de agentes con tareas chicas (nombres, lectores, dirección, coordinador, evidencia) |
| MCP | Model Context Protocol: la forma estándar en que un agente LLM llama herramientas de otro programa |
| κ de Cohen | acuerdo entre dos anotadores corregido por azar |
| Locus tag | identificador del gen en PAO1, p. ej. PA1430 |
| Agente curador | lector LLM de un artículo entero que propone relaciones citando sus oraciones; exploratorio |
| Corpus amplio | `amplio-20261127`: el corpus de agosto más la búsqueda amplia del tema en PubMed; la selección no usa la base curada |
| Capa de nombres | `alias_adicionales.tsv`: nombres de gen que el diccionario no tenía, aparte de `genes_pao1.tsv` |
| Herencia del jurado | una oración ya juzgada conserva su veredicto en una corrida nueva |
| Nivel de confianza | alta, media, al revés o sin respaldo, según los votos del jurado en las oraciones de una arista |
| Pre-registro | escribir qué se mide y cómo antes de ver los datos |
| Retención | fracción de las oraciones verdaderas que un filtro conserva |
| Tanda | lote de oraciones sorteadas para anotación ciega |

## Anexo B. Enmiendas posteriores y desviaciones del protocolo

- **Desviación 1 (30-oct-2026).** Una sesión de Claude vio un respaldo parcial
  de la tanda 2: 50 ítems, solo identificadores y juicios. Redes, prompt y
  corridas de Ouroboros estaban congelados antes de que empezara la anotación.
  Registro: `docs/protocolo-tanda2.md`.
- **Enmienda 4 de la tanda 2 (4-nov-2026).** Corte intermedio de 100 ítems,
  registrado antes de medir. La desviación 2 lo vuelve la cifra de prueba.
- **Enmienda 2 de la prueba con artículos nuevos (4-nov-2026).** Ouroboros
  entra a la prueba; registrada antes de descargar.
- **Enmienda 5 de la tanda 2 (5-nov-2026).** Qwen3-235B en Amazon Bedrock como
  configuración exploratoria, con el prompt v0 y una regla para juzgar la red:
  precisión ≥ 71.7 % y retención ≥ 80 % en el corte de 100. Su fe de erratas
  (la región es us-west-2) es anterior a correr cualquier hoja. No cumplió la
  regla.
- **Desviación 2 (5-nov-2026).** La tanda 2 se queda en 100 ítems, por costo.
  Las mejoras del filtro se diseñan con la tanda 1, se congelan en una
  enmienda y se miden una vez en el corte de 100.
- **Enmienda 6 de la tanda 2 (5-nov-2026).** El jurado v1, congelado con sus
  huellas antes de correrlo sobre la tanda 2, con su regla de adopción. La
  cumplió.
- **Protocolo de mejoras (24-nov-2026)** y sus desviaciones, todas escritas
  antes de correr: 1, el jurado de la corrida 25 por herencia; 2, la corrida
  27 con el texto del reintento; 3, la corrida 29 con más PDF y la capa de
  nombres, juzgando solo las aristas nuevas por costo.
- **Agente curador:** protocolo de la primera prueba (26-nov) y de la segunda
  (27-nov), con su regla, antes de leer el corpus. En las dos, dos jueces de
  la muestra tocaron su tope y se terminaron desde la caché con unos centavos
  más; el jurado de cada muestra quedó dentro de su gasto previsto.
- **Protocolo de la tanda 3 (27 y 28-nov-2026),** escrito antes de sortear. Fe
  de erratas: el primer sorteo salió con identificadores que la página del
  experto no acepta y se repitió con la misma semilla (la misma muestra). La
  enmienda 1 registra las huellas de la hoja; la 2, el jurado v1 sobre la
  hoja; la 3, el jurado de subagentes v3, congelado con la tanda 1.
- **Jurado de subagentes:** su diseño, regla, fases y topes, escritos antes de
  programar; cada versión, anotada antes de correrla. Su medición en el corte
  de 100 de la tanda 2 se registró antes como la enmienda 8 de
  `protocolo-tanda2.md`.
- **Desviación 4 (29-nov):** el corpus amplio de la búsqueda de PubMed,
  registrado antes de bajar.
- **Desviación 5 (30-nov):** la lista de PMID que cita la base salió del
  servidor con autorización del asesor (solo números, fuera del repositorio)
  para bajar esos artículos; lo que venga de ella se reporta aparte.
- **Desviación 6 (1-dic):** cómo se congeló el corpus amplio, las corridas 31
  y 32 y el jurado sobre las aristas nuevas con signo (US$4.57 de un tope de
  US$4.60), escrito antes de cada paso. Un PDF que solo existía por la lista
  de la base se apartó de la corrida 31.
- **Tanda 3, enmiendas 4 a 6 (30-nov),** antes de recibir la anotación: el
  filtro «4 de 6» se eligió después de ver su tabla en la tanda 1 y sabiendo
  las cifras de la tanda 2, y quedó declarado así; es la medida principal y
  los otros tres filtros son secundarios. La retención mínima de esa regla
  (70 %) es menor que la de las anteriores (80 %): adoptarla le toca al
  asesor.
- **El jurado completo de la corrida 29 (30-nov):** al retomarse tras un
  corte, el tope de cada proceso volvió a contar desde cero; el total
  (US$15.08) pasó en 8 centavos el tope escrito. El contraste de las redes de
  confianza se registró antes de medir.

## Anexo C. Documentos de referencia

| Archivo | Contenido |
|---|---|
| `README.md` | ETL, modelo de datos, flujo, estructura |
| `PLAN.md` | plan y cifras vigentes |
| `docs/bitacora.md` | registro diario de trabajo |
| `docs/decisiones.md` | decisiones con su motivo |
| `docs/rubrica-anotacion.md` | rúbrica del anotador |
| `docs/protocolo-tanda2.md` | protocolo, enmiendas y desviaciones |
| `docs/contraste-curada.md` | método del contraste |
| `docs/servidor-cierre.md` | comandos del servidor |
| `docs/ouroboros-v0.md` | guía de Ouroboros |
| `docs/protocolo-mejoras-nov.md` | reglas de las mejoras de noviembre y sus desviaciones |
| `docs/agente-curador.md` | diseño, desarrollo, protocolos y resultados del agente curador |
| `docs/protocolo-tanda3.md` | la tanda 3: la precisión del agente curador con el experto |
| `docs/jurado-subagentes.md` | el jurado de subagentes y el servidor MCP |
| `grn_bronce/recursos/PROCEDENCIA.md` | de dónde sale cada recurso del bronce, incluida la capa de nombres |
| `docs/reunion-asesor-23oct.md` | hoja de entrega con decisiones por omisión |
