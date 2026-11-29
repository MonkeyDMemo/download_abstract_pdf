"""La precisión del agente curador con la anotación ciega del experto (tanda 3).

    python -m grn_verificacion.precision_curador --anotacion A.csv \
        --llave llave.csv [--jurado anotaciones_jurado.csv] [--json J]

Cada ítem de la tanda 3 es una relación que el agente curador agrega a la red
(`grn_ouroboros.cli muestra-curador --fuera-de`): las oraciones que cita,
unidas, con el regulador como entidad 1 y el blanco como entidad 2. El
experto no ve qué dijo el agente; anota con la rúbrica de siempre
(`docs/rubrica-anotacion.md`). El protocolo es `docs/protocolo-tanda3.md`.

Reglas, las mismas de `precision_ciega`:

- **Correcta** = `relacion` `si` y `direccion` `1>2` (la del agente). Es la
  precisión «con dirección», la que se compara con el 72.9 % del jurado y el
  47.8 % de la red en la tanda 2.
- `dudoso` va al denominador y nunca al numerador; un ítem sin anotar sale de
  todo y se cuenta aparte.
- **Invertidas:** `si` con `2>1`, entre todos los `si`.
- **Signo:** sobre las correctas con signo `+` o `-` del experto. El del
  agente es su `efecto`; `regulates` no da signo y cuenta como error. La
  línea base «siempre +» va sobre la misma base.

Con `--jurado` (el CSV del jurado sobre la misma hoja, de
`grn_verificacion.cli jurado`): la precisión de lo que el agente propone **y**
el jurado confirma, y cuántas de las correctas retiene.

Solo imprime conteos: nunca una oración, un PMID ni el juicio de un ítem. La
hoja es ciega para quien corre esto, también para una sesión de Claude.

Biblioteca estándar y Python 3.8.
"""

import argparse
import collections
import csv
import io
import json
import sys

from grn_verificacion import evaluar, juez, precision_ciega, reentrenar

SIGNO_DEL_AGENTE = {"activates": "+", "represses": "-"}
COLUMNAS_LLAVE = ("id_item", "efecto", "oraciones", "citas_agregadas",
                  "lectores")


