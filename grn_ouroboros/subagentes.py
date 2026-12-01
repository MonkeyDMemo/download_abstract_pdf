"""El jurado de subagentes (`docs/jurado-subagentes.md`).

Un juez de la rúbrica hecho de agentes de Strands con tareas chicas, en vez
de tres modelos que contestan lo mismo. Para cada ítem de una hoja:

1. **nombres** (Qwen3-235B): qué es cada entidad en este texto, con lo que el
   diccionario de PAO1 dice de su nombre (`herramientas.buscar_locus`, el
   producto y el operón). Las consultas las hace el programa, no el modelo:
   una sola llamada por ítem, con costo fijo.
2. **lector** (Qwen3-235B): la anotación completa, con el prompt v1 y el
   informe de nombres.
3. **dirección** (gpt-oss-120b): solo quién regula a quién y el signo; solo
   si el lector dijo `si` o `dudoso`.
4. **coordinador** (gpt-oss-120b): el veredicto final, con el prompt v1 y los
   tres informes. Es la respuesta que se juzga (`anotar.juzgar`).
5. **evidencia** (Qwen3-235B), opcional: si el coordinador dijo `si`, cuántas
   oraciones de **otros artículos** del bronce sobre el mismo par de locus
   coinciden, contradicen o no dicen. Corre después del coordinador, así que
   no puede cambiar el veredicto: sale aparte, en la trayectoria
   (`respaldo_corpus`).

`Jurado` es un `anotador(item) -> respuesta` de `anotar.ejecutar`: la caché
por ítem, el paralelo, `anotaciones.csv` y la abstención son los de siempre.
Además, cada llamada de un subagente se guarda en `subllamadas.jsonl` con la
llave de su propio sistema, modelo y mensaje: si se cambia el prompt de un
subagente, los que no cambiaron no se vuelven a pagar.

El gasto se cuenta por modelo, con su precio (`gasto.PRECIOS`), y el tope
(`Gasto`) se reserva antes de cada llamada, como en `gasto.Tope`.

Ningún modelo es Claude: cada llamador pasa por `agente.crear_lector`, que
aplica el candado de `agente.validar_modelo_bedrock`. Nada aquí lee la base
curada, las tandas anotadas ni los juicios del experto.

Biblioteca estándar (Strands solo dentro de `crear_llamadores`).
"""

import collections
import csv
import hashlib
import io
import json
import os
import re
import threading

from grn_ouroboros import agente, anotar, gasto as _gasto, rubrica

VERSION = 1
_AQUI = os.path.dirname(os.path.abspath(__file__))
RUTA_PROMPTS = os.path.join(_AQUI, "prompts", "subagentes")
SUBLLAMADAS = "subllamadas.jsonl"
GASTO = "gasto.json"

QWEN = "qwen.qwen3-235b-a22b-2507-v1:0"
GPT_OSS = "openai.gpt-oss-120b-1:0"
GPT_OSS_20 = "openai.gpt-oss-20b-1:0"

# nombre: (modelo, configuración, ¿lleva el prompt v1 delante?, archivo)
SUBAGENTES = collections.OrderedDict([
    ("nombres", (QWEN, "principal", False, "nombres.md")),
    ("lector", (QWEN, "principal", True, "lector.md")),
    ("direccion", (GPT_OSS, "razonador", True, "direccion.md")),
    ("coordinador", (GPT_OSS, "razonador", True, "coordinador.md")),
    ("evidencia", (QWEN, "principal", False, "evidencia.md")),
])
# v2 (28-nov, con la tanda 1): un segundo lector de otra familia
# (gpt-oss-20b) y un coordinador que lee a los dos.
SUBAGENTES_V2 = collections.OrderedDict([
    ("nombres", SUBAGENTES["nombres"]),
    ("lector", SUBAGENTES["lector"]),
    ("lector_b", (GPT_OSS_20, "razonador", True, "lector.md")),
    ("direccion", SUBAGENTES["direccion"]),
    ("coordinador", (GPT_OSS, "razonador", True, "coordinador_v2.md")),
    ("evidencia", SUBAGENTES["evidencia"]),
])
VERSIONES = {1: SUBAGENTES, 2: SUBAGENTES_V2}


