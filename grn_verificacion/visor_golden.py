# -*- coding: utf-8 -*-
"""Visor de la base curada como red, contra la red del flujo.

    python -m grn_verificacion.visor_golden --confidencial DIR --carpeta DIR

Dibuja la base curada como red y pinta cada relación según lo que la red del
flujo hizo con ella: la recuperó, encontró el par con la dirección al revés,
la tiene a su alcance (los dos genes coinciden en una oración candidata) o le
queda fuera. Encima van las relaciones que la red propone y la base no
registra, de los niveles de confianza que se pidan (por omisión, alta).

No abre la base. Lee lo que `grn_verificacion.contraste` ya dejó en la carpeta
de `--confidencial` (`cobertura_por_fila.tsv`) y, de la carpeta del flujo, la
red (`red.tsv`, `red_evidencias.tsv`, `pares.jsonl`) y sus niveles
(`red_juez.tsv`). Los nombres de los genes salen del diccionario público del
repositorio, no de la base.

Confidencialidad
----------------
El mapa completo tiene además una vista 3D (se gira arrastrando), dibujada a
mano sobre el lienzo: sigue siendo un solo archivo sin bibliotecas.

El HTML lleva las filas de la base (locus, signo y artículos citados): es un
derivado confidencial, como `cobertura_por_fila.tsv`. Por eso se escribe
siempre **dentro de la carpeta de `--confidencial`**, que tiene que estar
fuera de todo repositorio, y no hay opción para mandarlo a otro lado. A la
terminal salen solo conteos, que pasan por `reentrenar.verificar_publicable`.
Autorizado por el asesor, dueño de la base, el 14-dic-2026 (docs/bitacora.md).

Un solo archivo, sin nada de internet: se abre con doble clic. Biblioteca
estándar y Python 3.8.
"""

import argparse
import collections
import csv
import io
import json
import os
import sys

from grn_comun import archivos
from grn_verificacion import contraste, reentrenar

ARCHIVO_VISOR = "visor_golden.html"
# De mayor a menor: el nivel de un par de locus es el mejor de sus aristas.
NIVELES = ("alta", "media", "al_reves", "sin_respaldo")
ESTADOS = ("recuperada", "al_reves", "al_alcance", "fuera", "autorregulacion")
CAPAS = ("exigible", "homologia", "excluida_por_archivo")
GRUPOS = ("con_xml", "solo_abstract", "fuera")
COLUMNAS_NECESARIAS = ("motivo", "regulador", "blanco", "signo", "origen",
                       "pmids", "grupo", "autorregulacion", "a_con_expansion",
                       "red", "red_signo", "juicio_signo")
GENES_POR_OMISION = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "construir_diccionario", "diccionario_independiente", "genes.tsv")
MAX_PMIDS = 8
MAX_PRODUCTO = 90


def _nada(_):
    pass


# ----------------------------------------------------------------- lectura

def leer_por_fila(ruta):
    """Las filas de `cobertura_por_fila.tsv`, que escribió el contraste."""
    with io.open(ruta, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f, delimiter="\t")
        faltan = [c for c in COLUMNAS_NECESARIAS
                  if c not in (lector.fieldnames or ())]
        if faltan:
            raise ValueError(
                "A %s le faltan columnas (%s): corre antes el contraste con "
                "la red, sin --sin-red." % (contraste.ARCHIVO_POR_FILA,
                                            ", ".join(faltan)))
        return list(lector)


def leer_niveles(ruta):
    """{(tf, blanco): nivel} de `red_juez.tsv`."""
    _, filas = contraste._filas_csv(ruta, ("tf", "blanco", "nivel"),
                                    os.path.basename(ruta), delimitador="\t",
                                    sin_comillas=True)
    return dict(((f["tf"], f["blanco"]), f["nivel"].strip()) for f in filas)


