"""El servidor MCP de Regulotron para el laboratorio (`docs/jurado-subagentes.md`).

    .venv-ouroboros/Scripts/python -m grn_ouroboros.mcp_servidor [--con-juez]
        [--tope-usd 0.5] [--red RED_JUEZ.tsv] [--evidencia RED_EVIDENCIAS.tsv]
        [--http --puerto 8765]

Herramientas, todas de solo lectura:

| herramienta | qué responde | de dónde |
|---|---|---|
| `buscar_locus(nombre)` | locus de PAO1 de un nombre | `genes_pao1.tsv` y la capa de alias |
| `relaciones_de(gen)` | las aristas de la red vigente que tocan ese gen, con su nivel | `red_juez.tsv` de la corrida 29 |
| `evidencia_del_par(a, b)` | oraciones del corpus con ese par, con su PMID | `red_evidencias.tsv` de la corrida 29 |
| `juzgar_oracion(...)` | el veredicto del jurado de subagentes v3 | Bedrock; solo con `--con-juez` |

`juzgar_oracion` está apagada por omisión: llama a Bedrock con las llaves de
quien corre el servidor, y cuesta. Con `--con-juez` tiene un tope de gasto
por proceso (`--tope-usd`) y una caché de subllamadas: la misma pregunta no
se paga dos veces. Solo se le manda texto público (oraciones de artículos);
lo dice su descripción, que es lo que lee el agente cliente.

Nada de aquí lee la base curada, las tandas anotadas ni los juicios del
experto: el servidor solo conoce las rutas de arriba.

Por omisión habla por stdio (Claude Desktop, Hermes, Strands en la misma
máquina). Con `--http` escucha en 127.0.0.1 y nada más: desde otra máquina
se entra por un túnel SSH (`ssh -L 8765:127.0.0.1:8765 servidor`).
"""

import argparse
import collections
import csv
import io
import json
import os
import sys

_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _RAIZ not in sys.path:
    sys.path.insert(0, _RAIZ)

from grn_bronce import alias as _alias  # noqa: E402
from grn_ouroboros import (agente, anotar, herramientas,  # noqa: E402
                           subagentes)
from grn_verificacion import jurado as _jurado  # noqa: E402

CORRIDA = os.path.join(_RAIZ, "salidas", "flujo", "corrida29_run22")
RUTA_RED = os.path.join(CORRIDA, "red_juez.tsv")
RUTA_EVIDENCIA = os.path.join(CORRIDA, "red_evidencias.tsv")
CARPETA_CACHE = os.path.join(_RAIZ, "salidas", "ouroboros", "mcp")

ORDEN_NIVEL = {"alta": 0, "media": 1, "al_reves": 2, "sin_respaldo": 3}
COLUMNAS_RED = ("tf", "blanco", "signo", "nivel", "n_evidencias",
                "n_articulos", "pmids", "oracion_representativa")
MAX_RELACIONES = 50
MAX_EVIDENCIA = 20
MAX_TEXTO = 3000
MAX_NOMBRE = 80
JUECES = ("lector", "lector_b", "coordinador")
VERSION_JUEZ = 2
UMBRAL = 1
PUERTO = 8765


def _texto(valor, maximo, campo):
    valor = (valor or "").strip()
    if not valor:
        raise ValueError("Falta %s." % campo)
    if len(valor) > maximo:
        raise ValueError("%s pasa de %d caracteres." % (campo, maximo))
    return valor