def de_version(version):
    if version not in VERSIONES:
        raise ValueError("La versión del jurado de subagentes es %s."
                         % ", ".join(str(v) for v in sorted(VERSIONES)))
    return VERSIONES[version]
CON_DIRECCION = ("si", "dudoso")
MAX_EVIDENCIA = 5
MAX_COINCIDENCIAS = 3
_LOCUS = re.compile(r"^PA[0-9]{4}(?:\.[0-9])?$")
JUICIOS_EVIDENCIA = ("coincide", "contradice", "no_dice")


def sistemas(ruta_v1=agente.RUTA_PROMPT_V1, carpeta=RUTA_PROMPTS, version=1):
    """{subagente: texto del sistema}."""
    v1 = agente.leer_prompt(ruta_v1)
    salida = collections.OrderedDict()
    for nombre, (_m, _c, con_v1, archivo) in de_version(version).items():
        propio = agente.leer_prompt(os.path.join(carpeta, archivo))
        salida[nombre] = (v1.rstrip("\n") + "\n" + propio) if con_v1 \
            else propio
    return salida


def huella(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def configuraciones(version=1):
    return collections.OrderedDict(
        (n, agente.configuracion(c)) for n, (_m, c, _v, _a)
        in de_version(version).items())


def entradas(sistemas_, region, huellas_recursos, con_evidencia,
             huella_evidencia=None, huella_contexto=None, version=1):
    """Las entradas de la caché por ítem de `anotar.ejecutar`: cambian si
    cambia el prompt, el modelo o la decodificación de cualquier
    subagente."""
    subs = de_version(version)
    confs = configuraciones(version)
    e = {
        "prompt": collections.OrderedDict(
            (n, huella(t)) for n, t in sistemas_.items()),
        "modelo": collections.OrderedDict(
            (n, {"model_id": subs[n][0], "region": region})
            for n in subs),
        "ollama": None,
        "decodificacion": collections.OrderedDict(
            (n, agente.decodificacion(c, "ninguna", "bedrock"))
            for n, c in confs.items()),
        "esquema": {"version": rubrica.VERSION_ESQUEMA,
                    "huella": rubrica.huella_esquema()},
        "herramientas": ("subagentes-v%d" % VERSION if version == 1
                         else "subagentes-v%d" % version),
        "recursos": huellas_recursos,
        "proveedor": "bedrock",
        "evidencia": huella_evidencia if con_evidencia else None,
    }
    if huella_contexto:
        e["contexto"] = {"plantilla": "vecinas", "archivo": huella_contexto}
    return e


# ------------------------------------------------------------------ gasto

class Gasto(object):
    """El tope de una corrida con modelos de precios distintos, seguro entre
    hilos. Reserva lo más que puede costar una llamada antes de hacerla."""

    def __init__(self, usd):
        if usd is None or usd <= 0:
            raise ValueError("El tope de gasto es un monto positivo en USD.")
        self.usd = float(usd)
        self.gastado = 0.0
        self.reservado = 0.0
        self.por_subagente = collections.OrderedDict(
            (n, {"llamadas": 0, "de_cache": 0, "usd": 0.0,
                 "entrada": 0, "salida": 0}) for n in SUBAGENTES_V2)
        self._candado = threading.Lock()

    def reservar(self, maximo):
        with self._candado:
            if self.gastado + self.reservado + maximo > self.usd:
                raise _gasto.TopeAlcanzado(
                    "Se alcanzó el tope de gasto: US$%.4f gastados de "
                    "US$%.2f." % (self.gastado, self.usd))
            self.reservado += maximo

    def liberar(self, maximo, subagente, uso, usd):
        with self._candado:
            self.reservado = max(0.0, self.reservado - maximo)
            self.gastado += usd
            d = self.por_subagente[subagente]
            d["llamadas"] += 1
            d["usd"] += usd
            d["entrada"] += int((uso or {}).get("entrada") or 0)
            d["salida"] += int((uso or {}).get("salida") or 0)

    def de_cache(self, subagente):
        with self._candado:
            self.por_subagente[subagente]["de_cache"] += 1

    def resumen(self):
        with self._candado:
            return {"tope_usd": self.usd, "usd": round(self.gastado, 6),
                    "por_subagente": collections.OrderedDict(
                        (n, dict(d, usd=round(d["usd"], 6)))
                        for n, d in self.por_subagente.items())}


class Cache(object):
    """Las respuestas de cada subagente, por la llave de su llamada. Archivo
    de solo anexar; gana la última línea de cada llave."""

    def __init__(self, ruta):
        self.ruta = ruta
        self._datos = {}
        self._candado = threading.Lock()
        if os.path.exists(ruta):
            with io.open(ruta, encoding="utf-8") as f:
                for linea in f:
                    try:
                        r = json.loads(linea)
                        self._datos[r["llave"]] = r["respuesta"]
                    except (ValueError, KeyError, TypeError):
                        continue

    def __len__(self):
        return len(self._datos)

    def get(self, llave):
        with self._candado:
            return self._datos.get(llave)

    def guardar(self, llave, subagente, respuesta):
        linea = json.dumps({"llave": llave, "subagente": subagente,
                            "respuesta": respuesta}, ensure_ascii=False)
        with self._candado:
            self._datos[llave] = respuesta
            with io.open(self.ruta, "a", encoding="utf-8") as f:
                f.write(linea + "\n")


def llave_llamada(subagente, sistema, mensaje):
    modelo, config, _v, _a = SUBAGENTES_V2[subagente]
    texto = json.dumps({"subagente": subagente, "modelo": modelo,
                        "config": agente.configuracion(config),
                        "sistema": huella(sistema), "mensaje": mensaje},
                       sort_keys=True, ensure_ascii=False)
    return huella(texto)


# -------------------------------------------------------------- evidencia

class Evidencia(object):
    """Las oraciones del bronce por par de locus, sin orden, de un
    `red_evidencias.tsv` (columnas tf, blanco, pmid, oracion). Los nombres se
    pasan a locus con el diccionario; un nombre ambiguo o sin locus no
    entra."""

    def __init__(self, ruta, recursos):
        self.ruta = ruta
        self._recursos = recursos
        self._por_par = None
        self._locus = {}

    def locus_de(self, nombre):
        nombre = (nombre or "").strip()
        if nombre not in self._locus:
            filas = self._recursos.diccionario.buscar(nombre)
            unicos = sorted(set(f["locus_tag"] for f in filas
                                if _LOCUS.match(f["locus_tag"] or "")))
            self._locus[nombre] = unicos[0] if len(unicos) == 1 else None
        return self._locus[nombre]

    def _indice(self):
        if self._por_par is None:
            por_par = collections.defaultdict(dict)
            with io.open(self.ruta, encoding="utf-8-sig", newline="") as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    a, b = self.locus_de(r["tf"]), self.locus_de(r["blanco"])
                    if not a or not b or a == b:
                        continue
                    texto = (r.get("oracion") or "").strip()
                    if texto:
                        por_par[frozenset((a, b))].setdefault(
                            (r["pmid"], texto), None)
            self._por_par = dict((k, sorted(v)) for k, v in por_par.items())
        return self._por_par

    def filas(self, locus_a, locus_b):
        """[(pmid, oración)] del par, en orden de PMID."""
        return list(self._indice().get(frozenset((locus_a, locus_b)), []))

    def de(self, locus_a, locus_b, excluir_pmid=None, maximo=MAX_EVIDENCIA):
        """Hasta `maximo` oraciones de otros artículos: una por artículo
        primero, en orden de PMID; luego las demás."""
        filas = [f for f in self._indice().get(frozenset((locus_a, locus_b)),
                                               [])
                 if f[0] != (excluir_pmid or "")]
        primeras, resto, vistos = [], [], set()
        for pmid, texto in filas:
            (resto if pmid in vistos else primeras).append(texto)
            vistos.add(pmid)
        return (primeras + resto)[:maximo]


def leer_pmids(ruta):
    """{id_item: pmid} de una llave; solo esas dos columnas."""
    with io.open(ruta, encoding="utf-8-sig", newline="") as f:
        return dict(((r.get("id_item") or "").strip(),
                     (r.get("pmid") or "").strip())
                    for r in csv.DictReader(f))


# ----------------------------------------------------------------- jurado

def informe_diccionario(nombre, recursos):
    """Lo que el diccionario de PAO1 dice de un nombre, para el subagente de
    nombres: hasta 3 coincidencias con su producto y su primer operón."""
    filas = recursos.diccionario.buscar(nombre)
    coincidencias = []
    for f in filas[:MAX_COINCIDENCIAS]:
        operones = recursos.operones_por_locus.get(f["locus_tag"], [])
        coincidencias.append({
            "locus": f["locus_tag"], "simbolo": f["simbolo"],
            "producto": f["producto"] if f.get("de_refseq") else "",
            "operon": operones[0]["operon"] if operones else ""})
    return {"nombre": (nombre or "").strip(),
            "coincidencias": coincidencias,
            "mas_coincidencias": max(0, len(filas) - MAX_COINCIDENCIAS)}


def _json(objeto):
    return json.dumps(objeto, ensure_ascii=False, indent=1)


def _sin_respuesta(nombre):
    return "(el subagente de %s no dio una respuesta válida)" % nombre


class Jurado(object):
    """El `anotador(item)` de `anotar.ejecutar`.

    `llamadores` es {subagente: lector(texto) -> respuesta}
    (`crear_llamadores`, o uno falso en las pruebas). `evidencia` y
    `pmid_de` son opcionales: sin ellos no corre el subagente de
    evidencia."""

    def __init__(self, llamadores, sistemas_, recursos, gasto, cache,
                 evidencia=None, pmid_de=None, version=1):
        self.llamadores = llamadores
        self.sistemas = sistemas_
        self.recursos = recursos
        self.gasto = gasto
        self.cache = cache
        self.evidencia = evidencia
        self.pmid_de = pmid_de or {}
        self.subagentes = de_version(version)
        self._max_tokens = dict(
            (n, c["num_predict"]) for n, c in configuraciones(version).items())

    def _llamar(self, subagente, mensaje, trayectoria):
        sistema = self.sistemas[subagente]
        llave = llave_llamada(subagente, sistema, mensaje)
        respuesta = self.cache.get(llave)
        desde_cache = respuesta is not None
        if desde_cache:
            self.gasto.de_cache(subagente)
            usd = 0.0
        else:
            precio = _gasto.precio(self.subagentes[subagente][0])
            maximo = _gasto.maximo_por_llamada(
                len(sistema) + len(mensaje), self._max_tokens[subagente],
                precio)
            self.gasto.reservar(maximo)
            try:
                respuesta = self.llamadores[subagente](mensaje)
            except BaseException:
                self.gasto.liberar(maximo, subagente, None, 0.0)
                raise
            usd = _gasto.costo(respuesta.get("uso"), precio)
            self.gasto.liberar(maximo, subagente, respuesta.get("uso"), usd)
            self.cache.guardar(llave, subagente, respuesta)
        objeto = None
        if not respuesta.get("truncado"):
            objeto = anotar.extraer_json(
                anotar.quitar_razonamiento(respuesta.get("texto") or ""))
        trayectoria.append({"subagente": subagente, "de_cache": desde_cache,
                            "usd": round(usd, 6), "valido": objeto is not None,
                            "respuesta": objeto})
        return objeto, respuesta

    def _locus(self, nombres, clave, entidad):
        d = (nombres or {}).get(clave) if isinstance(nombres, dict) else None
        if isinstance(d, dict):
            if d.get("es") == "otra_cosa":
                return None
            if _LOCUS.match(str(d.get("locus") or "")):
                return d["locus"]
        if self.evidencia is not None:
            return self.evidencia.locus_de(entidad)
        return None

    def __call__(self, item):
        tray = []
        base = agente.mensaje(item)
        diccionario = collections.OrderedDict(
            (c, informe_diccionario(item[c], self.recursos))
            for c in ("entidad_1", "entidad_2"))
        nombres, _r = self._llamar(
            "nombres", base + "\n\nLo que el diccionario de PAO1 encontró "
            "por nombre (puede equivocarse):\n" + _json(diccionario), tray)
        informe_nombres = (_json(nombres) if nombres is not None
                           else _sin_respuesta("nombres"))
        lector, _r = self._llamar(
            "lector", base + "\n\nInforme del subagente de nombres (ayuda; "
            "no se anota):\n" + informe_nombres, tray)
        lector_b = None
        if "lector_b" in self.subagentes:
            lector_b, _r = self._llamar(
                "lector_b", base + "\n\nInforme del subagente de nombres "
                "(ayuda; no se anota):\n" + informe_nombres, tray)
        lectores = [x for x in (lector, lector_b) if x is not None]
        con_relacion = [x for x in lectores
                        if x.get("relacion") in CON_DIRECCION]
        direccion = None
        if con_relacion:
            direccion, _r = self._llamar(
                "direccion", base + "\n\nRespuesta del lector:\n"
                + _json(con_relacion[0]), tray)
        informes = ["Informe de nombres:\n" + informe_nombres,
                    "Informe del lector:\n" + (
                        _json(lector) if lector is not None
                        else _sin_respuesta("lector"))]
        if "lector_b" in self.subagentes:
            informes.append("Informe del segundo lector:\n" + (
                _json(lector_b) if lector_b is not None
                else _sin_respuesta("segundo lector")))
        if con_relacion:
            informes.append("Informe de dirección:\n" + (
                _json(direccion) if direccion is not None
                else _sin_respuesta("dirección")))
        final, respuesta = self._llamar(
            "coordinador", base + "\n\n" + "\n\n".join(informes), tray)
        tray.append({"subagente": "respaldo_corpus",
                     "respaldo": self._respaldo(item, nombres, final, tray)})
        return {"texto": respuesta.get("texto") or "",
                "done_reason": respuesta.get("done_reason"),
                "truncado": bool(respuesta.get("truncado")),
                "motivo_abstencion": respuesta.get("motivo"),
                "trayectoria": tray}

    def _respaldo(self, item, nombres, final, tray):
        if self.evidencia is None:
            return None
        if not isinstance(final, dict) or final.get("relacion") != "si":
            return {"estado": "sin_relacion"}
        a = self._locus(nombres, "entidad_1", item["entidad_1"])
        b = self._locus(nombres, "entidad_2", item["entidad_2"])
        if not a or not b or a == b:
            return {"estado": "sin_locus"}
        oraciones = self.evidencia.de(a, b, self.pmid_de.get(item["id_item"]))
        if not oraciones:
            return {"estado": "sin_oraciones", "oraciones": 0}
        if final.get("direccion") == "2>1":
            regulador, blanco = item["entidad_2"], item["entidad_1"]
        else:
            regulador, blanco = item["entidad_1"], item["entidad_2"]
        mensaje = ("Relación del jurado: %s regula la expresión de %s, signo "
                   "%s.\n\nOraciones de otros artículos:\n%s" % (
                       regulador, blanco, final.get("signo") or "?",
                       "\n".join("%d. %s" % (i, t)
                                 for i, t in enumerate(oraciones, 1))))
        ev, _r = self._llamar("evidencia", mensaje, tray)
        cuenta = collections.Counter()
        for o in (ev or {}).get("oraciones") or []:
            j = o.get("juicio") if isinstance(o, dict) else None
            cuenta[j if j in JUICIOS_EVIDENCIA else "invalido"] += 1
        return {"estado": "juzgada" if ev is not None else "sin_respuesta",
                "oraciones": len(oraciones),
                "conteo": dict(cuenta)}


def crear_llamadores(region, perfil_aws, sistemas_, version=1):
    """{subagente: lector(texto)} con Bedrock, cada uno con su modelo, su
    configuración y su sistema. Pasa por el candado de modelo."""
    return collections.OrderedDict(
        (n, agente.crear_lector(agente.configuracion(c), sistemas_[n],
                                modelo=m, region=region,
                                perfil_aws=perfil_aws))
        for n, (m, c, _v, _a) in de_version(version).items())


JUECES = ("lector", "lector_b", "coordinador")


def separar(ruta_hoja, carpeta, ruta_contexto=None):
    """Escribe en `carpeta/jueces/<juez>/anotaciones.csv` lo que anotó cada
    juez del sistema (lector, segundo lector, coordinador), desde
    `veredictos.jsonl`, para votarlos con `grn_verificacion.cli jurado`. Sin
    llamar a ningún modelo. Devuelve {juez: anotaciones válidas}."""
    from grn_ouroboros import calibracion, contexto
    items = calibracion.leer_hoja(ruta_hoja)
    if ruta_contexto:
        anotar._con_contexto(items, contexto.para_hoja(items, ruta_contexto))
    por_id = {}
    with io.open(os.path.join(carpeta, anotar.VEREDICTOS),
                 encoding="utf-8") as f:
        for linea in f:
            r = json.loads(linea)
            por_id[r["id_item"]] = r["valor"]
    # Un ítem repetido (la misma oración, entidades y contexto) se pidió una
    # vez: su veredicto quedó con el id del primero.
    def contenido(it):
        return json.dumps([it["oracion"], it["entidad_1"], it["entidad_2"],
                           it.get("contexto")], sort_keys=True,
                          ensure_ascii=False)

    por_contenido = {}
    for it in items:
        if it["id_item"] in por_id:
            por_contenido.setdefault(contenido(it), por_id[it["id_item"]])
    for it in items:
        if it["id_item"] not in por_id and contenido(it) in por_contenido:
            por_id[it["id_item"]] = por_contenido[contenido(it)]
    faltan = sum(1 for it in items if it["id_item"] not in por_id)
    if faltan:
        raise ValueError("%d ítems de la hoja no tienen veredicto en esa "
                         "carpeta." % faltan)
    validas = collections.OrderedDict()
    for juez in JUECES:
        resultados = {}
        for it in items:
            pasos = [p for p in por_id[it["id_item"]]["trayectoria"]
                     if p["subagente"] == juez]
            obj = pasos[0]["respuesta"] if pasos else None
            resultados[it["id_item"]] = anotar.juzgar(
                it, {"texto": json.dumps(obj) if isinstance(obj, dict)
                     else ""})
        destino = os.path.join(carpeta, "jueces", juez)
        os.makedirs(destino, exist_ok=True)
        anotar.escribir_anotaciones(
            os.path.join(destino, anotar.ANOTACIONES), items, resultados)
        validas[juez] = sum(1 for v in resultados.values()
                            if not v["abstencion"])
    return validas


def respaldos(veredictos):
    """Conteo de `respaldo_corpus` sobre {id_item: veredicto}: cuántos
    ítems en cada estado y, de los juzgados, cuántos con al menos una
    oración que coincide o que contradice."""
    estados = collections.Counter()
    con = collections.Counter()
    for v in veredictos.values():
        for paso in v.get("trayectoria") or []:
            if paso.get("subagente") != "respaldo_corpus":
                continue
            r = paso.get("respaldo")
            if not r:
                continue
            estados[r.get("estado")] += 1
            c = r.get("conteo") or {}
            if r.get("estado") == "juzgada":
                con["alguna_coincide"] += bool(c.get("coincide"))
                con["alguna_contradice"] += bool(c.get("contradice"))
    return {"estados": dict(estados), "juzgadas": dict(con)}
