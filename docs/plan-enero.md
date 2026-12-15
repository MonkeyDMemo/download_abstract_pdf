# Plan al 8 de enero de 2027: más visual, página web, mejor desempeño y otra bacteria

**Borrador del 13-dic-2026 (D8 a D13 agregadas el 14-dic; ver la bitácora de ese día), pendiente de
aprobación del usuario.** Nada de lo
que cuesta dinero o cambia una regla de medición se lanza antes.

Origen: comentarios de la reunión del 11-dic-2026. Entrega: viernes 8-ene-2027
(26 días; con dos semanas de fiestas en medio).

## 1. Lo que se pidió y cómo lo leo

| # | Comentario | Lectura |
|---|---|---|
| 1 | Ser más visuales y claros | Menos texto y tablas; gráficas, animación y un ejemplo real que se sigue de principio a fin |
| 2 | Mostrar el pipeline animado, a nivel arquitectura | Una animación paso a paso que sirva en la presentación y en la página |
| 3 | Construir la página web | La página del proyecto: qué es, cómo funciona, la red para explorarla y los resultados. No es todavía la aplicación con cuentas para lanzar corridas (eso es de la tesis) |
| 4 | Hay hasta el 8 de enero | Todo lo de abajo cabe en ese plazo, con la última semana de colchón |
| 5 | Mejorar el rendimiento, aplicarlo a otra bacteria y comparar | Rendimiento = calidad de la red (precisión y cobertura), no velocidad. Otra bacteria = *Salmonella*, que tiene datos públicos y un método publicado contra el cual compararse |

## 2. Entregables

| | Entregable | Hecho cuando |
|---|---|---|
| E1 | Pipeline animado | Corre sin internet con teclas ← →; el mismo archivo va en la página y en la presentación. Borrador v0 listo el 13-dic |
| E2 | Página web | Abre con doble clic y, si el doctor lo autoriza, se publica en GitHub Pages. Seis secciones (ver 3) |
| E3 | Mejora del desempeño | Tabla antes y después de cada palanca, con lo que no mejoró también |
| E4 | Otra bacteria | El jurado corre sobre *Salmonella* y se compara con el método publicado, con la regla registrada antes de correr |
| E5 | Presentación y memoria | Láminas nuevas armadas sobre E1 y E2; memoria técnica v1.0 |

## 3. La página web

Estática y autocontenida, generada con la biblioteca estándar a partir de las
salidas de las corridas (como `visor_red.py`), para que las cifras no se
escriban a mano.

1. **Inicio:** qué es, en una frase, y los tres números.
2. **Cómo funciona:** el pipeline animado con el ejemplo real.
3. **Explorar la red:** buscar un gen y ver sus reguladores y sus blancos, con
   la oración, el artículo, los votos y el motivo de cada juez.
4. **Resultados:** calidad, cantidad, el techo y lo que falta, en gráficas.
5. **Otra bacteria:** la comparación con *Salmonella*.
6. **Método y límites:** cómo se midió, qué no sabemos, descargas.

Lo que se publica lo decide el doctor. Mientras no lo diga, la página pública
lleva solo cifras agregadas, el método y ejemplos sueltos; la red completa con
sus oraciones se abre en local. De la base curada, solo conteos.

## 4. Mejorar el desempeño

| Cifra | Hoy | Qué la limita | Palanca | Costo |
|---|---|---|---|---|
| Precisión (experto, corte de 100) | 73 % [59, 83]; 82 % en confianza alta (28/34) | Errores del jurado en oraciones ambiguas | D1: instrucciones con ejemplos, a partir de la revisión de las 60 relaciones y de la tanda 1. D2: tapar los nombres de los genes (idea del artículo de la UNAM) | unos US$2 |
| Cobertura contra la base | 55.6 % (868/1,560); techo 62.7 % | Falta texto | D3: corrida nueva con los 2,649 PDF bajados después del congelado. D4: los 90 artículos de paga, si llega el acceso de la UNAM | US$0 más el jurado de lo nuevo (unos US$3) |
| Relaciones confirmadas | 2,754 de confianza alta; 2,743 sin juicio | El jurado leyó una oración por relación | D5: segunda lectura (P6 del plan anterior). D6: juzgar las 2,743 que faltan | US$8.13 y unos US$6.3 |
| Signo | 93 % con el jurado, 85 % con el clasificador | — | D7: adoptar el signo del jurado (decisión del doctor) | US$0 |
| Cobertura: tablas | Hoy solo se lee el pie de cada tabla; el cuerpo se descarta | El flujo busca oraciones, y una fila de tabla no lo es | D8: leer el cuerpo de las tablas (ver 4.1) | US$0 más el jurado de lo nuevo |
| Cobertura: más PDF | 7,777 artículos del corpus amplio sin texto completo | El paso de OpenAlex nunca se corrió sobre el corpus amplio | D9: bajar las copias que guarda OpenAlex (ver 4.2) | US$0 con la cuota diaria, o unos US$14 a OpenAlex |