def leer_genes(ruta):
    """{locus: (símbolo, producto, es_tf)} del diccionario público."""
    genes = {}
    if not ruta or not os.path.isfile(ruta):
        return genes
    with io.open(ruta, encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            locus = (fila.get("locus_tag") or "").strip()
            if locus:
                genes[locus] = ((fila.get("simbolo") or "").strip(),
                                (fila.get("producto") or "").strip(),
                                (fila.get("es_tf") or "").strip().lower()
                                == "true")
    return genes


# ------------------------------------------------------------------ armado

def estado_de(fila):
    """Qué hizo la red con una fila de la base (uno de `ESTADOS`)."""
    if fila["autorregulacion"] == "si":
        return "autorregulacion"
    if fila["red"] == "dirigido":
        return "recuperada"
    if fila["red"] == "inverso":
        return "al_reves"
    if fila["a_con_expansion"] == "si":
        return "al_alcance"
    return "fuera"


def _mejor(valores, orden):
    presentes = [v for v in orden if v in valores]
    return presentes[0] if presentes else None


def nivel_del_par(aristas, niveles):
    """El mejor nivel entre las aristas de un par de locus, o None."""
    return _mejor(set(niveles.get((a["tf"], a["blanco"])) for a in aristas),
                  NIVELES)


def _pmids(conjunto):
    return sorted(conjunto, key=lambda p: (len(p), p))[:MAX_PMIDS]


def armar(filas, aristas, niveles, genes, niveles_nuevas=("alta",),
          titulo=""):
    """(datos para el HTML, conteos publicables).

    `filas`: las de `leer_por_fila`. `aristas`: {(regulador, blanco):
    [arista]} de `contraste.aristas_en_locus`. Las filas de la base con el
    mismo par y el mismo motivo se dibujan como una sola relación, que
    recuerda cuántas filas son; los conteos van por fila, como en el informe
    del contraste.
    """
    indice, nodos = {}, []

    def nodo(locus):
        if locus not in indice:
            simbolo, producto, es_tf = genes.get(locus, ("", "", False))
            indice[locus] = len(nodos)
            nodos.append([locus, simbolo, producto[:MAX_PRODUCTO],
                          1 if es_tf else 0])
        return indice[locus]

    conteos = collections.OrderedDict([
        ("filas", len(filas)),
        ("por_capa", collections.OrderedDict((c, 0) for c in CAPAS)),
        ("principal", collections.OrderedDict(
            [("filas", 0)] + [(e, 0) for e in ESTADOS])),
        ("biobert", collections.OrderedDict(
            [("filas", 0)] + [(e, 0) for e in ESTADOS])),
    ])
    grupos = collections.OrderedDict()
    curados = set()
    for fila in filas:
        a, b = fila["regulador"], fila["blanco"]
        curados.add((a, b))
        curados.add((b, a))
        capa = fila["motivo"] if fila["motivo"] in CAPAS else "exigible"
        estado = estado_de(fila)
        conteos["por_capa"][capa] += 1
        if capa == "exigible":
            estrato = "biobert" if fila["origen"] == "biobert" else "principal"
            conteos[estrato]["filas"] += 1
            conteos[estrato][estado] += 1
        g = grupos.setdefault((a, b, capa), {
            "n": 0, "signos": set(), "pmids": set(), "origenes": set(),
            "grupos": set(), "estados": set(), "juicios": set(),
            "signos_red": set()})
        g["n"] += 1
        g["signos"].add(fila["signo"])
        g["pmids"].update(p for p in fila["pmids"].split("|") if p)
        g["origenes"].add(fila["origen"])
        g["grupos"].add(fila["grupo"])
        g["estados"].add(estado)
        if fila["juicio_signo"]:
            g["juicios"].add(fila["juicio_signo"])
        if fila["red_signo"]:
            g["signos_red"].add(fila["red_signo"])

    golden = []
    for (a, b, capa), g in grupos.items():
        estado = _mejor(g["estados"], ESTADOS)
        if estado == "recuperada":
            nivel = nivel_del_par(aristas.get((a, b), ()), niveles)
        elif estado == "al_reves":
            nivel = nivel_del_par(aristas.get((b, a), ()), niveles)
        else:
            nivel = None
        golden.append([
            nodo(a), nodo(b), CAPAS.index(capa), ESTADOS.index(estado),
            "/".join(sorted(g["signos"])), g["n"],
            1 if g["origenes"] == set(["biobert"]) else 0,
            GRUPOS.index(_mejor(g["grupos"], GRUPOS) or "fuera"),
            NIVELES.index(nivel) if nivel in NIVELES else -1,
            "/".join(sorted(g["signos_red"])),
            "/".join(sorted(g["juicios"])),
            _pmids(g["pmids"])])

    quiero = set(niveles_nuevas)
    nuevas = []
    c_nuevas = collections.OrderedDict((n, 0) for n in NIVELES)
    c_nuevas["sin_nivel"] = 0
    for (a, b) in sorted(aristas):
        if (a, b) in curados:
            continue
        lista = aristas[(a, b)]
        nivel = nivel_del_par(lista, niveles)
        c_nuevas[nivel if nivel in NIVELES else "sin_nivel"] += 1
        if nivel not in quiero:
            continue
        pmids = set()
        for arista in lista:
            pmids |= arista["pmids"]
        nuevas.append([
            nodo(a), nodo(b), NIVELES.index(nivel),
            contraste.signo_par(lista), len(pmids), _pmids(pmids),
            "; ".join(sorted(set("%s > %s" % (x["tf"], x["blanco"])
                                 for x in lista)))])
    conteos["nuevas"] = c_nuevas
    conteos["nuevas_dibujadas"] = len(nuevas)
    conteos["relaciones_de_la_base"] = len(golden)
    conteos["nodos"] = len(nodos)
    datos = collections.OrderedDict([
        ("titulo", titulo), ("niveles", list(NIVELES)),
        ("estados", list(ESTADOS)), ("capas", list(CAPAS)),
        ("grupos", list(GRUPOS)), ("niveles_nuevas", sorted(quiero)),
        ("conteos", conteos), ("nodos", nodos), ("golden", golden),
        ("nuevas", nuevas)])
    return datos, conteos


def _n(x):
    return "{:,}".format(x)


def resumen(conteos):
    """Las líneas para la terminal: solo conteos."""
    p = conteos["principal"]
    lineas = [
        "Filas de la base: %s (exigibles %s, homología %s, del artículo "
        "excluido %s)." % (_n(conteos["filas"]),
                           _n(conteos["por_capa"]["exigible"]),
                           _n(conteos["por_capa"]["homologia"]),
                           _n(conteos["por_capa"]["excluida_por_archivo"])),
        "Cifra principal (sin BioBERT), %s filas: recuperadas %s, al revés "
        "%s, al alcance %s, fuera %s, autorregulación %s."
        % (_n(p["filas"]), _n(p["recuperada"]), _n(p["al_reves"]),
           _n(p["al_alcance"]), _n(p["fuera"]), _n(p["autorregulacion"])),
        "Estrato BioBERT, %s filas: recuperadas %s."
        % (_n(conteos["biobert"]["filas"]),
           _n(conteos["biobert"]["recuperada"])),
        "Pares de la red que la base no registra, por nivel: %s."
        % ", ".join("%s %s" % (k.replace("_", " "), _n(v))
                    for k, v in conteos["nuevas"].items()),
        "Dibujado: %s genes, %s relaciones de la base y %s nuevas."
        % (_n(conteos["nodos"]), _n(conteos["relaciones_de_la_base"]),
           _n(conteos["nuevas_dibujadas"])),
    ]
    return lineas


# -------------------------------------------------------------------- HTML

def html(datos):
    carga = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    return PLANTILLA.replace("__DATOS__", carga.replace("</", "<\\/"))


def ejecutar(confidencial, carpeta, genes=None, niveles_nuevas=("alta",),
             log=_nada):
    """Escribe `visor_golden.html` en la carpeta confidencial. Devuelve los
    conteos."""
    confidencial = contraste._expandir(confidencial, "--confidencial")
    contraste.exigir_confidencial_fuera(confidencial)
    carpeta = contraste._expandir(carpeta, "--carpeta")
    malos = [n for n in niveles_nuevas if n not in NIVELES]
    if malos or not niveles_nuevas:
        raise ValueError("--niveles acepta: %s." % ", ".join(NIVELES))
    por_fila = os.path.join(confidencial, contraste.ARCHIVO_POR_FILA)
    if not os.path.isfile(por_fila):
        raise ValueError("La carpeta de --confidencial no tiene %s: corre "
                         "antes el contraste." % contraste.ARCHIVO_POR_FILA)
    rutas = {}
    for llave, nombre in (("red", "red.tsv"),
                          ("evidencias", "red_evidencias.tsv"),
                          ("pares", "pares.jsonl"),
                          ("niveles", "red_juez.tsv")):
        rutas[llave] = os.path.join(carpeta, nombre)
        if not os.path.isfile(rutas[llave]):
            raise ValueError("Falta %s en la carpeta de --carpeta." % nombre)
    filas = leer_por_fila(por_fila)
    aristas, _ = contraste.aristas_en_locus(rutas["red"], rutas["evidencias"],
                                            rutas["pares"])
    datos, conteos = armar(
        filas, aristas, leer_niveles(rutas["niveles"]),
        leer_genes(genes or GENES_POR_OMISION), niveles_nuevas,
        titulo=os.path.basename(os.path.normpath(carpeta)))
    lineas = resumen(conteos)
    reentrenar.verificar_publicable("\n".join(lineas))
    salida = os.path.join(confidencial, ARCHIVO_VISOR)
    tmp = salida + ".tmp"
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(html(datos))
    archivos.reemplazar(tmp, salida)
    for linea in lineas:
        log(linea)
    log("Escrito %s en la carpeta de --confidencial. Es confidencial: no se "
        "copia al repositorio ni a un chat." % ARCHIVO_VISOR)
    return conteos


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--confidencial", required=True,
                    help="Carpeta del contraste (fuera de todo repositorio). "
                         "Ahí mismo se escribe el visor.")
    ap.add_argument("--carpeta", required=True, help="Carpeta del flujo.")
    ap.add_argument("--genes", default=None,
                    help="genes.tsv del diccionario (por omisión, el del "
                         "repositorio).")
    ap.add_argument("--niveles", default="alta",
                    help="Niveles de las relaciones nuevas que se dibujan, "
                         "separados por coma (%s)." % ", ".join(NIVELES))
    args = ap.parse_args(argv)

    def log(linea):
        print(linea)
        sys.stdout.flush()

    try:
        ejecutar(args.confidencial, args.carpeta, args.genes,
                 tuple(n.strip() for n in args.niveles.split(",") if n.strip()),
                 log)
    except (ValueError, OSError) as e:
        log("ERROR: %s" % contraste.mensaje_publicable(
            e, (args.confidencial, args.carpeta, args.genes)))
        return 1
    return 0


