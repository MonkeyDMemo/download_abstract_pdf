"""Pruebas de `grn_verificacion/precision_curador.py`, con datos inventados."""

import csv
import io
import os
import shutil
import sys
import tempfile
import unittest

_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _RAIZ)
sys.path.insert(0, os.path.join(_RAIZ, "etapa2"))

from grn_verificacion import precision_curador as P  # noqa: E402

LLAVE = [
    # id, efecto, citas, agregadas, lectores
    ("c-1", "activates", "x1", "", "gptoss120b|qwen235b"),
    ("c-2", "represses", "x1|x2", "x2", "qwen235b"),
    ("c-3", "regulates", "x4", "", "qwen235b"),
    ("c-4", "activates", "x5", "", "gptoss120b"),
    ("c-5", "activates", "x6", "", "gptoss120b"),
    ("c-6", "activates", "x7", "", "qwen235b"),
]


def anot(rel, dire="", signo=""):
    return {"relacion": rel, "direccion": dire, "signo": signo}


class PruebasCalcular(unittest.TestCase):

    def setUp(self):
        self.llave = dict(
            (i, {"id_item": i, "efecto": e, "oraciones": o,
                 "citas_agregadas": a, "lectores": l})
            for i, e, o, a, l in LLAVE)
        self.anotacion = {
            "c-1": anot("si", "1>2", "+"),
            "c-2": anot("si", "1>2", "+"),
            "c-3": anot("si", "1>2", "-"),
            "c-4": anot("si", "2>1", "+"),
            "c-5": anot("dudoso", "ninguna"),
            # c-6 sin anotar
        }

    def test_las_cifras(self):
        r = P.calcular(self.anotacion, self.llave)
        self.assertEqual((r["items"], r["anotados"], r["sin_anotar"]),
                         (6, 5, 1))
        self.assertEqual((r["precision_con_direccion"]["k"],
                          r["precision_con_direccion"]["n"]), (3, 5))
        self.assertEqual(dict(r["veredictos"]),
                         {"si": 4, "no": 0, "dudosas": 1, "invertidas": 1})
        # Signo sobre las 3 correctas: acierta c-1; c-2 dice represses y el
        # experto +; c-3 es regulates (abstención = error).
        self.assertEqual((r["signo"]["acierta"]["k"],
                          r["signo"]["acierta"]["n"]), (1, 3))
        self.assertEqual(r["signo"]["siempre_mas"]["k"], 2)
        g = r["por_grupo"]
        self.assertEqual((g["lectores=los_dos"]["k"],
                          g["lectores=los_dos"]["n"]), (1, 1))
        self.assertEqual((g["lectores=qwen235b"]["k"],
                          g["lectores=qwen235b"]["n"]), (2, 2))
        self.assertEqual((g["cita=completada_por_el_programa"]["k"],
                          g["cita=completada_por_el_programa"]["n"]), (1, 1))
        self.assertEqual(g["citas=varias"]["n"], 1)

    def test_con_el_jurado(self):
        jurado = {"c-1": "confirma", "c-2": "rechaza", "c-4": "confirma",
                  "c-5": "confirma"}
        r = P.calcular(self.anotacion, self.llave, jurado)["con_el_jurado"]
        self.assertEqual((r["precision"]["k"], r["precision"]["n"]), (1, 3))
        self.assertEqual((r["retencion"]["k"], r["retencion"]["n"]), (1, 3))
        self.assertEqual(r["sin_juicio"], 1)

    def test_una_anotacion_de_otra_hoja(self):
        self.anotacion["z-9"] = anot("si", "1>2")
        with self.assertRaises(ValueError):
            P.calcular(self.anotacion, self.llave)

    def test_las_lineas_no_dicen_ningun_item(self):
        r = P.calcular(self.anotacion, self.llave,
                       {"c-1": "confirma"})
        texto = "\n".join(P.lineas(r))
        for i, *_ in LLAVE:
            self.assertNotIn(i, texto)
        for linea in P.lineas(r):
            P.reentrenar.verificar_publicable(linea)


class PruebasArchivos(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def csv(self, nombre, columnas, filas):
        ruta = os.path.join(self.tmp, nombre)
        with io.open(ruta, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(columnas)
            w.writerows(filas)
        return ruta

    def test_main_de_punta_a_punta(self):
        llave = self.csv("llave.csv", ["id_item", "pmid", "efecto",
                                       "oraciones", "citas_agregadas",
                                       "lectores"],
                         [("c-1", "123", "activates", "x1", "", "qwen235b")])
        anotacion = self.csv("anot.csv", ["id_item", "oracion", "entidad_1",
                                          "entidad_2", "relacion",
                                          "direccion", "signo", "tipo",
                                          "negada", "especulativa",
                                          "comentario"],
                             [("c-1", "t", "a", "b", "si", "1>2", "+",
                               "directa", "no", "no", "")])
        jurado = self.csv("jur.csv", ["id_item", "relacion", "direccion"],
                          [("c-1", "si", "1>2")])
        salida = io.StringIO()
        antes, sys.stdout = sys.stdout, salida
        try:
            codigo = P.main(["--anotacion", anotacion, "--llave", llave,
                             "--jurado", jurado,
                             "--json", os.path.join(self.tmp, "r.json")])
        finally:
            sys.stdout = antes
        self.assertEqual(codigo, 0, salida.getvalue())
        self.assertIn("1/1 = 100.0 %", salida.getvalue())
        self.assertNotIn("123", salida.getvalue())

    def test_la_llave_sin_columnas(self):
        llave = self.csv("llave.csv", ["id_item"], [("c-1",)])
        with self.assertRaises(ValueError) as e:
            P.leer_llave(llave)
        self.assertIn("efecto", str(e.exception))


if __name__ == "__main__":
    unittest.main()
