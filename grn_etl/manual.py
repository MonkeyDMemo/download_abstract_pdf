# -*- coding: utf-8 -*-
"""Los PDF bajados a mano (biblioteca de la UNAM, la página de PMC).

    .venv-pdf/Scripts/python -m grn_pdf.cli convertir --entrada CARPETA \\
        --salida CARPETA_TXT
    python -m grn_etl.manual registrar --carpeta CARPETA --txt CARPETA_TXT \\
        --corpus NOMBRE [--fuente "manual"]

Los PDF pueden llamarse como sea: cada uno se reconoce por su texto. Se
compara contra el título de los artículos del corpus que todavía no tienen
texto completo (`openalex.es_el_articulo`), y entra solo si coincide con
**uno** de ellos. Se copia a `<datos>/fulltext/pdf/<pmid>.pdf` y se anota en
`descargas` con su fuente. Un PDF que no coincide con ninguno, o con más de
uno, no se toca. Respalda la base antes de usarlo.

Imprime solo conteos.
"""
import argparse
import collections
import json
import os
import shutil

from . import db
from .openalex import es_el_articulo, sin_texto_completo


def emparejar(textos, titulos):
    """{archivo: pmid} de los que coinciden con un solo título, y los
    conteos. `textos` es {archivo: texto}; `titulos`, {pmid: título}."""
    pares, cuenta, usados = {}, collections.Counter(), set()
    for archivo in sorted(textos):
        candidatos = [p for p, t in titulos.items()
                      if es_el_articulo(t, textos[archivo])]
        if len(candidatos) == 1 and candidatos[0] not in usados:
            pares[archivo] = candidatos[0]
            usados.add(candidatos[0])
            cuenta["reconocidos"] += 1
        elif len(candidatos) > 1:
            cuenta["ambiguos"] += 1
        elif candidatos:
            cuenta["repetidos"] += 1
        else:
            cuenta["sin_coincidir"] += 1
    return pares, cuenta


def registrar(con, corpus, carpeta, carpeta_txt, carpeta_pdf, fuente):
    pendientes = sin_texto_completo(con, corpus)
    titulos = dict((p, (db.obtener_documento(con, p) or {}).get("titulo")
                    or "") for p in pendientes)
    textos = {}
    for nombre in os.listdir(carpeta):
        if not nombre.lower().endswith(".pdf"):
            continue
        ruta_txt = os.path.join(carpeta_txt, nombre[:-4] + ".txt")
        if os.path.isfile(ruta_txt):
            with open(ruta_txt, encoding="utf-8", errors="replace") as f:
                textos[nombre] = f.read()
    pares, cuenta = emparejar(textos, titulos)
    cuenta["pdf_en_la_carpeta"] = sum(
        1 for n in os.listdir(carpeta) if n.lower().endswith(".pdf"))
    cuenta["sin_convertir"] = cuenta["pdf_en_la_carpeta"] - len(textos)
    os.makedirs(carpeta_pdf, exist_ok=True)
    for archivo, pmid in sorted(pares.items()):
        origen = os.path.join(carpeta, archivo)
        destino = os.path.join(carpeta_pdf, pmid + ".pdf")
        shutil.copyfile(origen, destino)
        db.registrar_descarga(con, pmid, "pdf", "ok", fuente=fuente,
                              ruta=destino, tam=os.path.getsize(origen),
                              nota="bajado a mano; reconocido por el título")
        cuenta["registrados"] += 1
    cuenta["pendientes_antes"] = len(pendientes)
    return dict(cuenta)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    re_ = sub.add_parser("registrar")
    re_.add_argument("--carpeta", required=True)
    re_.add_argument("--txt", required=True)
    re_.add_argument("--corpus", required=True)
    re_.add_argument("--fuente", default="manual")
    re_.add_argument("--datos", default=None)
    args = ap.parse_args(argv)
    datos = args.datos or os.environ.get("GRN_DATOS", "datos")
    con = db.conectar(os.path.join(datos, "grn.db"))
    print(json.dumps(registrar(con, args.corpus, args.carpeta, args.txt,
                               os.path.join(datos, "fulltext", "pdf"),
                               args.fuente), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
