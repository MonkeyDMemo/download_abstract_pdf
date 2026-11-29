"""python -m grn_ouroboros.separar_subagentes HOJA CARPETA CONTEXTO|-

Las anotaciones de cada juez del jurado de subagentes por separado (lector,
lector_b, coordinador), desde veredictos.jsonl, para votarlas con
`grn_verificacion.cli jurado`. Sin llamar a ningún modelo."""
import json, os, sys
sys.path.insert(0, os.getcwd())
from grn_ouroboros import anotar, calibracion, contexto
hoja, carpeta, ruta_ctx = sys.argv[1:4]
items = calibracion.leer_hoja(hoja)
if ruta_ctx != "-":
    anotar._con_contexto(items, contexto.para_hoja(items, ruta_ctx))
por_id = {}
for l in open(os.path.join(carpeta, "veredictos.jsonl"), encoding="utf-8"):
    r = json.loads(l); por_id[r["id_item"]] = r["valor"]
for juez in ("lector", "lector_b", "coordinador"):
    res = {}
    for it in items:
        t = [p for p in por_id[it["id_item"]]["trayectoria"] if p["subagente"] == juez]
        obj = t[0]["respuesta"] if t else None
        res[it["id_item"]] = anotar.juzgar(it, {"texto": json.dumps(obj) if isinstance(obj, dict) else ""})
    os.makedirs(os.path.join(carpeta, "jueces", juez), exist_ok=True)
    anotar.escribir_anotaciones(os.path.join(carpeta, "jueces", juez, "anotaciones.csv"), items, res)
    print(juez, sum(1 for v in res.values() if not v["abstencion"]), "válidas")