def leer_llave(ruta):
    """{id_item: fila} de la llave de la muestra, con las columnas que se
    usan. El error dice qué falta, nunca un valor."""
    with io.open(ruta, encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        faltan = [c for c in COLUMNAS_LLAVE
                  if c not in (lector.fieldnames or [])]
        if faltan:
            raise ValueError("A la llave le faltan columnas: %s."
                             % ", ".join(faltan))
        return dict(((r["id_item"] or "").strip(), r) for r in lector)


def leer_jurado(ruta):
    """{id_item: veredicto} del jurado, con la dirección del agente (1>2)."""
    with io.open(ruta, encoding="utf-8-sig", newline="") as f:
        return dict(((r.get("id_item") or "").strip(),
                     juez.veredicto_oracion(r, "1>2"))
                    for r in csv.DictReader(f))


def _grupo_lectores(fila):
    lectores = [x for x in (fila.get("lectores") or "").split("|") if x]
    return "los_dos" if len(lectores) > 1 else (lectores[0] if lectores
                                                else "sin_lector")


def calcular(anotacion, llave, jurado=None):
    """Los conteos de la tanda. `anotacion` es {id_item: fila} de
    `precision_ciega.leer_anotacion`; `llave`, de `leer_llave`."""
    extra = sorted(set(anotacion) - set(llave))
    if extra:
        raise ValueError("La anotación tiene %d ítems que la llave no tiene: "
                         "no es de esta hoja." % len(extra))
    cuenta = collections.Counter()
    grupos = collections.defaultdict(collections.Counter)
    signo = collections.Counter()
    filtro = collections.Counter()
    for id_item in sorted(llave):
        a = anotacion.get(id_item)
        rel = (a.get("relacion") or "").strip() if a else ""
        if not rel:
            cuenta["sin_anotar"] += 1
            continue
        dire = (a.get("direccion") or "").strip()
        correcta = rel == "si" and dire == "1>2"
        f = llave[id_item]
        cuenta["anotados"] += 1
        cuenta["correctas"] += correcta
        cuenta["si"] += rel == "si"
        cuenta["invertidas"] += rel == "si" and dire == "2>1"
        cuenta["dudosas"] += rel == "dudoso"
        cuenta["no"] += rel == "no"
        for nombre, valor in (
                ("lectores", _grupo_lectores(f)),
                ("citas", "una" if "|" not in (f.get("oraciones") or "")
                 else "varias"),
                ("cita", "completada_por_el_programa"
                 if (f.get("citas_agregadas") or "").strip()
                 else "la_del_lector")):
            grupos[(nombre, valor)]["n"] += 1
            grupos[(nombre, valor)]["correctas"] += correcta
        experto = (a.get("signo") or "").strip()
        if correcta and experto in ("+", "-"):
            signo["n"] += 1
            signo["acierta"] += SIGNO_DEL_AGENTE.get(
                (f.get("efecto") or "").strip()) == experto
            signo["siempre_mas"] += experto == "+"
        if jurado is not None:
            confirma = jurado.get(id_item) == "confirma"
            filtro["acepta"] += confirma
            filtro["acepta_correctas"] += confirma and correcta
            filtro["sin_juicio"] += id_item not in jurado
    salida = collections.OrderedDict([
        ("items", len(llave)), ("sin_anotar", cuenta["sin_anotar"]),
        ("anotados", cuenta["anotados"]),
        ("precision_con_direccion", evaluar.proporcion(
            cuenta["correctas"], cuenta["anotados"])),
        ("veredictos", collections.OrderedDict(
            (k, cuenta[k]) for k in ("si", "no", "dudosas", "invertidas"))),
        ("invertidas_entre_los_si", evaluar.proporcion(cuenta["invertidas"],
                                                       cuenta["si"])),
        ("signo", collections.OrderedDict([
            ("acierta", evaluar.proporcion(signo["acierta"], signo["n"])),
            ("siempre_mas", evaluar.proporcion(signo["siempre_mas"],
                                               signo["n"]))])),
        ("por_grupo", collections.OrderedDict(
            ("%s=%s" % k, evaluar.proporcion(v["correctas"], v["n"]))
            for k, v in sorted(grupos.items()))),
    ])
    if jurado is not None:
        salida["con_el_jurado"] = collections.OrderedDict([
            ("precision", evaluar.proporcion(filtro["acepta_correctas"],
                                             filtro["acepta"])),
            ("retencion", evaluar.proporcion(filtro["acepta_correctas"],
                                             cuenta["correctas"])),
            ("sin_juicio", filtro["sin_juicio"])])
    return salida


def _fmt(p):
    if not p["n"]:
        return "sin ítems"
    return "%d/%d = %.1f %% [%.1f, %.1f]" % (
        p["k"], p["n"], 100 * p["valor"], 100 * p["ic95"][0],
        100 * p["ic95"][1])


def lineas(r):
    yield ("Tanda 3: %d ítems, %d anotados, %d sin anotar."
           % (r["items"], r["anotados"], r["sin_anotar"]))
    yield "Precisión con dirección: %s" % _fmt(r["precision_con_direccion"])
    v = r["veredictos"]
    yield ("si %d, no %d, dudoso %d; invertidas %d (%s de los si)."
           % (v["si"], v["no"], v["dudosas"], v["invertidas"],
              _fmt(r["invertidas_entre_los_si"])))
    yield ("Signo, sobre las correctas con signo del experto: el agente %s; "
           "«siempre +» %s." % (_fmt(r["signo"]["acierta"]),
                                _fmt(r["signo"]["siempre_mas"])))
    for grupo, p in r["por_grupo"].items():
        yield "  %s: %s" % (grupo, _fmt(p))
    j = r.get("con_el_jurado")
    if j:
        yield ("Agente y jurado: precisión %s; retiene %s de las correctas; "
               "%d ítems sin juicio." % (_fmt(j["precision"]),
                                          _fmt(j["retencion"]),
                                          j["sin_juicio"]))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="La precisión del agente curador en la tanda 3.")
    ap.add_argument("--anotacion", required=True)
    ap.add_argument("--llave", required=True)
    ap.add_argument("--jurado", default=None)
    ap.add_argument("--json", default=None)
    args = ap.parse_args(argv)
    try:
        r = calcular(precision_ciega.leer_anotacion(args.anotacion),
                     leer_llave(args.llave),
                     leer_jurado(args.jurado) if args.jurado else None)
        texto = list(lineas(r))
        for linea in texto:
            reentrenar.verificar_publicable(linea)
    except (ValueError, OSError) as e:
        print("ERROR: %s" % e)
        return 1
    for linea in texto:
        print(linea)
    if args.json:
        with io.open(args.json, "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