Lo que no va a ayudar antes del 8-ene: un juez más grande (ya se probó), más
anotación del experto (cerrado en 100) y afinar un modelo propio.

### 4.1 D8: el cuerpo de las tablas

Medido el 14-dic sobre muestras de 600 archivos (semilla 20261214):

| | |
|---|---|
| PDF con capa de texto | 600 de 600; 1 % de las páginas casi sin texto |
| XML de PMC con al menos una tabla | 350 de 600 (58 %); 853 tablas |
| De esos, con la tabla solo como imagen | 3 |
| PDF que mencionan «Table 1» | 385 de 600 (64 %) |

- **Paso 1:** el cuerpo de las tablas del XML de PMC, que ya viene con filas y
  celdas (`grn_etl/pubmed.py` hoy guarda solo el pie).
- **Paso 2, si el 1 rinde:** las tablas de los PDF con `find_tables` de
  PyMuPDF, que ya está instalado en `.venv-pdf`. Sin probar en nuestros PDF.
- **Regla antes de medir.** Cambia qué cuenta como candidata (regulador en el
  encabezado o en el pie, gen en la fila), así que se registra como desviación
  con commit antes de calcular, y sale en una corrida aparte.
- **Límite.** A lo más unas 6 de cada 100 filas de la base (análisis por
  artículo citado, red de agosto).
- **OCR (Unlimited-OCR de Baidu): no ahora.** Nuestros PDF ya traen texto.
  Serviría solo si los artículos de biblioteca llegan escaneados; pide GPU
  NVIDIA (la laptop no tiene) o instalarlo en el servidor con el visto bueno
  del doctor.

### 4.2 D9: las copias de OpenAlex para el corpus amplio

`grn_etl.openalex bajar` se corrió para `v0-agosto` (276 copias) y
`nuevos-20261104` (27), sin pendientes. Para `amplio-20261127` no se corrió.
Contado el 14-dic, sin bajar nada:

| | |
|---|---|
| Artículos del corpus amplio sin texto completo | 7,777 |
| Con copia en PDF en OpenAlex | 1,409 (18 %); 1,287 son la versión publicada |
| De los 105 pendientes que cita la base (lista del 30-nov) | 14 con copia |

- **Costo:** US$0.01 por PDF. Gratis a 100 por día con la cuota de la llave
  (unos 15 días), o unos US$14 pagados a OpenAlex para terminar en un día. No
  es gasto de AWS.
- Los PDF nuevos no entran al corpus congelado: van a la corrida nueva de D3.
- Los 14 de la base se eligieron por estar en la base: si se usan, se reportan
  aparte, como la corrida 32.
- La última pasada de PDF (3-dic) dejó 1,872 con error del servicio de PMC.
  **No se arreglan reintentando:** PMC retiró ese servicio (OA Web Service) en
  agosto de 2026 y `grn_etl/pubmed.py` lo sigue llamando (ver 4.3).

### 4.3 Hallazgos del 14-dic con tres artículos de la base (propuestas)

**Artículos libres para leer que el flujo no alcanza.** De los 7,777 sin texto
completo, 1,820 están en PMC: PMC no da su XML («The publisher of this article
does not allow downloading of the full text in XML form») y el servicio que
daba el PDF ya no existe. En el servicio nuevo (PMC Cloud Service, el único
permitido para bajar por programa junto con OAI-PMH, E-utilities y BioC) hay
15. Los otros 1,805 se pueden leer en la página, no bajar con un script:
*J Bacteriol* 490, *Infect Immun* 258, *Antimicrob Agents Chemother* 185,
*Appl Environ Microbiol* 142, *PNAS* 128, *J Biol Chem* 61.

Partición de los 14,637 artículos (cada uno en una sola fila; si tiene copia
en OpenAlex y además está en PMC, cuenta como OpenAlex). Diagrama en
`Sankey_documentos.html`, fuera del repositorio:

| Dónde está el texto | Artículos | Estado |
|---|---|---|
| XML de PMC | 5,639 | lo tenemos |
| PDF abierto (Europe PMC 647, Unpaywall 299) | 946 | lo tenemos |
| OpenAlex, ya registrado | 275 | lo tenemos |
| OpenAlex, por bajar | 1,409 | al cierre del 14-dic: 1,359 registrados, 32 descartados, 18 por bajar |
| Libre para leer en PMC | 1,236 | 4 por el servicio nuevo; 1,232 a mano (8 ya registrados) |
| Libre en la editorial (estimado: Microbiology Society, más de 36 meses) | 274 | a mano (21 ya registrados) |
| Sin copia abierta localizada | 4,858 | suscripción o permiso |

De los 1,820 que están en PMC, 584 tienen copia en OpenAlex: los que solo
salen a mano o con permiso bajan a 1,232.

- **D10:** cambiar la descarga de PDF de PMC al servicio nuevo (15 hoy; evita
  1,800 errores por pasada). Los 15 son manuscritos de autor (licencia de
  minería de texto) que `efetch` no entrega; su XML se bajó el 14-dic a
  `datos/fulltext/pmc_nube/` (12 traen el cuerpo), sin registrar. Para los
  demás no hay vía por programa: en una muestra de 10, ni OAI-PMH («The
  document is unsupported for the given prefix»), ni BioC, ni Europe PMC dan
  el texto.
- **D11:** de los 105 pendientes que cita la base, 37 son libres (23 de
  Microbiology Society, liberados a los 36 meses; 14 de ASM, en PMC). Lista
  en `Pendientes_gratis_a_mano.csv`, fuera del repositorio. **Al cierre del
  14-dic:** 6 ya los teníamos, 30 quedaron registrados en la base (29 del
  corpus amplio, que pasa a 8,248 con texto completo, y 1 que solo está en
  el corpus con la base), y falta 1. Se bajaron porque la base los cita:
  cuentan en la cifra «con los artículos que cita la base», no en la
  principal (desviación 5). La corrida nueva tiene que apartarlos del corpus
  A con `salidas/fuentes/apartar_del_A_manual_20261214.txt`. `grn_etl/manual.py`
  no sirve como está (ver la bitácora del 14-dic); se registraron con un
  guion aparte.
- **D13:** bajar por DOI lo que la editorial permite. ASM registra en
  Crossref una licencia de minería de texto no comercial para instituciones
  suscriptoras y una liga para eso en cada artículo; su licencia de sitio
  incluye el uso con herramientas de IA para investigación no comercial.
  Guion `salidas/fuentes/bajar_por_doi.py` (fuera del repositorio; una
  petición cada 6 segundos; se detiene al primer rechazo). **Antes de
  correrlo:** confirmar que la UNAM está suscrita a ASM y avisar a la
  biblioteca (los términos de BIDI prohíben la descarga sistemática). Solo
  funciona desde la red de la UNAM. Alcance: 11 de los pendientes de la base
  y unos 1,075 artículos de ASM del corpus.
- **Lo que D13 no cubre:** la Microbiology Society prohíbe en sus términos la
  descarga por programa y no declara licencia de minería (unos 253 artículos
  libres para leer en el corpus): la vía es pedirle permiso. Wiley (23 de los
  pendientes de la base) y Elsevier (20) tienen vía de minería propia, con
  token y suscripción.
- **Por decidir con el doctor:** si se escribe a la Microbiology Society, y
  si las oraciones de artículos libres para leer pero sin licencia abierta
  pueden ir al jurado en la nube (para ASM, su licencia de sitio lo
  contempla si la UNAM está suscrita).

**Nombres que el diccionario no tiene.** En un artículo que cita la base
(2018), el resumen dice la regulación y la red no tiene ninguna relación de
ese artículo: los nombres con que los autores bautizan a dos reguladores y a
un transportador no están en el diccionario (esos genes no tienen nombre en
la anotación del genoma), y uno de los reguladores está anotado como proteína
hipotética. Con el PDF completo y el diccionario de hoy: 35 candidatas, 3 con
regulador, ninguna de esos dos. Agregando los tres nombres: 54 candidatas, 19
con regulador.

- **D12:** contar en el servidor en cuántas filas de la base que no
  encontramos el regulador o el gen no está en el diccionario (US$0, solo
  conteos). Si son muchas: fuente pública de nombres y de la marca de
  regulador, regla registrada antes de medir.

