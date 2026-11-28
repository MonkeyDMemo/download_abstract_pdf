# -*- coding: utf-8 -*-
"""Paso 1: localiza elementos y oraciones candidatas. No verifica nada.

Lo que entrega es el DONDE. Que una oracion salga aqui no afirma que exista la
relacion, ni cual es su signo: eso pertenece al paso 2. La columna
`signo_sugerido` es lo que dice el lexico del disparador, no lo que dice el
articulo, y en esta literatura las dos cosas se contradicen a menudo -- "the
expression of mexEF-oprN was increased in the mexT mutant" lleva un verbo de
aumento y significa represion. Por eso va etiquetada NO VERIFICADO y no se usa
para nada aguas abajo.

**Escribe en las tablas del bronce, no en memoria.** La exportacion sale
despues de consultar esas tablas. Si la exportacion tuviera su propio camino,
un dia el archivo y la base dirian cosas distintas y no habria forma de saber
cual miente.

Se guardan TODAS las oraciones en `texto_unidades`, incluidas las que ningun
filtro deja pasar a candidata. Asi cambiar un umbral es una consulta y no una
relectura del corpus, y `n_oracion` indexa el documento completo.

No imprime: recibe un callable `log`.

Solo biblioteca estandar.
"""

import collections
import hashlib
import io
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
_RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, _RAIZ)
# `lexico` sigue viviendo en etapa2, que esta congelada. Se importa en vez de
# copiarse: dos diccionarios que divergen es el defecto que este proyecto no se
# puede permitir. Su mudanza a grn_bronce esta anotada como pendiente.
sys.path.insert(0, os.path.join(_RAIZ, "etapa2"))

from grn_bronce import db as _db                  # noqa: E402
from grn_bronce import texto as _texto            # noqa: E402
from grn_bronce import vocabulario as _vocab      # noqa: E402
from grn_comun import procedencia as _procedencia # noqa: E402

# Sube cada vez que una fila del bronce pasa a decir algo distinto del mismo
# texto. No es "la misma corrida otra vez": son versiones del metodo, y quedan
# todas en la base para poder compararlas. `etapa2/evaluacion/
# muestrear_candidatas.py` sigue anclado a la corrida 1 y su muestra de 50 no
# se mueve.
#
#   1 -> 2  el operon deja de guardarse como 'gen' o 'proteina'.
#   2 -> 3  `regulation` sale de `funciones_semilla.csv` al catalogo de
#           contexto regulatorio, con tipo propio; y el emparejamiento del
#           vocabulario normaliza mayusculas y guiones, asi que aparecen
#           menciones que antes no salian y categorias que antes salian vacias.
#   3 -> 4  `virulence` se parte en `virulence_molecule`,
#           `virulence_phenotype` y `virulence_general`; el escenario clinico
#           sale a `infection_type`, ampliado con 36 terminos contados contra
#           el corpus. La categoria de una mencion cambia sin que cambie el
#           texto, asi que las dos corridas no son comparables por categoria.
VERSION = "4"
METODO = "baseline-deterministico"

# El mismo método con el texto de los PDF para los documentos sin XML
# (`exportar --con-pdf`). Es otra clave de idempotencia a propósito: una
# corrida con PDF nunca empata con una sin PDF, y su `--rehacer` no puede
# borrar las corridas de solo XML, que son las publicadas. Las filas de un
# documento con XML son idénticas en las dos: el PDF solo entra donde no hay
# XML, y entonces su `fuente_texto` es 'pdf'.
METODO_CON_PDF = METODO + "+pdf"

# Con la capa de alias adicionales (`grn_bronce/alias.py`, `exportar
# --alias-adicionales`) el diccionario reconoce más nombres, así que es otro
# método por la misma razón que el PDF: no empata ni borra las corridas sin
# la capa, que son las ya medidas. Quien lee una corrida (el flujo) sabe por
# el sufijo si tiene que cargar el mismo diccionario.
SUFIJO_ALIAS = "+alias"


