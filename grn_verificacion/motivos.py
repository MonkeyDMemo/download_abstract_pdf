# -*- coding: utf-8 -*-
"""El motivo de cada juez, junto a cada oración que juzgó.

    python -m grn_verificacion.motivos --carpeta C --jurado DIR [--jurado DIR]

Cada juez de Ouroboros deja, por oración, su voto en `anotaciones.csv` y su
motivo y el fragmento que cita en `veredictos.jsonl`. El paso `juez` solo
lleva a la red el veredicto y los votos. Este módulo junta lo demás en
`C/red_evidencias_motivos.tsv`, una fila por oración juzgada y juez:

    tf, blanco, id_par, pmid, id_item, juez, voto, direccion, signo, motivo,
    fragmento

`--jurado` es una carpeta de un juez (con los dos archivos) o una que las
contiene; se recorre entera. El juez se llama como su carpeta. Una oración se
reconoce por su texto y sus dos entidades, no por su `id_item`: así sirven
los veredictos de otra corrida (los que la red heredó) y los de las oraciones
repetidas, que se juzgan una sola vez. Si dos carpetas traen al mismo juez
para la misma oración, vale la primera.

No abre la base curada ni las hojas de las tandas. Imprime solo conteos.
"""
import argparse
import collections
import csv
import io
import json
import os

ANOTACIONES = "anotaciones.csv"
VEREDICTOS = "veredictos.jsonl"
SALIDA = "red_evidencias_motivos.tsv"
COLUMNAS = ("tf", "blanco", "id_par", "pmid", "id_item", "juez", "voto",
            "direccion", "signo", "motivo", "fragmento")


def _leer_csv(ruta, delimitador=","):
    with io.open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimitador))


def _clave(fila):
    return (fila.get("oracion") or "", fila.get("entidad_1") or "",
            fila.get("entidad_2") or "")


def _limpio(texto):
    return " ".join((texto or "").split())


def carpetas_de_jueces(raiz):
    """Las carpetas bajo `raiz` (o ella misma) con los dos archivos."""
    encontradas = []
    for carpeta, _subs, archivos in sorted(os.walk(raiz)):
        if ANOTACIONES in archivos and VEREDICTOS in archivos:
            encontradas.append(carpeta)
    return encontradas


def leer_juez(carpeta):
    """{(oración, entidad_1, entidad_2): {voto, direccion, signo, motivo,
    fragmento}} de la carpeta de un juez."""
    anotaciones = _leer_csv(os.path.join(carpeta, ANOTACIONES))
    clave_de = dict((a["id_item"], _clave(a)) for a in anotaciones)
    motivos = {}
    with io.open(os.path.join(carpeta, VEREDICTOS), encoding="utf-8") as f:
        for linea in f:
            if not linea.strip():
                continue
            v = json.loads(linea)
            clave = clave_de.get(v.get("id_item"))
            valor = v.get("valor") or {}
            if clave is not None:
                # La última línea de una oración es la que quedó.
                motivos[clave] = (_limpio(valor.get("motivo")),
                                  _limpio(valor.get("fragmento")))
    salida = {}
    for a in anotaciones:
        motivo, fragmento = motivos.get(_clave(a), ("", ""))
        salida.setdefault(_clave(a), {
            "voto": (a.get("relacion") or "").strip() or "abstiene",
            "direccion": (a.get("direccion") or "").strip(),
            "signo": (a.get("signo") or "").strip(),
            "motivo": motivo, "fragmento": fragmento})
    return salida


def reunir(carpetas):
    """{clave: OrderedDict(juez -> campos)} de varias carpetas de jueces."""
    por_clave = collections.defaultdict(collections.OrderedDict)
    for carpeta in carpetas:
        juez = os.path.basename(os.path.normpath(carpeta))
        for clave, campos in leer_juez(carpeta).items():
            por_clave[clave].setdefault(juez, campos)
    return por_clave


def filas_de(carpeta, por_clave):
    """Las filas de la salida para la carpeta del flujo `carpeta`."""
    hoja = dict((h["id_item"], _clave(h)) for h in _leer_csv(
        os.path.join(carpeta, "juez", "hoja.csv")))
    filas = []
    for ev in _leer_csv(os.path.join(carpeta, "red_evidencias_juez.tsv"),
                        "\t"):
        id_item = (ev.get("id_item") or "").strip()
        if not id_item or not (ev.get("veredicto_agente") or "").strip():
            continue
        for juez, campos in por_clave.get(hoja.get(id_item), {}).items():
            fila = {"tf": ev["tf"], "blanco": ev["blanco"],
                    "id_par": ev.get("id_par", ""), "pmid": ev.get("pmid", ""),
                    "id_item": id_item, "juez": juez}
            fila.update(campos)
            filas.append(fila)
    return filas


def ejecutar(carpeta, jurados, log=print):
    carpetas = []
    for raiz in jurados:
        carpetas.extend(carpetas_de_jueces(raiz))
    filas = filas_de(carpeta, reunir(carpetas))
    ruta = os.path.join(carpeta, SALIDA)
    with io.open(ruta + ".tmp", "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, COLUMNAS, delimiter="\t",
                                  lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(filas)
    os.replace(ruta + ".tmp", ruta)
    oraciones = set(f["id_item"] for f in filas)
    log("%d carpetas de jueces; %d oraciones con motivo; %d filas; con "
        "motivo escrito: %d. Jueces: %s." % (
            len(carpetas), len(oraciones), len(filas),
            sum(1 for f in filas if f["motivo"]),
            ", ".join(sorted(set(f["juez"] for f in filas)))))
    return len(filas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--carpeta", required=True, help="Carpeta del flujo, "
                    "con red_evidencias_juez.tsv y juez/hoja.csv.")
    ap.add_argument("--jurado", action="append", required=True,
                    help="Carpeta de un juez o que las contiene; se repite.")
    args = ap.parse_args(argv)
    ejecutar(args.carpeta, args.jurado)


if __name__ == "__main__":
    main()