**Lo que da un PDF cuando los nombres sí están** (dos de ASM, extractor de
candidatas en local, sin registrar):

| Artículo | Candidatas con el resumen | Candidatas con el PDF | Con regulador |
|---|---|---|---|
| ASM, 2000 | 4 | 48 | 42 |
| ASM, 1999 | 5 | 30 | 30 |

**Cómo se mide sin gastar al experto.** Ya no queda prueba limpia en
*Pseudomonas* para un prompt nuevo. Se diseña con la tanda 1, se congela con
su huella y se mide una vez en *Salmonella*, que nunca hemos visto. La
cobertura se mide en el servidor, una vez por corrida, como siempre.

## 5. Otra bacteria: *Salmonella*

Datos públicos del artículo de Romero-Vilchis et al. (2026), ya clonados fuera
del repositorio (GPL-3; se citan):

| | |
|---|---|
| Oraciones candidatas, ya con el regulador y el gen marcados | 14,349 filas de 259 artículos; 9,867 llamadas distintas |
| Red curada a mano | 909 relaciones (638 parejas) |
| Parejas curadas que aparecen entre las candidatas | 586 de 638 (92 %): ese es el techo |
| Contra qué nos comparamos | Sus dos modelos afinados y su ensamble: precisión 0.539, recall 0.803, F1 0.645 |

- **B1 (comprometido).** El jurado v1, sin cambios, lee esas oraciones; se arma
  la red y se mide igual que en el artículo. Compara un jurado sin
  entrenamiento contra dos modelos afinados. Costo: unos US$22 (tope duro
  US$25). Si D1 produce un prompt nuevo, se mide una vez más aquí sobre una
  muestra sorteada por artículo (unos US$5).
- **B2 (si alcanza el tiempo).** El flujo completo sobre los mismos 259
  artículos: nuestro diccionario para *Salmonella*, nuestra descarga y nuestras
  candidatas. Exige volver parámetro lo que hoy está fijo para PAO1. Si no
  alcanza, queda descrito y con su estimación.

La regla (qué cuenta como acierto, con y sin signo, y qué se reporta) se
registra con commit antes de la primera llamada. El resultado se reporta salga
como salga.

## 6. Calendario

| Semana | Qué |
|---|---|
| 14–20 dic | E1 terminado. Esqueleto de la página con Inicio, Cómo funciona y Explorar. Regla de *Salmonella* registrada y B1 corrido. D9: empieza la descarga de OpenAlex. D8: regla de las tablas registrada |
| 21–27 dic | Página: Resultados y Otra bacteria. D1 y D2 en la tanda 1; prompt congelado. D5. D8 paso 1. D3: corrida con los PDF nuevos, cuando termine D9 |
| 28 dic–3 ene | B2 si alcanza. D6. Memoria técnica v1.0 |
| 4–8 ene | Congelar, láminas nuevas, ensayo. Colchón |

## 7. Presupuesto de nube

Quedan unos US$39 del tope vigente (US$111.4; gastado US$72.2; sin corridas
del jurado desde el 7-dic).

| Paso | US$ |
|---|---|
| B1: *Salmonella*, tres jueces | 22 |
| D1 y D2: vueltas del prompt en la tanda 1 | 2 |
| D5: segunda lectura | 8 |
| D3: jurado de lo nuevo | 3 |
| **Dentro del tope** | **35** |
| D6: las 2,743 sin juicio | 6 |
| Prompt nuevo en *Salmonella* (muestra) | 5 |
| **Con todo** | **46** (US$7 arriba del tope) |

## 8. Lo que depende de otros

- Acceso de la UNAM a los 90 artículos de paga (D4).
- Saber si la UNAM está suscrita a las revistas de ASM (D13).
- Decisión del doctor: signo del jurado, flujo sin clasificador, y qué de la
  página puede ser público.
- La anotación de la tanda 3 sigue sin llegar; el plan no depende de ella.

## 9. Riesgos

- **En *Salmonella* podemos salir peor** que los modelos afinados. Se reporta
  igual; la comparación sigue siendo útil.
- **El prompt con ejemplos puede no mover nada** medible: la tanda 1 tiene
  pocos errores del jurado.
- **Los PDF nuevos pueden subir la cobertura muy poco** si no son los que cita
  la base.
- **Fiestas:** tres semanas reales de trabajo, no cuatro.