def metodo(con_pdf=False, alias_adicionales=False):
    """El método de una corrida del bronce con esas opciones."""
    m = METODO_CON_PDF if con_pdf else METODO
    return m + SUFIJO_ALIAS if alias_adicionales else m


def usa_alias(metodo_de_la_corrida):
    """Si una corrida se identificó con la capa de alias adicionales."""
    return (metodo_de_la_corrida or "").endswith(SUFIJO_ALIAS)

# Dónde deja `grn_pdf` sus `.txt`, bajo la raíz de datos.
CARPETA_PDF_TXT = os.path.join("fulltext", "pdf_txt")

_PMID = re.compile(r"^\d{1,12}$")

# Una oracion mas corta que esto casi nunca es prosa; mas larga suele ser una
# tabla que el extractor de JATS aplano. Los mismos topes que ya usaba la
# etapa 2, para que las cifras sean comparables. Se aplican al elegir
# candidatas, no al guardar: la unidad se persiste igual.
MIN_ORACION = 40
MAX_ORACION = 700

# Tope de genes distintos por oracion. Hay parrafos que son listas de treinta
# ("the 30 most influential hubs"): ahi la coocurrencia no dice nada.
MAX_MENCIONES = 8

# Secciones que no aportan relaciones y si mucho ruido de nombres.
SECCIONES_FUERA = frozenset(["excluir"])


def recursos_de_la_identificacion(alias_adicionales=False):
    """{nombre: ruta} de todo lo que la identificación lee del disco.

    Es la lista que se sella en `parametros` de cada corrida. Sin ella, una
    corrida no podía decir con qué diccionario, vocabularios o secciones se
    hizo, y cambiar uno de ellos sin subir `VERSION` pasaba inadvertido: la
    corrida vieja seguía contando como hecha con los recursos de hoy (PLAN,
    punto 5).
    """
    rec = os.path.join(AQUI, "recursos")
    rutas = {"genes_pao1.tsv": os.path.join(rec, "genes_pao1.tsv"),
             "operones_pao1.tsv": os.path.join(rec, "operones_pao1.tsv"),
             "secciones.tsv": _texto.RUTA_SECCIONES}
    for nombre, _columnas in _vocab.VOCABULARIOS:
        rutas[nombre] = os.path.join(_vocab.RECURSOS, nombre)
    if alias_adicionales:
        from grn_bronce import alias as _alias
        rutas["alias_adicionales.tsv"] = _alias.RUTA
    return rutas


def huellas_de_recursos(alias_adicionales=False):
    """{nombre: huella} de los recursos, con los saltos de línea normalizados:
    un checkout con CRLF y otro con LF del mismo archivo dan la misma."""
    return dict((n, _procedencia.huella_texto(r)) for n, r in sorted(
        recursos_de_la_identificacion(alias_adicionales).items()))


def recursos_cambiados(anteriores, actuales):
    """Los recursos cuya huella cambió entre dos corridas, ordenados.

    `None` si la corrida anterior no registró huellas: es anterior al sellado
    y no se puede saber, que es distinto de «no cambió nada».
    """
    if not anteriores:
        return None
    return sorted(n for n in set(anteriores) | set(actuales)
                  if anteriores.get(n) != actuales.get(n))


def etiquetas_excluidas():
    """Cuántas etiquetas de `secciones.tsv` caen en `SECCIONES_FUERA`."""
    return sum(1 for clase in _texto.cargar_clases().values()
               if clase in SECCIONES_FUERA)