class Servicio(object):
    """Lo que contestan las herramientas, sin MCP (se prueba solo)."""

    def __init__(self, recursos, ruta_red=RUTA_RED,
                 ruta_evidencia=RUTA_EVIDENCIA, jurado=None, gasto=None):
        self.recursos = recursos
        self.ruta_red = ruta_red
        self.evidencia = (subagentes.Evidencia(ruta_evidencia, recursos)
                          if ruta_evidencia and os.path.exists(ruta_evidencia)
                          else None)
        self.jurado = jurado
        self.gasto = gasto
        self._red = None

    # -------------------------------------------------------- diccionario
    def buscar_locus(self, nombre):
        return herramientas.buscar_locus(
            _texto(nombre, MAX_NOMBRE, "el nombre"), self.recursos)

    def _locus(self, nombre):
        filas = self.recursos.diccionario.buscar(nombre)
        unicos = sorted(set(f["locus_tag"] for f in filas))
        return unicos[0] if len(unicos) == 1 else None

    # ---------------------------------------------------------------- red
    def _filas_red(self):
        if self._red is None:
            with io.open(self.ruta_red, encoding="utf-8-sig",
                         newline="") as f:
                self._red = [dict((c, r.get(c) or "") for c in COLUMNAS_RED)
                             for r in csv.DictReader(f, delimiter="\t")]
            cache = {}
            for r in self._red:
                for c in ("tf", "blanco"):
                    if r[c] not in cache:
                        cache[r[c]] = self._locus(r[c])
                    r["_" + c] = cache[r[c]]
        return self._red

    def relaciones_de(self, gen, maximo=MAX_RELACIONES):
        gen = _texto(gen, MAX_NOMBRE, "el gen")
        locus = self._locus(gen)
        llano = gen.lower()

        def toca(r, c):
            return ((locus and r["_" + c] == locus)
                    or r[c].lower() == llano)

        filas = [r for r in self._filas_red() if toca(r, "tf")
                 or toca(r, "blanco")]
        filas.sort(key=lambda r: (ORDEN_NIVEL.get(r["nivel"], 9),
                                  -int(r["n_articulos"] or 0), r["tf"],
                                  r["blanco"]))
        maximo = max(1, min(int(maximo), MAX_RELACIONES))
        salida = []
        for r in filas[:maximo]:
            d = dict((c, r[c]) for c in COLUMNAS_RED)
            d["como"] = "regulador" if toca(r, "tf") else "blanco"
            d["pmids"] = "|".join(r["pmids"].split("|")[:5])
            salida.append(d)
        return {"gen": gen, "locus": locus or "", "total": len(filas),
                "relaciones": salida,
                "nota": ("Red de la corrida 29 (minería de literatura, no "
                         "curada). nivel: alta y media las confirma el "
                         "jurado; al_reves, el jurado la lee al revés; "
                         "sin_respaldo, ningún juez la confirmó.")}

    # ---------------------------------------------------------- evidencia
    def evidencia_del_par(self, regulador, blanco, maximo=10):
        if self.evidencia is None:
            raise ValueError("Este servidor no tiene el archivo de "
                             "evidencias.")
        a = self._locus(_texto(regulador, MAX_NOMBRE, "el regulador"))
        b = self._locus(_texto(blanco, MAX_NOMBRE, "el blanco"))
        if not a or not b:
            return {"oraciones": [], "nota": "Algún nombre no tiene un "
                    "locus único en el diccionario de PAO1."}
        filas = self.evidencia.filas(a, b)
        maximo = max(1, min(int(maximo), MAX_EVIDENCIA))
        return {"locus": [a, b], "total": len(filas),
                "oraciones": [{"pmid": p, "oracion": t}
                              for p, t in filas[:maximo]]}

    # -------------------------------------------------------------- juez
    def juzgar_oracion(self, oracion, entidad_1, entidad_2, anterior="",
                       siguiente=""):
        if self.jurado is None:
            raise ValueError("El juez está apagado en este servidor "
                             "(arráncalo con --con-juez).")
        item = {"id_item": "m-0001",
                "oracion": _texto(oracion, MAX_TEXTO, "la oración"),
                "entidad_1": _texto(entidad_1, MAX_NOMBRE, "entidad_1"),
                "entidad_2": _texto(entidad_2, MAX_NOMBRE, "entidad_2")}
        if anterior or siguiente:
            item["contexto"] = {"anterior": (anterior or "")[:MAX_TEXTO],
                                "siguiente": (siguiente or "")[:MAX_TEXTO]}
        antes = self.gasto.resumen()["usd"]
        respuesta = self.jurado(item)
        pasos = dict((p["subagente"], p) for p in respuesta["trayectoria"])
        votos, por_juez = [], collections.OrderedDict()
        for juez in JUECES:
            obj = (pasos.get(juez) or {}).get("respuesta")
            v = anotar.juzgar(item, {"texto": json.dumps(obj)
                                     if isinstance(obj, dict) else ""})
            valores = v["valores"] or dict.fromkeys(_jurado.CAMPOS, "")
            votos.append(dict((c, valores.get(c, "")) for c in
                              _jurado.CAMPOS))
            por_juez[juez] = {"relacion": valores.get("relacion", ""),
                              "direccion": valores.get("direccion", ""),
                              "signo": valores.get("signo", ""),
                              "motivo": v.get("motivo") or ""}
        veredicto, _cuenta = _jurado.votar(votos, UMBRAL)
        gasto = self.gasto.resumen()
        return {"veredicto": veredicto, "jueces": por_juez,
                "respaldo_corpus": (pasos.get("respaldo_corpus") or {}
                                    ).get("respaldo"),
                "costo_usd": round(gasto["usd"] - antes, 6),
                "gasto_del_servidor_usd": gasto["usd"],
                "tope_usd": gasto["tope_usd"],
                "regla": ("jurado de subagentes v3: si con al menos 1 de 3 "
                          "jueces (lector Qwen3-235B, segundo lector "
                          "gpt-oss-20b, coordinador gpt-oss-120b)")}