PLANTILLA = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Base curada y la red (confidencial)</title>
<style>
  :root { --tinta: #1f2233; --suave: #5f647a; --borde: #e1e3ec; --fondo: #f7f7fb;
    --rec: #1f8a5b; --rev: #c9820a; --alc: #2d6cdf; --fue: #9aa0b4;
    --nueva: #6b4fd8; --noche: #1b174a; }
  * { box-sizing: border-box; }
  html, body { height: 100%; margin: 0; }
  body { font-family: "Segoe UI", system-ui, sans-serif; color: var(--tinta);
    display: grid; grid-template-columns: 310px minmax(0, 1fr) 350px; background: #fff; }
  aside { overflow-y: auto; padding: 16px 16px 24px; background: var(--fondo); }
  #izq { border-right: 1px solid var(--borde); }
  #der { border-left: 1px solid var(--borde); }
  h1 { font-size: 19px; margin: 0 0 2px; }
  h2 { font-size: 13px; text-transform: uppercase; letter-spacing: .05em;
    color: var(--suave); margin: 20px 0 8px; }
  .sub { font-size: 12.5px; color: var(--suave); margin: 0 0 12px; }
  .aviso { font-size: 12px; color: #8a4b00; background: #fff4dc; border-radius: 6px;
    padding: 6px 8px; margin: 0 0 12px; }
  .cifra { background: #fff; border: 1px solid var(--borde); border-radius: 10px;
    padding: 10px 12px; margin-bottom: 8px; }
  .cifra b { display: block; font-size: 24px; line-height: 1.15; }
  .cifra span { font-size: 12.5px; color: var(--suave); }
  label.f { display: flex; align-items: center; gap: 8px; font-size: 13.5px;
    padding: 4px 0; cursor: pointer; }
  label.f input { width: 16px; height: 16px; margin: 0; }
  label.f i { width: 22px; height: 4px; border-radius: 2px; flex: none; }
  label.f em { margin-left: auto; font-style: normal; color: var(--suave);
    font-variant-numeric: tabular-nums; font-size: 12.5px; }
  input[type=search] { width: 100%; font: inherit; font-size: 14px; padding: 8px 10px;
    border: 1px solid #c9ccd8; border-radius: 8px; background: #fff; color: var(--tinta); }
  input[type=search]:focus-visible, button:focus-visible, .fila:focus-visible,
  .rel:focus-visible { outline: 3px solid #b9b1ec; outline-offset: 1px; }
  #hallados { margin: 6px 0 0; }
  .fila { display: grid; grid-template-columns: 82px 1fr 54px; gap: 8px;
    align-items: center; padding: 5px 6px; border-radius: 6px; cursor: pointer;
    font-size: 13px; border: 0; background: none; width: 100%; text-align: left;
    color: inherit; font-family: inherit; }
  .fila:hover, .fila.sel { background: #e9e6fa; }
  .fila .nom { font-style: italic; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .fila .num { text-align: right; color: var(--suave); font-variant-numeric: tabular-nums; font-size: 12px; }
  .barra { display: flex; height: 8px; border-radius: 4px; overflow: hidden; background: #e7e8ef; }
  .barra span { display: block; height: 100%; }
  main { position: relative; min-width: 0; }
  canvas { display: block; width: 100%; height: 100vh; cursor: grab; }
  canvas.arrastra { cursor: grabbing; }
  main.oscuro canvas { background: #0c0a22; }
  main.oscuro #pie { background: rgba(12,10,34,.72); color: #c9c7e6; }
  #ctl { position: absolute; left: 12px; top: 12px; display: flex; gap: 6px; }
  #ctl button { font: inherit; font-size: 13px; font-weight: 600; padding: 7px 12px;
    border-radius: 8px; border: 1px solid #c9ccd8; background: #fff; color: var(--tinta);
    cursor: pointer; min-height: 34px; }
  #ctl button:hover { background: #f0effa; }
  #pie { position: absolute; left: 12px; bottom: 10px; font-size: 12px; color: var(--suave);
    background: rgba(255,255,255,.85); padding: 3px 8px; border-radius: 6px; }
  #tip { position: absolute; pointer-events: none; font-size: 12.5px; background: var(--noche);
    color: #fff; padding: 4px 8px; border-radius: 6px; display: none; white-space: nowrap; }
  #der h1 i { font-weight: 700; }
  #der h1 small { font-size: 13px; font-weight: 400; color: var(--suave); margin-left: 6px; }
  .rel { display: block; width: 100%; text-align: left; background: #fff;
    border: 1px solid var(--borde); border-left-width: 5px; border-radius: 8px;
    padding: 7px 9px; margin-bottom: 6px; font: inherit; font-size: 13px;
    color: inherit; cursor: pointer; }
  .rel:hover { background: #f3f2fb; }
  .rel b { font-style: italic; }
  .rel .et { float: right; font-size: 11.5px; color: var(--suave); }
  .rel .d { display: block; font-size: 12px; color: var(--suave); margin-top: 2px; }
  .rel a { color: #4b3fa8; }
  .vacio { font-size: 13px; color: var(--suave); }
  @media (max-width: 1000px) { body { grid-template-columns: 250px minmax(0, 1fr) 280px; } }
</style>
</head>
<body>
<aside id="izq">
  <h1>Base curada y la red</h1>
  <p class="sub" id="titulo"></p>
  <p class="aviso">Confidencial: este archivo lleva las filas de la base curada. No se copia al repositorio ni se pega en un chat.</p>
  <div class="cifra"><b id="c-rep"></b><span id="c-rep-d"></span></div>
  <div class="cifra"><b id="c-nue"></b><span id="c-nue-d"></span></div>
  <h2>Qué se dibuja</h2>
  <div id="filtros"></div>
  <p class="sub" style="margin-top:6px">Los números son filas de la base; aquí sí entra el estrato BioBERT.</p>
  <h2>Signo</h2>
  <div id="signos"></div>
  <p class="sub" style="margin-top:6px">En las relaciones de la base, el signo que anotó la base; en las nuevas, el de la red. Aquí se cuentan relaciones.</p>
  <h2>Buscar un gen</h2>
  <input type="search" id="buscar" placeholder="lasR, PA1430…" autocomplete="off" aria-label="Buscar un gen por nombre o locus">
  <div id="hallados"></div>
  <h2>Reguladores de la base</h2>
  <p class="sub">Filas exigibles por regulador. Verde: recuperadas.</p>
  <div id="reguladores"></div>
</aside>
<main>
  <canvas id="lienzo" aria-label="Red de la base curada"></canvas>
  <div id="ctl">
    <button id="b-mapa" type="button" hidden>← Mapa completo</button>
    <button id="b-3d" type="button" aria-pressed="false">Vista 3D</button>
    <button id="b-girar" type="button" hidden>Detener giro</button>
    <button id="b-ajustar" type="button">Ajustar</button>
    <button id="b-mas" type="button" aria-label="Acercar">＋</button>
    <button id="b-menos" type="button" aria-label="Alejar">−</button>
  </div>
  <div id="pie"></div>
  <div id="tip"></div>
</main>
<aside id="der">
  <div id="detalle"><p class="vacio">Elige un gen en el mapa, en la lista de reguladores o con el buscador para ver sus relaciones una por una.</p></div>
</aside>
<script>
(function () {
  "use strict";
  var D = __DATOS__;
  var css = getComputedStyle(document.documentElement);
  function v(n) { return css.getPropertyValue(n).trim(); }
  var NOCHE = v("--noche"), TINTA = v("--tinta");
  var COLOR = { recuperada: v("--rec"), al_reves: v("--rev"), al_alcance: v("--alc"),
    fuera: v("--fue"), autorregulacion: v("--fue"), nueva: v("--nueva") };
  var NOMBRE = { recuperada: "Recuperada", al_reves: "Par encontrado, dirección al revés",
    al_alcance: "A nuestro alcance, sin recuperar", fuera: "Fuera de alcance",
    autorregulacion: "Autorregulación" };
  var NIVEL = { alta: "confianza alta", media: "confianza media", al_reves: "al revés",
    sin_respaldo: "sin respaldo" };
  var GRUPO = { con_xml: "el artículo citado está en el corpus con XML",
    solo_abstract: "el artículo citado está en el corpus sin XML",
    fuera: "el artículo citado no está en el corpus" };
  var fmt = function (x) { return x.toLocaleString("en-US"); };

  var N = D.nodos.map(function (n, i) {
    return { i: i, locus: n[0], sim: n[1], prod: n[2], tf: n[3], x: 0, y: 0, vx: 0, vy: 0, g: 0 };
  });
  function etiqueta(n) { return n.sim || n.locus; }
  // Relaciones: tipo "g" (de la base) o "n" (nueva de la red).
  var R = [];
  D.golden.forEach(function (g) {
    R.push({ tipo: "g", s: g[0], t: g[1], capa: D.capas[g[2]], est: D.estados[g[3]], sig: g[4],
      nf: g[5], bio: g[6], grp: D.grupos[g[7]], niv: g[8] < 0 ? null : D.niveles[g[8]],
      sigN: g[9], jui: g[10], pm: g[11] });
  });
  D.nuevas.forEach(function (x) {
    R.push({ tipo: "n", s: x[0], t: x[1], niv: D.niveles[x[2]], sig: x[3], na: x[4], pm: x[5], nom: x[6] });
  });
  function clave(r) {
    if (r.tipo === "n") return "n:" + r.niv;
    if (r.capa !== "exigible") return "c:" + r.capa;
    return "e:" + (r.est === "autorregulacion" ? "fuera" : r.est);
  }
  function color(r) { return r.tipo === "n" ? COLOR.nueva : r.capa !== "exigible" ? "#c7cad6" : COLOR[r.est]; }

  // ---------- filtros
  var F = [
    ["e:recuperada", "Recuperada", COLOR.recuperada, true],
    ["e:al_reves", "Par, dirección al revés", COLOR.al_reves, true],
    ["e:al_alcance", "A nuestro alcance", COLOR.al_alcance, true],
    ["e:fuera", "Fuera de alcance", COLOR.fuera, true]
  ];
  D.niveles_nuevas.forEach(function (n) { F.push(["n:" + n, "Nueva, " + NIVEL[n], COLOR.nueva, true]); });
  F.push(["c:homologia", "Base: por homología", "#c7cad6", false]);
  F.push(["c:excluida_por_archivo", "Base: artículo excluido", "#c7cad6", false]);
  var visible = {}, cuenta = {};
  R.forEach(function (r) { var k = clave(r); cuenta[k] = (cuenta[k] || 0) + (r.tipo === "g" ? r.nf : 1); });
  var cajaF = document.getElementById("filtros");
  F.forEach(function (f) {
    visible[f[0]] = f[3];
    var l = document.createElement("label"); l.className = "f";
    var c = document.createElement("input"); c.type = "checkbox"; c.checked = f[3];
    c.addEventListener("change", function () { visible[f[0]] = c.checked; alCambiar(); });
    var i = document.createElement("i"); i.style.background = f[2];
    var s = document.createElement("span"); s.textContent = f[1];
    var e = document.createElement("em"); e.textContent = fmt(cuenta[f[0]] || 0);
    l.appendChild(c); l.appendChild(i); l.appendChild(s); l.appendChild(e); cajaF.appendChild(l);
  });
  var ORDEN = {}; F.forEach(function (f, k) { ORDEN[f[0]] = k; });
  // Signo: el de la base en sus relaciones y el de la red en las nuevas. Una relación de la
  // base con filas «+» y filas «−» se ve con cualquiera de los dos.
  var SIGNOS = [["+", "Activa (+)"], ["-", "Reprime (\u2212)"], ["o", "Sin signo u otro"]];
  var signoVisible = {}, cuentaSigno = {};
  R.forEach(function (r) {
    var partes = r.tipo === "n" ? [r.sig === "activates" ? "+" : r.sig === "represses" ? "-" : "o"] :
      (r.sig || "?").split("/").map(function (x) { return x === "+" || x === "-" ? x : "o"; });
    r.cs = partes.filter(function (x, k) { return partes.indexOf(x) === k; });
    r.cs.forEach(function (x) { cuentaSigno[x] = (cuentaSigno[x] || 0) + 1; });
  });
  var cajaS = document.getElementById("signos");
  SIGNOS.forEach(function (g) {
    signoVisible[g[0]] = true;
    var l = document.createElement("label"); l.className = "f";
    var c = document.createElement("input"); c.type = "checkbox"; c.checked = true;
    c.addEventListener("change", function () { signoVisible[g[0]] = c.checked; alCambiar(); });
    var t = document.createElement("span"); t.textContent = g[1];
    var e = document.createElement("em"); e.textContent = fmt(cuentaSigno[g[0]] || 0);
    l.appendChild(c); l.appendChild(t); l.appendChild(e); cajaS.appendChild(l);
  });
  function alCambiar() {
    grados();
    if (elegido !== null) { ego = armarEgo(elegido); mostrar(elegido); ajustar(); }
    pintar();
  }
  function seVe(r) {
    if (!visible[clave(r)]) return false;
    for (var k = 0; k < r.cs.length; k++) if (signoVisible[r.cs[k]]) return true;
    return false;
  }
  function grados() {
    N.forEach(function (n) { n.g = 0; });
    R.forEach(function (r) { if (seVe(r)) { N[r.s].g++; N[r.t].g++; } });
  }

  // ---------- cifras
  var P = D.conteos.principal;
  document.getElementById("titulo").textContent = D.titulo;
  document.getElementById("c-rep").textContent = "Reproduce " + fmt(P.recuperada) + " de " + fmt(P.filas);
  document.getElementById("c-rep-d").textContent = (P.filas ? (100 * P.recuperada / P.filas).toFixed(1) : "0") +
    " % de las filas exigibles (sin el estrato BioBERT). Al alcance: " + fmt(P.al_alcance) +
    "; dirección al revés: " + fmt(P.al_reves) + ".";
  document.getElementById("c-nue").textContent = "Añade " + fmt(D.nuevas.length);
  document.getElementById("c-nue-d").textContent = "relaciones que la base no registra (" +
    D.niveles_nuevas.map(function (n) { return NIVEL[n]; }).join(", ") + ").";

  // ---------- lista de reguladores
  var porReg = {};
  R.forEach(function (r) {
    if (r.tipo !== "g" || r.capa !== "exigible") return;
    var o = porReg[r.s] || (porReg[r.s] = { i: r.s, n: 0, recuperada: 0, al_reves: 0, al_alcance: 0, fuera: 0 });
    o.n += r.nf; o[r.est === "autorregulacion" ? "fuera" : r.est] += r.nf;
  });
  var lista = Object.keys(porReg).map(function (k) { return porReg[k]; })
    .sort(function (a, b) { return b.n - a.n || etiqueta(N[a.i]).localeCompare(etiqueta(N[b.i])); });
  var cajaR = document.getElementById("reguladores"), botonReg = {};
  function fila(o) {
    var b = document.createElement("button"); b.type = "button"; b.className = "fila";
    var n = document.createElement("span"); n.className = "nom"; n.textContent = etiqueta(N[o.i]);
    var ba = document.createElement("span"); ba.className = "barra";
    ["recuperada", "al_reves", "al_alcance", "fuera"].forEach(function (e) {
      if (!o[e]) return;
      var s = document.createElement("span"); s.style.width = (100 * o[e] / o.n) + "%"; s.style.background = COLOR[e];
      ba.appendChild(s);
    });
    var c = document.createElement("span"); c.className = "num"; c.textContent = o.recuperada + "/" + o.n;
    b.title = etiqueta(N[o.i]) + ": " + o.recuperada + " recuperadas de " + o.n;
    b.appendChild(n); b.appendChild(ba); b.appendChild(c);
    b.addEventListener("click", function () { elegir(o.i); });
    return b;
  }
  lista.forEach(function (o) { var b = fila(o); botonReg[o.i] = b; cajaR.appendChild(b); });

  // ---------- buscador
  var buscar = document.getElementById("buscar"), hallados = document.getElementById("hallados");
  buscar.addEventListener("input", function () {
    var q = buscar.value.trim().toLowerCase(); hallados.textContent = "";
    if (q.length < 2) return;
    var res = N.filter(function (n) {
      return n.locus.toLowerCase().indexOf(q) === 0 || (n.sim && n.sim.toLowerCase().indexOf(q) >= 0);
    }).sort(function (a, b) {
      var ea = (a.sim || "").toLowerCase() === q ? 0 : 1, eb = (b.sim || "").toLowerCase() === q ? 0 : 1;
      return ea - eb || etiqueta(a).localeCompare(etiqueta(b));
    }).slice(0, 10);
    if (!res.length) { var p = document.createElement("p"); p.className = "vacio"; p.textContent = "Ningún gen de la red coincide."; hallados.appendChild(p); return; }
    res.forEach(function (n) {
      var b = document.createElement("button"); b.type = "button"; b.className = "fila";
      b.style.gridTemplateColumns = "1fr 70px";
      var a = document.createElement("span"); a.className = "nom"; a.textContent = etiqueta(n);
      var c = document.createElement("span"); c.className = "num"; c.textContent = n.locus;
      b.appendChild(a); b.appendChild(c);
      b.addEventListener("click", function () { elegir(n.i); });
      hallados.appendChild(b);
    });
  });

  // ---------- acomodo del mapa (fuerzas, con rejilla para la repulsión)
  var semilla = 20261214;
  function azar() { semilla = (semilla * 1664525 + 1013904223) % 4294967296; return semilla / 4294967296; }
  var radio0 = 26 * Math.sqrt(N.length + 1);
  N.forEach(function (n) { var a = azar() * 6.2832, r = Math.sqrt(azar()) * radio0; n.x = r * Math.cos(a); n.y = r * Math.sin(a); });
  var CELDA = 90, PASOS = 260, paso = 0;
  function unPaso(alfa) {
    var rej = {}, i, n, k;
    for (i = 0; i < N.length; i++) {
      n = N[i]; k = Math.floor(n.x / CELDA) + "," + Math.floor(n.y / CELDA);
      (rej[k] || (rej[k] = [])).push(n);
    }
    for (i = 0; i < N.length; i++) {
      n = N[i];
      var cx = Math.floor(n.x / CELDA), cy = Math.floor(n.y / CELDA);
      for (var dx = -1; dx <= 1; dx++) for (var dy = -1; dy <= 1; dy++) {
        var c = rej[(cx + dx) + "," + (cy + dy)]; if (!c) continue;
        for (var j = 0; j < c.length; j++) {
          var m = c[j]; if (m.i <= n.i) continue;
          var ex = n.x - m.x, ey = n.y - m.y, d2 = ex * ex + ey * ey;
          if (d2 > CELDA * CELDA) continue;
          if (d2 < 1) { ex = azar() - .5; ey = azar() - .5; d2 = 1; }
          var f = 900 / d2 * alfa; n.vx += ex * f; n.vy += ey * f; m.vx -= ex * f; m.vy -= ey * f;
        }
      }
    }
    for (i = 0; i < R.length; i++) {
      var r = R[i], a = N[r.s], b = N[r.t]; if (a === b) continue;
      var sx = b.x - a.x, sy = b.y - a.y, d = Math.sqrt(sx * sx + sy * sy) || 1;
      var fu = (d - 46) / d * 0.035 * alfa; a.vx += sx * fu; a.vy += sy * fu; b.vx -= sx * fu; b.vy -= sy * fu;
    }
    for (i = 0; i < N.length; i++) {
      n = N[i]; n.vx -= n.x * 0.006 * alfa; n.vy -= n.y * 0.006 * alfa;
      n.vx *= 0.82; n.vy *= 0.82;
      var vel = Math.sqrt(n.vx * n.vx + n.vy * n.vy); if (vel > 40) { n.vx *= 40 / vel; n.vy *= 40 / vel; }
      n.x += n.vx; n.y += n.vy;
    }
  }

  // ---------- lienzo
  var lienzo = document.getElementById("lienzo"), ctx = lienzo.getContext("2d");
  var pie = document.getElementById("pie"), tip = document.getElementById("tip");
  var cam = { k: 1, x: 0, y: 0 }, ancho = 0, alto = 0, dpr = 1;
  var elegido = null, ego = null;   // ego: {pos: {i: [x, y]}, rels: [...]}
  // Vista 3D del mapa completo: mismo acomodo por fuerzas con una dimensión más, proyectado a
  // mano sobre el lienzo (sin bibliotecas: el archivo no carga nada de internet).
  var tres = { on: false, paso: 0, yaw: 0.6, pitch: -0.3, zoom: 1, R: 1, cuadro: 0,
    gira: !(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) };
  var PASOS3 = 180;
  var COLOR3 = { recuperada: "#3ddc97", al_reves: "#ffb84d", al_alcance: "#5aa2ff", fuera: "#8a90a8",
    autorregulacion: "#8a90a8", nueva: "#a98bff", otra: "#5d6178" };
  function en3d() { return tres.on && !ego; }
  function color3(r) { return r.tipo === "n" ? COLOR3.nueva : r.capa !== "exigible" ? COLOR3.otra : COLOR3[r.est]; }
  function sembrar3d() {
    N.forEach(function (n) { n.X = n.x; n.Y = n.y; n.Z = (azar() - 0.5) * radio0; n.wx = 0; n.wy = 0; n.wz = 0; });
  }
  function medir3d() {
    var m = 1; N.forEach(function (n) { if (!n.g) return; var d = Math.sqrt(n.X * n.X + n.Y * n.Y + n.Z * n.Z); if (d > m) m = d; });
    tres.R = m;
  }
  function unPaso3d(alfa) {
    var rej = {}, i, n, k;
    for (i = 0; i < N.length; i++) {
      n = N[i]; k = Math.floor(n.X / CELDA) + "," + Math.floor(n.Y / CELDA) + "," + Math.floor(n.Z / CELDA);
      (rej[k] || (rej[k] = [])).push(n);
    }
    for (i = 0; i < N.length; i++) {
      n = N[i];
      var cx = Math.floor(n.X / CELDA), cy = Math.floor(n.Y / CELDA), cz = Math.floor(n.Z / CELDA);
      for (var dx = -1; dx <= 1; dx++) for (var dy = -1; dy <= 1; dy++) for (var dz = -1; dz <= 1; dz++) {
        var c = rej[(cx + dx) + "," + (cy + dy) + "," + (cz + dz)]; if (!c) continue;
        for (var j = 0; j < c.length; j++) {
          var m = c[j]; if (m.i <= n.i) continue;
          var ex = n.X - m.X, ey = n.Y - m.Y, ez = n.Z - m.Z, d2 = ex * ex + ey * ey + ez * ez;
          if (d2 > CELDA * CELDA) continue;
          if (d2 < 1) { ex = azar() - .5; ey = azar() - .5; ez = azar() - .5; d2 = 1; }
          var f = 900 / d2 * alfa;
          n.wx += ex * f; n.wy += ey * f; n.wz += ez * f; m.wx -= ex * f; m.wy -= ey * f; m.wz -= ez * f;
        }
      }
    }
    for (i = 0; i < R.length; i++) {
      var r = R[i], a = N[r.s], b = N[r.t]; if (a === b) continue;
      var sx = b.X - a.X, sy = b.Y - a.Y, sz = b.Z - a.Z, d = Math.sqrt(sx * sx + sy * sy + sz * sz) || 1;
      var fu = (d - 46) / d * 0.035 * alfa;
      a.wx += sx * fu; a.wy += sy * fu; a.wz += sz * fu; b.wx -= sx * fu; b.wy -= sy * fu; b.wz -= sz * fu;
    }
    for (i = 0; i < N.length; i++) {
      n = N[i]; n.wx -= n.X * 0.006 * alfa; n.wy -= n.Y * 0.006 * alfa; n.wz -= n.Z * 0.006 * alfa;
      n.wx *= 0.82; n.wy *= 0.82; n.wz *= 0.82;
      var vel = Math.sqrt(n.wx * n.wx + n.wy * n.wy + n.wz * n.wz);
      if (vel > 40) { n.wx *= 40 / vel; n.wy *= 40 / vel; n.wz *= 40 / vel; }
      n.X += n.wx; n.Y += n.wy; n.Z += n.wz;
    }
  }
  function acomodar3d() {
    var t0 = performance.now();
    while (tres.paso < PASOS3 && performance.now() - t0 < 14) { unPaso3d(1 - 0.85 * tres.paso / PASOS3); tres.paso++; }
    medir3d();
    if (en3d()) pintar();
    if (tres.paso < PASOS3) setTimeout(acomodar3d, 0);
  }
  function pintar3d() {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, ancho, alto);
    var cy = Math.cos(tres.yaw), sy = Math.sin(tres.yaw), cp = Math.cos(tres.pitch), sp = Math.sin(tres.pitch);
    var Dc = tres.R * 2.6, base = Math.min(ancho, alto) * 0.46 / tres.R * tres.zoom, i, n, r, a, b;
    for (i = 0; i < N.length; i++) {
      n = N[i]; n.v3 = false; if (!n.g) continue;
      var x1 = n.X * cy + n.Z * sy, z1 = -n.X * sy + n.Z * cy, y1 = n.Y * cp - z1 * sp, z2 = n.Y * sp + z1 * cp, d = Dc + z2;
      if (d < Dc * 0.12) continue;
      var f = Dc / d; n.sx = ancho / 2 + x1 * base * f; n.sy = alto / 2 + y1 * base * f; n.sz = z2; n.sf = f; n.v3 = true;
      n.st = Math.max(0, Math.min(1, (z2 + tres.R) / (2 * tres.R)));   // 0 cerca, 1 lejos
    }
    var lotes = {}, rv = 0;
    for (i = 0; i < R.length; i++) {
      r = R[i]; if (!seVe(r)) continue; rv++;
      a = N[r.s]; b = N[r.t]; if (a === b || !a.v3 || !b.v3) continue;
      var t = (a.st + b.st) / 2, k = (t < 0.4 ? 0 : t < 0.6 ? 1 : 2) + color3(r);
      (lotes[k] || (lotes[k] = [])).push(r);
    }
    ctx.globalCompositeOperation = "lighter";
    var orden = [COLOR3.nueva, COLOR3.otra, COLOR3.fuera, COLOR3.al_alcance, COLOR3.al_reves, COLOR3.recuperada];
    [2, 1, 0].forEach(function (banda) {
      orden.forEach(function (c, q) {
        var lote = lotes[banda + c]; if (!lote || orden.indexOf(c) !== q) return;
        ctx.strokeStyle = c; ctx.globalAlpha = [0.6, 0.3, 0.13][banda] * (c === COLOR3.nueva ? 0.6 : 1);
        ctx.lineWidth = [1.25, 0.85, 0.55][banda]; ctx.beginPath();
        lote.forEach(function (r) { a = N[r.s]; b = N[r.t]; ctx.moveTo(a.sx, a.sy); ctx.lineTo(b.sx, b.sy); });
        ctx.stroke();
      });
    });
    ctx.globalCompositeOperation = "source-over";
    var vis = N.filter(function (n) { return n.v3; }).sort(function (a, b) { return b.sz - a.sz; }), rotulos = [];
    vis.forEach(function (n) {
      n.sr = Math.max(0.9, radio(n) * n.sf * Math.sqrt(tres.zoom) * 0.75);
      ctx.globalAlpha = 0.28 + 0.72 * (1 - n.st);
      ctx.beginPath(); ctx.arc(n.sx, n.sy, n.sr, 0, 6.2832);
      ctx.fillStyle = n.tf ? "#f4f2ff" : "#9296bd"; ctx.fill();
      if (n.sr > 6 && n.st < 0.62) rotulos.push(n);
    });
    ctx.globalAlpha = 1; ctx.font = '12px "Segoe UI", system-ui, sans-serif'; ctx.textBaseline = "middle"; ctx.textAlign = "left";
    rotulos.sort(function (a, b) { return b.sr - a.sr; }).slice(0, 70).forEach(function (n) {
      ctx.globalAlpha = 0.55 + 0.45 * (1 - n.st);
      ctx.lineWidth = 3; ctx.strokeStyle = "rgba(12,10,34,.85)"; ctx.strokeText(etiqueta(n), n.sx + n.sr + 4, n.sy);
      ctx.fillStyle = "#ffffff"; ctx.fillText(etiqueta(n), n.sx + n.sr + 4, n.sy);
    });
    ctx.globalAlpha = 1;
    pie.textContent = fmt(vis.length) + " genes · " + fmt(rv) + " relaciones" + (tres.paso < PASOS3 ? " · acomodando…" : "") +
      " · arrastrar: girar · rueda: acercar · clic: elegir un gen";
  }
  function medir() {
    dpr = window.devicePixelRatio || 1; ancho = lienzo.clientWidth; alto = lienzo.clientHeight;
    lienzo.width = Math.round(ancho * dpr); lienzo.height = Math.round(alto * dpr);
  }
  function pos(n) { return ego ? ego.pos[n.i] : [n.x, n.y]; }
  function radio(n) { return 2.4 + Math.min(Math.sqrt(n.g) * 0.9, 11); }
  function ajustar() {
    if (en3d()) { tres.zoom = 1; return; }
    var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, hay = false;
    N.forEach(function (n) {
      if (ego ? !ego.pos[n.i] : !n.g) return;
      var p = pos(n); hay = true;
      x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]);
    });
    if (!hay) { cam = { k: 1, x: ancho / 2, y: alto / 2 }; return; }
    var m = Math.min(ego ? 110 : 40, ancho * 0.16, alto * 0.16);
    cam.k = Math.min((ancho - 2 * m) / Math.max(x1 - x0, 1), (alto - 2 * m) / Math.max(y1 - y0, 1), 2.2);
    cam.x = ancho / 2 - cam.k * (x0 + x1) / 2; cam.y = alto / 2 - cam.k * (y0 + y1) / 2;
  }
  function punta(r, ax, ay, bx, by, rb) {
    // Flecha para «+», barra para «−», punto para lo demás.
    var dx = bx - ax, dy = by - ay, d = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / d, uy = dy / d;
    var px = bx - ux * (rb + 2), py = by - uy * (rb + 2), t = 7;
    var signo = r.tipo === "n" ? (r.sig === "activates" ? "+" : r.sig === "represses" ? "-" : "?") : r.sig;
    ctx.beginPath();
    if (signo === "-") { ctx.moveTo(px - uy * t, py + ux * t); ctx.lineTo(px + uy * t, py - ux * t); ctx.lineWidth = 2.6; ctx.stroke(); }
    else if (signo === "+") {
      ctx.moveTo(px, py); ctx.lineTo(px - ux * t * 1.5 - uy * t * .7, py - uy * t * 1.5 + ux * t * .7);
      ctx.lineTo(px - ux * t * 1.5 + uy * t * .7, py - uy * t * 1.5 - ux * t * .7); ctx.closePath(); ctx.fill();
    } else { ctx.arc(px - ux * 3, py - uy * 3, 3, 0, 6.2832); ctx.fill(); }
  }
  function pintar() {
    if (en3d()) { pintar3d(); return; }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, ancho, alto);
    ctx.setTransform(dpr * cam.k, 0, 0, dpr * cam.k, dpr * cam.x, dpr * cam.y);
    var rels = ego ? ego.rels : R, i, r, a, b, grupos = {};
    for (i = 0; i < rels.length; i++) {
      r = rels[i]; if (!seVe(r) || r.s === r.t) continue;
      (grupos[color(r)] || (grupos[color(r)] = [])).push(r);
    }
    // Lo nuevo va abajo y lo recuperado arriba: si no, el color que más hay tapa a los demás.
    var capasDeColor = [COLOR.nueva, "#c7cad6", COLOR.fuera, COLOR.al_alcance, COLOR.al_reves, COLOR.recuperada];
    capasDeColor.filter(function (c, k) { return grupos[c] && capasDeColor.indexOf(c) === k; }).forEach(function (c) {
      ctx.strokeStyle = c; ctx.fillStyle = c;
      ctx.globalAlpha = ego ? (ego.grande ? 0.28 : 0.9) : (c === COLOR.nueva ? 0.22 : c === COLOR.recuperada ? 0.7 : 0.5);
      ctx.lineWidth = (ego ? 1.6 : 0.9) / cam.k; ctx.beginPath();
      grupos[c].forEach(function (r) { a = pos(N[r.s]); b = pos(N[r.t]); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); });
      ctx.stroke();
      if (ego && !ego.grande) grupos[c].forEach(function (r) {
        a = pos(N[r.s]); b = pos(N[r.t]); ctx.save(); ctx.lineWidth = 2.4 / cam.k;
        var e = 1 / cam.k; ctx.translate(b[0], b[1]); ctx.scale(e, e);
        punta(r, (a[0] - b[0]) * cam.k, (a[1] - b[1]) * cam.k, 0, 0, radio(N[r.t]) * (ego ? 1.6 : 1));
        ctx.restore();
      });
    });
    ctx.globalAlpha = 1;
    var rotulos = [];
    N.forEach(function (n) {
      if (ego ? !ego.pos[n.i] : !n.g) return;
      var p = pos(n), rr = ego && ego.grande ? (n.i === elegido ? 15 : 5.5) :
        radio(n) * (ego ? 1.6 : 1) / (ego ? cam.k : Math.sqrt(cam.k));
      ctx.beginPath(); ctx.arc(p[0], p[1], rr, 0, 6.2832);
      ctx.fillStyle = n.i === elegido ? "#e0457b" : ego ? ego.col[n.i] : (n.tf ? NOCHE : "#7b8096"); ctx.fill();
      if (ego || n.i === elegido || rr * cam.k > 6.5) rotulos.push([n, p, rr]);
    });
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var letra = ego ? Math.max(4, Math.min(13, 12.5 * cam.k)) : 11.5, fuente = 'px "Segoe UI", system-ui, sans-serif';
    ctx.textBaseline = "middle";
    rotulos.forEach(function (x) {
      var n = x[0], sx = x[1][0] * cam.k + cam.x, sy = x[1][1] * cam.k + cam.y, t = etiqueta(n), d = x[2] * cam.k + 5;
      var centro = ego && n.i === elegido, izq = ego && !centro && x[1][0] < 0;
      if (ego && ego.grande && !centro) t = izq ? t + " " + ego.sig[n.i] : ego.sig[n.i] + " " + t;
      ctx.font = (centro ? "bold " + Math.max(11, letra + 1.5) : letra) + fuente;
      ctx.textAlign = centro ? "center" : izq ? "right" : "left";
      if (centro) { sy -= d + 9; d = 0; }
      ctx.lineWidth = 3; ctx.strokeStyle = "rgba(255,255,255,.9)"; ctx.strokeText(t, sx + (izq ? -d : d), sy);
      ctx.fillStyle = TINTA; ctx.fillText(t, sx + (izq ? -d : d), sy);
    });
    var nv = 0, rv = 0; N.forEach(function (n) { if (ego ? ego.pos[n.i] : n.g) nv++; });
    rels.forEach(function (r) { if (seVe(r)) rv++; });
    pie.textContent = fmt(nv) + " genes · " + fmt(rv) + " relaciones" + (paso < PASOS && !ego ? " · acomodando…" : "") +
      (ego ? (ego.grande ? " · el color del punto es el estado · + activa · − reprime · ? sin signo" : " · flecha: activa · barra: reprime · punto: sin signo") : " · rueda: acercar · arrastrar: mover · clic: elegir un gen");
  }

  // ---------- vecindario de un gen
  function vecinos(i) {
    var sale = [], entra = [];
    R.forEach(function (r) { if (r.s === i && r.t !== i) sale.push(r); else if (r.t === i && r.s !== i) entra.push(r); });
    var ord = function (a, b) {
      return ORDEN[clave(a)] - ORDEN[clave(b)] || etiqueta(N[a.s === i ? a.t : a.s]).localeCompare(etiqueta(N[b.s === i ? b.t : b.s]));
    };
    sale.sort(ord); entra.sort(ord);
    return { sale: sale, entra: entra };
  }
  function signoDe(r) {
    if (r.tipo === "n") return r.sig === "activates" ? "+" : r.sig === "represses" ? "\u2212" : "?";
    return r.sig === "+" ? "+" : r.sig === "-" ? "\u2212" : r.sig.indexOf("/") > 0 ? "\u00b1" : "?";
  }
  function armarEgo(i) {
    // El gen al centro; a la derecha lo que regula y a la izquierda quien lo regula. Hasta 34
    // por lado van en arco, con flechas; si son más, en columnas, con el signo en el rótulo.
    var w = vecinos(i), p = {}, col = {}, sig = {}; p[i] = [0, 0];
    function lado(rels, otro, dir) {
      var ids = [];
      rels.forEach(function (r) {
        if (!seVe(r)) return; var o = otro(r);
        if (p[o] === undefined && ids.indexOf(o) < 0) { ids.push(o); col[o] = color(r); sig[o] = signoDe(r); }
      });
      var n = ids.length; if (!n) return 0;
      if (n <= 34) {
        var abre = Math.min(2.5, 0.35 + n * 0.09), rad = Math.max(200, n * 19 / abre);
        ids.forEach(function (o, k) {
          var ang = (dir > 0 ? 0 : Math.PI) + (n === 1 ? 0 : (k / (n - 1) - 0.5) * abre) * dir;
          p[o] = [rad * Math.cos(ang), rad * Math.sin(ang)];
        });
      } else {
        var filas = Math.max(12, Math.min(36, Math.ceil(Math.sqrt(n * 4))));
        ids.forEach(function (o, k) {
          var c = Math.floor(k / filas), q = k % filas, enCol = Math.min(filas, n - c * filas);
          p[o] = [dir * (230 + c * 138), (q - (enCol - 1) / 2) * 19];
        });
      }
      return n;
    }
    var a = lado(w.sale, function (r) { return r.t; }, 1), b = lado(w.entra, function (r) { return r.s; }, -1);
    return { pos: p, col: col, sig: sig, grande: a > 34 || b > 34,
      rels: w.sale.concat(w.entra).filter(function (r) { return p[r.s] && p[r.t]; }) };
  }

  // ---------- panel de detalle
  var detalle = document.getElementById("detalle");
  function ligas(pm) {
    return pm.map(function (x) { return '<a href="https://pubmed.ncbi.nlm.nih.gov/' + encodeURIComponent(x) + '/" target="_blank" rel="noopener">' + x.replace(/[^0-9]/g, "") + "</a>"; }).join(", ");
  }
  function tarjeta(r, i) {
    var otro = N[r.s === i ? r.t : r.s], b = document.createElement("button");
    b.type = "button"; b.className = "rel"; b.style.borderLeftColor = r.tipo === "n" ? COLOR.nueva : COLOR[r.est];
    var et, d;
    if (r.tipo === "n") {
      et = "Nueva, " + NIVEL[r.niv];
      d = "Signo de la red: " + ({ activates: "activa", represses: "reprime", regulates: "sin signo", mixto: "mixto" }[r.sig] || "sin signo") +
        " · " + r.na + (r.na === 1 ? " artículo" : " artículos") + (r.pm.length ? " · PMID " + ligas(r.pm) : "") + "<br>En la red: " + esc(r.nom);
    } else {
      et = r.capa === "homologia" ? "Base, por homología" : r.capa === "excluida_por_archivo" ? "Base, artículo excluido" : NOMBRE[r.est];
      d = "Signo en la base: " + esc(r.sig || "sin dato") + (r.sigN ? " · en la red: " + esc(r.sigN) + (r.jui ? " (" + esc(r.jui) + ")" : "") : "") +
        (r.niv ? " · " + NIVEL[r.niv] : "") + " · " + r.nf + (r.nf === 1 ? " fila" : " filas") + (r.bio ? " · origen BioBERT" : "") +
        (r.est === "fuera" || r.est === "al_alcance" ? "<br>" + GRUPO[r.grp] : "") +
        (r.est === "autorregulacion" ? "<br>La regla del flujo excluye la autorregulación" : "") +
        (r.pm.length ? "<br>Cita PMID " + ligas(r.pm) : "");
    }
    b.innerHTML = '<span class="et">' + esc(et) + "</span><b>" + esc(etiqueta(otro)) + "</b> <small>" + esc(otro.sim ? otro.locus : "") + '</small><span class="d">' + d + "</span>";
    b.addEventListener("click", function (e) { if (e.target.tagName !== "A") elegir(otro.i); });
    return b;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function mostrar(i) {
    var n = N[i], w = vecinos(i); detalle.textContent = "";
    var h = document.createElement("h1"); h.innerHTML = "<i>" + esc(etiqueta(n)) + "</i><small>" + esc(n.sim ? n.locus : "") + (n.tf ? " · regulador" : "") + "</small>";
    var p = document.createElement("p"); p.className = "sub"; p.textContent = n.prod || "";
    detalle.appendChild(h); detalle.appendChild(p);
    var autos = R.filter(function (r) { return r.s === i && r.t === i; });
    [["Regula a", w.sale], ["Lo regulan", w.entra], ["Autorregulación", autos]].forEach(function (g) {
      var vis = g[1].filter(seVe); if (g[0] === "Autorregulación" && !vis.length) return;
      var t = document.createElement("h2"); t.textContent = g[0] + " (" + vis.length + ")"; detalle.appendChild(t);
      if (!vis.length) { var q = document.createElement("p"); q.className = "vacio"; q.textContent = "Nada con lo que está marcado en «Qué se dibuja»."; detalle.appendChild(q); }
      vis.forEach(function (r) { detalle.appendChild(tarjeta(r, i)); });
    });
    document.getElementById("der").scrollTop = 0;
  }
  function elegir(i) {
    elegido = i; ego = armarEgo(i);
    document.getElementById("b-mapa").hidden = false;
    Object.keys(botonReg).forEach(function (k) { botonReg[k].classList.toggle("sel", +k === i); });
    vestir(); mostrar(i); ajustar(); pintar();
  }
  function soltar() {
    elegido = null; ego = null; document.getElementById("b-mapa").hidden = true;
    Object.keys(botonReg).forEach(function (k) { botonReg[k].classList.remove("sel"); });
    detalle.innerHTML = '<p class="vacio">Elige un gen en el mapa, en la lista de reguladores o con el buscador para ver sus relaciones una por una.</p>';
    vestir(); if (!tres.on) ajustar(); pintar(); girar();
  }
  // ---------- vista 3D: botones y giro
  var b3 = document.getElementById("b-3d"), bGirar = document.getElementById("b-girar");
  function vestir() {
    lienzo.parentNode.classList.toggle("oscuro", en3d());
    b3.textContent = tres.on ? "Vista plana" : "Vista 3D"; b3.setAttribute("aria-pressed", tres.on ? "true" : "false");
    bGirar.hidden = !en3d(); bGirar.textContent = tres.gira ? "Detener giro" : "Girar";
  }
  function girar() {
    if (tres.cuadro) return;
    (function cuadro() {
      tres.cuadro = 0;
      if (!en3d() || !tres.gira || arrastre) return;
      tres.yaw += 0.0028; pintar(); tres.cuadro = requestAnimationFrame(cuadro);
    })();
  }
  b3.addEventListener("click", function () {
    tres.on = !tres.on;
    if (tres.on && !tres.paso) { sembrar3d(); medir3d(); setTimeout(acomodar3d, 0); }
    vestir(); if (!en3d()) ajustar(); pintar(); girar();
  });
  bGirar.addEventListener("click", function () { tres.gira = !tres.gira; vestir(); girar(); });

  // ---------- ratón y teclado
  function bajo(mx, my) {
    var mejor = null, dm = 1e9;
    if (en3d()) {
      N.forEach(function (n) {
        if (!n.v3) return;
        var dx = n.sx - mx, dy = n.sy - my, d = dx * dx + dy * dy, lim = Math.max(8, n.sr + 4);
        if (d < lim * lim && d < dm) { dm = d; mejor = n; }
      });
      return mejor;
    }
    N.forEach(function (n) {
      if (ego ? !ego.pos[n.i] : !n.g) return;
      var p = pos(n), dx = p[0] * cam.k + cam.x - mx, dy = p[1] * cam.k + cam.y - my, d = dx * dx + dy * dy;
      var lim = Math.max(8, (ego && ego.grande ? 5.5 * cam.k : radio(n) * (ego ? 1.6 : Math.sqrt(cam.k))) + 4);
      if (d < lim * lim && d < dm) { dm = d; mejor = n; }
    });
    return mejor;
  }
  var arrastre = null;
  lienzo.addEventListener("mousedown", function (e) { arrastre = { x: e.clientX, y: e.clientY, cx: cam.x, cy: cam.y, yaw: tres.yaw, pitch: tres.pitch, movio: false }; lienzo.classList.add("arrastra"); });
  window.addEventListener("mousemove", function (e) {
    var c = lienzo.getBoundingClientRect();
    if (arrastre) {
      var dx = e.clientX - arrastre.x, dy = e.clientY - arrastre.y;
      if (Math.abs(dx) + Math.abs(dy) > 3) arrastre.movio = true;
      if (en3d()) {
        tres.yaw = arrastre.yaw + dx * 0.006; tres.pitch = Math.max(-1.5, Math.min(1.5, arrastre.pitch + dy * 0.006));
        pintar(); return;
      }
      cam.x = arrastre.cx + dx; cam.y = arrastre.cy + dy; pintar(); return;
    }
    if (e.target !== lienzo) { tip.style.display = "none"; return; }
    var n = bajo(e.clientX - c.left, e.clientY - c.top);
    if (!n) { tip.style.display = "none"; return; }
    tip.textContent = etiqueta(n) + (n.sim ? " · " + n.locus : ""); tip.style.display = "block";
    tip.style.left = (e.clientX - c.left + 12) + "px"; tip.style.top = (e.clientY - c.top + 12) + "px";
  });
  window.addEventListener("mouseup", function (e) {
    if (!arrastre) return;
    var a = arrastre; arrastre = null; lienzo.classList.remove("arrastra");
    if (a.movio && en3d() && tres.gira) { tres.gira = false; vestir(); }   // quien gira a mano, manda
    if (a.movio || e.target !== lienzo) return;
    var c = lienzo.getBoundingClientRect(), n = bajo(e.clientX - c.left, e.clientY - c.top);
    if (n) elegir(n.i);
  });
  function acercar(f, mx, my) {
    if (en3d()) { tres.zoom = Math.max(0.3, Math.min(14, tres.zoom * f)); pintar(); return; }
    var k = Math.max(0.03, Math.min(8, cam.k * f));
    cam.x = mx - (mx - cam.x) * k / cam.k; cam.y = my - (my - cam.y) * k / cam.k; cam.k = k; pintar();
  }
  lienzo.addEventListener("wheel", function (e) {
    e.preventDefault(); var c = lienzo.getBoundingClientRect();
    acercar(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX - c.left, e.clientY - c.top);
  }, { passive: false });
  document.getElementById("b-mas").addEventListener("click", function () { acercar(1.3, ancho / 2, alto / 2); });
  document.getElementById("b-menos").addEventListener("click", function () { acercar(1 / 1.3, ancho / 2, alto / 2); });
  document.getElementById("b-ajustar").addEventListener("click", function () { ajustar(); pintar(); });
  document.getElementById("b-mapa").addEventListener("click", soltar);
  window.addEventListener("keydown", function (e) { if (e.key === "Escape" && elegido !== null) soltar(); });
  window.addEventListener("resize", function () { medir(); pintar(); });

  // ---------- arranque
  medir(); grados();
  function animar() {
    var t0 = performance.now();
    while (paso < PASOS && performance.now() - t0 < 14) { unPaso(1 - 0.85 * paso / PASOS); paso++; }
    if (!ego) { if (paso % 20 === 0 || paso >= PASOS) ajustar(); pintar(); }
    // setTimeout y no requestAnimationFrame: en una pestaña de fondo el segundo se detiene.
    if (paso < PASOS) setTimeout(animar, 0);
  }
  ajustar(); pintar(); setTimeout(animar, 0);
  window.__vg = { tres: tres, elegir: elegir, soltar: soltar, nodos: N.length, relaciones: R.length,
    listo: function () { return paso >= PASOS; }, indice: function (s) { for (var i = 0; i < N.length; i++) if (N[i].locus === s || N[i].sim === s) return i; return -1; } };
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    raise SystemExit(main())