def textos_de_pdf(pdf_ok, carpeta, con_xml):
    """{pmid: ruta del `.txt`} de los PDF que el bronce puede leer.

    `pdf_ok` es {pmid: ruta del PDF} de `descargas` con estatus 'ok'
    (`db.fulltext_disponible(con, "pdf")`), y `con_xml` lo mismo para el XML.
    Entra un PMID si su PDF está `ok`, no tiene XML `ok` y su
    `<carpeta>/<pmid>.txt` existe. La ruta se arma con el PMID validado y la
    convención de nombres, nunca con `descargas.ruta`, por la misma regla que
    el tablero (CLAUDE.md, «Arquitectura»). El directorio solo dice qué se
    convirtió; qué se bajó de verdad lo dice `descargas`.
    """
    salida = {}
    for pmid in sorted(pdf_ok):
        if pmid in con_xml or not _PMID.match(str(pmid)):
            continue
        ruta = os.path.join(carpeta, "%s.txt" % pmid)
        if os.path.isfile(ruta):
            salida[str(pmid)] = ruta
    return salida


def sello_textos_pdf(textos):
    """{documentos, huella} de los `.txt` de PDF que lee una corrida.

    La huella es la de la lista ordenada de `pmid:huella_texto`: cambia si
    entra o sale un documento o si se reconvierte uno con otro texto. Va en
    los `parametros` de la corrida, como las huellas de los recursos, para que
    una corrida con PDF diga con qué texto se hizo.
    """
    h = hashlib.sha256()
    for pmid in sorted(textos):
        h.update(("%s:%s\n" % (pmid, _procedencia.huella_texto(textos[pmid])))
                 .encode("utf-8"))
    return {"documentos": len(textos), "huella": h.hexdigest()[:16]}


def cargar_lexico(alias_adicionales=False):
    """El diccionario PAO1, desde los recursos versionados del bronce.

    Con `alias_adicionales`, también los nombres de la capa de
    `grn_bronce/alias.py` (`agregar_alias`). Sin ella es exactamente el de
    siempre."""
    from lexico import Lexico
    rutas = recursos_de_la_identificacion()
    lex = Lexico.cargar(rutas["genes_pao1.tsv"], rutas["operones_pao1.tsv"])
    if alias_adicionales:
        from grn_bronce import alias as _alias
        agregar_alias(lex, _alias.leer(), ids_por_locus())
    return lex


def ids_por_locus():
    """{locus_tag: id canónico}: el inverso de `cargar_locus_tags`."""
    return dict((lt, idc) for idc, lt in cargar_locus_tags().items())


def agregar_alias(lex, filas, idc_de):
    """Registra en `lex` los alias de la capa, cada uno en sus dos escrituras
    exactas (`alias.formas`) y con el id canónico de su gen. Devuelve cuántas
    superficies agregó.

    `etapa2/lexico.py` está congelado y no sabe de la capa: se usa su
    `_registrar` con `sensible=True`, que es como guarda las superficies que
    exigen su escritura exacta. Una superficie que ya resuelve a otra entidad
    no se registra: es ValueError, porque `_registrar` la volvería ambigua y
    el léxico dejaría de reconocer un gen que hoy reconoce. `alias.generar`
    ya lo impide; esto lo comprueba contra el léxico que de verdad se usa.
    """
    from grn_bronce import alias as _alias
    agregadas = 0
    for fila in filas:
        idc = idc_de.get(fila["locus_tag"])
        if idc is None:
            raise ValueError("La capa de alias nombra un locus que el "
                             "diccionario no tiene.")
        for forma in _alias.formas(fila["alias"]):
            previo = lex._resolver(forma)
            if previo == idc:
                continue
            if previo is not None:
                raise ValueError("Un alias de la capa ya es una superficie "
                                 "de otra entidad del diccionario.")
            lex._registrar(forma, idc, True)
            agregadas += 1
    return agregadas


def cargar_entidades_sin_locus():
    """Los símbolos del diccionario que no tienen locus tag.

    Son las entradas manuales de tipo complejo o familia (IHF, PrrF, PrrH):
    entidades de verdad, sin un locus propio porque son varios genes. Quien
    decide «no tiene locus, entonces es un operón» las tiene que descontar;
    la capa las contaba como operones.
    """
    ruta = os.path.join(AQUI, "recursos", "genes_pao1.tsv")
    salida = set()
    with io.open(ruta, encoding="utf-8") as f:
        cols = f.readline().rstrip("\n").split("\t")
        for linea in f:
            if not linea.strip():
                continue
            d = dict(zip(cols, linea.rstrip("\n").split("\t")))
            simbolo = (d.get("simbolo") or "").strip()
            if simbolo and not (d.get("locus_tag") or "").strip():
                salida.add(simbolo)
    return frozenset(salida)