INSTRUCCIONES = (
    "Regulotron: la red de regulación génica de Pseudomonas aeruginosa PAO1 "
    "minada de la literatura (corrida 29, no curada). Usa buscar_locus para "
    "pasar un nombre a locus, relaciones_de para las aristas de un gen con "
    "su nivel de confianza, y evidencia_del_par para las oraciones que las "
    "sostienen. juzgar_oracion (si está prendida) cuesta dinero: úsala solo "
    "con oraciones de artículos publicados.")


def crear_servidor(servicio):
    from mcp.server.mcpserver import MCPServer

    servidor = MCPServer(name="regulotron", instructions=INSTRUCCIONES,
                         version="0.1")

    @servidor.tool(description="El locus de PAO1 de un nombre de gen o "
                               "proteína (con sinónimos).")
    def buscar_locus(nombre: str) -> dict:
        return servicio.buscar_locus(nombre)

    @servidor.tool(description="Las relaciones regulador -> blanco de la red "
                               "minada que tocan un gen, ordenadas por "
                               "confianza (máximo 50).")
    def relaciones_de(gen: str, maximo: int = 20) -> dict:
        return servicio.relaciones_de(gen, maximo)

    @servidor.tool(description="Oraciones del corpus (con su PMID) que nombran "
                               "a los dos genes del par.")
    def evidencia_del_par(regulador: str, blanco: str,
                          maximo: int = 10) -> dict:
        return servicio.evidencia_del_par(regulador, blanco, maximo)

    if servicio.jurado is not None:
        @servidor.tool(description=(
            "Juzga si una oración publicada afirma que entidad_1 y entidad_2 "
            "se regulan (rúbrica del proyecto), con el jurado de subagentes. "
            "Cuesta ~US$0.004 por llamada y tiene tope. Solo texto público."))
        def juzgar_oracion(oracion: str, entidad_1: str, entidad_2: str,
                           anterior: str = "", siguiente: str = "") -> dict:
            return servicio.juzgar_oracion(oracion, entidad_1, entidad_2,
                                           anterior, siguiente)

    return servidor


def crear_jurado(recursos, evidencia, tope_usd, perfil_aws, region,
                 carpeta=CARPETA_CACHE):
    os.makedirs(carpeta, exist_ok=True)
    sistemas = subagentes.sistemas(version=VERSION_JUEZ)
    gasto = subagentes.Gasto(tope_usd)
    llamadores = subagentes.crear_llamadores(region, perfil_aws, sistemas,
                                             VERSION_JUEZ)
    cache = subagentes.Cache(os.path.join(carpeta, subagentes.SUBLLAMADAS))
    return subagentes.Jurado(llamadores, sistemas, recursos, gasto, cache,
                             evidencia=evidencia,
                             version=VERSION_JUEZ), gasto


def main(argv=None):
    ap = argparse.ArgumentParser(description="El servidor MCP de Regulotron.")
    ap.add_argument("--red", default=RUTA_RED)
    ap.add_argument("--evidencia", default=RUTA_EVIDENCIA)
    ap.add_argument("--con-juez", dest="con_juez", action="store_true")
    ap.add_argument("--tope-usd", dest="tope_usd", type=float, default=0.5)
    ap.add_argument("--perfil-aws", dest="perfil_aws", default=None)
    ap.add_argument("--region", default=agente.REGION_BEDROCK)
    ap.add_argument("--http", action="store_true",
                    help="Streamable HTTP en 127.0.0.1 en vez de stdio.")
    ap.add_argument("--puerto", type=int, default=PUERTO)
    args = ap.parse_args(argv)
    recursos = herramientas.Recursos(ruta_alias=_alias.RUTA)
    servicio = Servicio(recursos, args.red, args.evidencia)
    if args.con_juez:
        servicio.jurado, servicio.gasto = crear_jurado(
            recursos, servicio.evidencia, args.tope_usd, args.perfil_aws,
            args.region)
    servidor = crear_servidor(servicio)
    if args.http:
        servidor.run("streamable-http", host="127.0.0.1", port=args.puerto)
    else:
        servidor.run("stdio")
    return 0


if __name__ == "__main__":
    sys.exit(main())
