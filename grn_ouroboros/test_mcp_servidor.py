"""Pruebas de `grn_ouroboros/mcp_servidor.py`, con archivos inventados y sin
llamar a Bedrock."""

import asyncio
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _RAIZ)

from grn_ouroboros import herramientas, mcp_servidor as M, subagentes  # noqa

SI = {"fragmento": "LasR activates rhlR", "motivo": "afirma",
      "relacion": "si", "direccion": "1>2", "signo": "+", "tipo": "no_se",
      "negada": "no", "especulativa": "no", "comentario": ""}
NO = dict(SI, relacion="no", direccion="ninguna", signo="", tipo="")


class Pruebas(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.recursos = herramientas.Recursos()

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.red = os.path.join(self.tmp, "red.tsv")
        with io.open(self.red, "w", encoding="utf-8") as f:
            f.write("\t".join(M.COLUMNAS_RED) + "\n")
            f.write("LasR\trhlR\t+\tmedia\t3\t2\t1|2\tLasR activates rhlR.\n")
            f.write("LasR\tlasI\t+\talta\t9\t5\t3|4\tLasR induces lasI.\n")
            f.write("RsmA\tlasR\t-\tsin_respaldo\t1\t1\t5\tx\n")
        self.ev = os.path.join(self.tmp, "ev.tsv")
        with io.open(self.ev, "w", encoding="utf-8") as f:
            f.write("tf\tblanco\tpmid\toracion\n"
                    "LasR\trhlR\t10\tLasR activates rhlR.\n"
                    "lasR\trhlR\t11\tlasR controls rhlR.\n")

    def servicio(self, jurado=None, gasto=None):
        return M.Servicio(self.recursos, self.red, self.ev, jurado, gasto)

    def test_buscar_locus(self):
        r = self.servicio().buscar_locus("lasR")
        self.assertEqual(r["coincidencias"][0]["locus_tag"], "PA1430")
        with self.assertRaises(ValueError):
            self.servicio().buscar_locus("x" * 200)

    def test_relaciones_de_ordenadas_por_nivel(self):
        r = self.servicio().relaciones_de("lasR")
        self.assertEqual(r["locus"], "PA1430")
        self.assertEqual(r["total"], 3)
        self.assertEqual([x["nivel"] for x in r["relaciones"]],
                         ["alta", "media", "sin_respaldo"])
        self.assertEqual(r["relaciones"][2]["como"], "blanco")

    def test_evidencia_del_par(self):
        r = self.servicio().evidencia_del_par("LasR", "rhlR")
        self.assertEqual(r["total"], 2)
        self.assertEqual(r["oraciones"][0]["pmid"], "10")

    def test_el_juez_apagado(self):
        with self.assertRaises(ValueError):
            self.servicio().juzgar_oracion("LasR activates rhlR.", "LasR",
                                           "rhlR")

    def test_el_juez_vota_uno_de_tres(self):
        respuestas = {"nombres": {}, "lector": NO, "lector_b": SI,
                      "direccion": {"direccion": "1>2", "signo": "+"},
                      "coordinador": NO,
                      "evidencia": {"oraciones": []}}

        def falso(nombre):
            return lambda m: {"texto": json.dumps(respuestas[nombre]),
                              "uso": {"entrada": 100, "salida": 10}}

        gasto = subagentes.Gasto(1.0)
        jurado = subagentes.Jurado(
            dict((n, falso(n)) for n in subagentes.SUBAGENTES_V2),
            dict((n, "s") for n in subagentes.SUBAGENTES_V2), self.recursos,
            gasto, subagentes.Cache(os.path.join(self.tmp, "c.jsonl")),
            version=2)
        r = self.servicio(jurado, gasto).juzgar_oracion(
            "LasR activates rhlR.", "LasR", "rhlR")
        self.assertEqual(r["veredicto"]["relacion"], "si")
        self.assertEqual(r["jueces"]["lector_b"]["relacion"], "si")
        self.assertGreater(r["costo_usd"], 0)

    def test_el_servidor_lista_sus_herramientas(self):
        try:
            import mcp  # noqa: F401
        except ImportError:
            self.skipTest("sin mcp")
        servidor = M.crear_servidor(self.servicio())
        nombres = sorted(t.name for t in asyncio.run(servidor.list_tools()))
        self.assertEqual(nombres, ["buscar_locus", "evidencia_del_par",
                                   "relaciones_de"])


if __name__ == "__main__":
    unittest.main()