def cargar_locus_tags():
    """{id_canonico: locus_tag}.

    El id canonico del lexico es el simbolo cuando existe y el locus tag
    cuando no. `PLAN.md` pide normalizar a locus tag, asi que hace falta el
    puente. No se cambia el id canonico: eso romperia el cruce con todo lo que
    ya se midio.
    """
    ruta = os.path.join(AQUI, "recursos", "genes_pao1.tsv")
    mapa = {}
    with io.open(ruta, encoding="utf-8") as f:
        cols = f.readline().rstrip("\n").split("\t")
        for linea in f:
            if not linea.strip():
                continue
            d = dict(zip(cols, linea.rstrip("\n").split("\t")))
            lt, simbolo = d.get("locus_tag") or "", d.get("simbolo") or ""
            if lt:
                mapa[lt] = lt
                if simbolo:
                    mapa[simbolo] = lt
    return mapa


def _es_proteina(superficie):
    """La forma proteina va capitalizada (`MexT`), el gen no (`mexT`).

    Es la convencion de la nomenclatura bacteriana y la unica senal que da el
    texto. No es infalible --una oracion que empieza por el gen lo capitaliza
    igual-- y por eso se guarda la superficie tal cual junto al locus tag.
    """
    return bool(superficie) and superficie[0].isupper()


def _entre(ini, fin, marcas):
    a, b = min(ini, fin), max(ini, fin)
    return sum(1 for m in marcas if a < m[0] < b)


def calcular_score(hay_disparador, disparador_entre, n_tf, n_evidencia,
                   intercalados):
    """Un numero transparente entre 0 y 1, para ordenar. NO calibrado.

    Formula escrita a mano, no aprendida: en esta capa no hay etiquetas con que
    aprender nada. Sirve para pedir "las k mejores"; **no se ha comprobado que
    ordenar por ella mejore la precision**, y hasta comprobarlo no debe usarse
    como umbral de decision.

    Los pesos salen de lo ya medido: exigir disparador en cualquier parte de la
    oracion movio la precision del entregable de 31.7 % a 33.0 %, o sea dentro
    del intervalo de confianza. Por eso el peso grande se lo lleva el
    disparador ENTRE los dos genes, que es mas estricto y cuyo efecto esta sin
    medir, y no la mera presencia.
    """
    s = 0.0
    if disparador_entre:
        s += 0.40
    elif hay_disparador:
        s += 0.20
    if n_tf == 1:
        s += 0.20
    if n_evidencia:
        s += 0.15
    s += 0.15 * (1.0 - min(intercalados, 5) / 5.0)
    return round(min(s, 1.0), 3)


def piezas_de_documento(fila, ruta_txt, clases, fuente="xml"):
    """[(fuente_texto, seccion, cuerpo, tramos)] en el orden del contrato.

    Abstract siempre; texto completo despues, y solo si `descargas` lo da por
    bueno. Si el documento tiene `.txt`, su resumen sale de ahi y no de la
    base: los dos son el mismo texto y contarlo dos veces inflaria la
    evidencia de cada arista.

    `fuente` es la del `.txt`: 'xml' (el de PMC) o 'pdf' (el que `grn_pdf`
    convirtió, para un documento sin XML). Los dos tienen el mismo formato y
    se leen igual; solo cambia la etiqueta de las filas.
    """
    piezas = []
    if ruta_txt and os.path.exists(ruta_txt):
        with io.open(ruta_txt, encoding="utf-8") as f:
            md = f.read()
        tiene_resumen = False
        for etiqueta, cuerpo, tramos in _texto.bloques_con_offset(md):
            clase = (clases.get(etiqueta, _texto.CLASE_DESCONOCIDA)
                     if etiqueta else _texto.CLASE_DESCONOCIDA)
            if clase == "abstract":
                tiene_resumen = True
            piezas.append((fuente, clase, cuerpo, tramos))
        if not tiene_resumen and (fila["abstract"] or "").strip():
            piezas.insert(0, ("abstract", "abstract", fila["abstract"], None))
        return piezas
    if (fila["abstract"] or "").strip():
        piezas.append(("abstract", "abstract", fila["abstract"], None))
    return piezas


def _menciones_de_oracion(oracion, lex, vocab, locus):
    """Las cinco clases, en la forma que espera `db.guardar_menciones()`."""
    genes = lex.menciones(oracion)
    disp = vocab.disparadores_en(oracion)
    func = vocab.funciones_en(oracion)
    evid = vocab.evidencia_en(oracion)
    ctx = vocab.contexto_en(oracion)
    orgs = _vocab.organismos_en(oracion)

    filas = []
    for i, f_, s_, idc, _tf in genes:
        if lex.es_operon(idc):
            # Un operon se guarda COMO operon. Su id normalizado es su nombre
            # --`mexEF-oprN`-- y no un locus tag: la expansion a los genes que
            # contiene va en columna aparte, porque el texto dice una cosa y el
            # grafo necesita la otra y ninguna sustituye a la otra. Aplanarlo a
            # gen aqui perderia lo que el articulo dijo de verdad, y perderia
            # tambien la unica senal de que al catalogo le falta esa entrada.
            tipo, idn = "operon", idc
        else:
            tipo = "proteina" if _es_proteina(s_) else "gen"
            idn = locus.get(idc, idc)
        filas.append({"tipo": tipo, "texto": s_, "id_normalizado": idn,
                      "offset_ini": i, "offset_fin": f_})
    # `contexto_regulatorio` es tipo propio y no una categoria mas de
    # `funcion`: dice que la oracion habla de regulacion, no de que proceso
    # biologico habla. Mezclarlos era lo que hacia que la categoria mas grande
    # del catalogo no discriminara nada.
    for etiqueta, datos in (("disparador", disp), ("funcion", func),
                            ("evidencia", evid), ("organismo", orgs),
                            ("contexto_regulatorio", ctx)):
        for i, f_, s_, extra in datos:
            filas.append({"tipo": etiqueta, "texto": s_,
                          "id_normalizado": extra,
                          "offset_ini": i, "offset_fin": f_})
    return filas, genes, disp, evid


def procesar_documento(con, corrida_id, fila, ruta_txt, lex, vocab, locus,
                       clases, cuenta, fuente_txt="xml"):
    """Persiste las unidades, menciones y candidatas de un documento.

    `fuente_txt` es la del `.txt` ('xml' o 'pdf'); ver `piezas_de_documento`.
    """
    n_oracion = 0
    hubo_mencion = False

    for fuente, seccion, cuerpo, tramos in piezas_de_documento(
            fila, ruta_txt, clases, fuente_txt):
        for ini, fin, oracion in _texto.oraciones_con_offset(cuerpo):
            if tramos is not None:
                a, b, contiguo = _texto.traducir_span(tramos, ini, fin)
                if a is None:
                    a, b, contiguo = ini, fin, False
            else:
                a, b, contiguo = ini, fin, True

            unidad_id = _db.guardar_unidad(con, corrida_id, {
                "pmid": fila["pmid"], "fuente_texto": fuente,
                "seccion": seccion, "num_oracion": n_oracion,
                "texto": oracion, "offset_ini": a, "offset_fin": b,
                "contiguo": contiguo})
            indice = n_oracion
            n_oracion += 1
            if not contiguo:
                cuenta["unidades_no_contiguas"] += 1

            filas_m, genes, disp, evid = _menciones_de_oracion(
                oracion, lex, vocab, locus)
            ids = _db.guardar_menciones(con, corrida_id, METODO, unidad_id,
                                        filas_m)
            if filas_m:
                hubo_mencion = True

            # --- de unidad a candidata
            largo = len(oracion)
            if largo < MIN_ORACION:
                cuenta["oraciones_cortas"] += 1
                continue
            if largo > MAX_ORACION:
                cuenta["oraciones_largas"] += 1
                continue
            if seccion in SECCIONES_FUERA:
                cuenta["oraciones_en_seccion_excluida"] += 1
                continue
            cuenta["oraciones_examinadas"] += 1

            distintos = set(g[3] for g in genes)
            if len(distintos) < 2:
                cuenta["oraciones_sin_par"] += 1
                continue
            if len(distintos) > MAX_MENCIONES:
                cuenta["oraciones_con_demasiados_genes"] += 1
                continue

            tfs = sorted(set(g[3] for g in genes if g[4]))
            regulador = blanco = ""
            if not disp:
                cuenta["sin_disparador"] += 1
            elif len(tfs) == 1:
                regulador = tfs[0]
                otros = sorted(distintos - {regulador})
                if len(otros) == 1:
                    blanco = otros[0]
                else:
                    cuenta["sin_blanco_unico"] += 1
            elif len(tfs) > 1:
                cuenta["dos_o_mas_tf"] += 1
            else:
                cuenta["sin_tf"] += 1

            entre, disp_entre = 0, False
            if regulador and blanco:
                pr = [g for g in genes if g[3] == regulador]
                pb = [g for g in genes if g[3] == blanco]
                if pr and pb:
                    x, y = pr[0][0], pb[0][0]
                    disp_entre = _entre(x, y, disp) > 0
                    entre = _entre(x, y, genes)

            _db.guardar_candidata(con, corrida_id, METODO, unidad_id, {
                "disparador": ";".join(sorted(set(d[2] for d in disp))),
                "signo_sugerido": ";".join(sorted(set(d[3] for d in disp))),
                "regulador_candidato": regulador,
                "blanco_candidato": blanco,
                "score": calcular_score(bool(disp), disp_entre, len(tfs),
                                        len(evid), entre),
            }, ids)
            _ = indice
    return hubo_mencion


def identificar(con, corrida_id, documentos, fulltext, lex, vocab, locus,
                log=lambda m: None, pdf_txt=None):
    """Recorre el corpus y lo escribe en las tablas. Devuelve los contadores.

    `pdf_txt` es {pmid: ruta del `.txt` del PDF} (`textos_de_pdf`), o None
    para no leer ningún PDF, que es lo de siempre. Un documento con XML
    `ok` en `descargas` se lee del XML aunque su PMID esté en `pdf_txt`:
    nunca los dos, porque el mismo artículo dos veces inflaría la evidencia.
    """
    clases = _texto.cargar_clases()
    cuenta = collections.Counter()

    for i, fila in enumerate(documentos, 1):
        if i % 200 == 0:
            log("  %d de %d documentos" % (i, len(documentos)))
        ruta = fulltext.get(fila["pmid"])
        fuente = "xml"
        cuenta["documentos"] += 1
        if not ruta and pdf_txt and fila["pmid"] in pdf_txt:
            ruta, fuente = pdf_txt[fila["pmid"]], "pdf"
            cuenta["documentos_con_texto_pdf"] += 1
        elif ruta and os.path.exists(ruta):
            cuenta["documentos_con_fulltext"] += 1
        elif ruta:
            cuenta["ruta_de_fulltext_no_existe"] += 1
        try:
            hubo = procesar_documento(con, corrida_id, fila, ruta, lex, vocab,
                                      locus, clases, cuenta, fuente)
            con.commit()
        except Exception as e:                       # noqa: BLE001
            con.rollback()
            cuenta["documentos_con_error"] += 1
            log("  ERROR en %s: %s" % (fila["pmid"], e))
            continue
        if not hubo:
            cuenta["documentos_sin_ninguna_mencion"] += 1

    return cuenta
