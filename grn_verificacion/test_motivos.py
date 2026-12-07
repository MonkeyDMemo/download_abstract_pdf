# -*- coding: utf-8 -*-
import csv
import io
import json
import os
import shutil
import tempfile
import unittest

from grn_verificacion import motivos


def _csv(ruta, columnas, filas, delimitador=","):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with io.open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, columnas, delimiter=delimitador,
                           lineterminator="\n")
        w.writeheader()
        w.writerows(filas)


class PruebasMotivos(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="motivos_")
        self.addCleanup(shutil.rmtree, self.d, ignore_errors=True)
        hoja = ["id_item", "oracion", "entidad_1", "entidad_2", "relacion",
                "direccion", "signo"]
        # La hoja de la red: dos oraciones juzgadas y una sin juzgar.
        _csv(os.path.join(self.d, "c", "juez", "hoja.csv"), hoja, [
            {"id_item": "e-1", "oracion": "A activa a B.", "entidad_1": "A",
             "entidad_2": "B"},
            {"id_item": "e-2", "oracion": "A y C.", "entidad_1": "A",
             "entidad_2": "C"},
            {"id_item": "e-3", "oracion": "D y E.", "entidad_1": "D",
             "entidad_2": "E"}])
        _csv(os.path.join(self.d, "c", "red_evidencias_juez.tsv"),
             ["tf", "blanco", "id_par", "pmid", "id_item",
              "veredicto_agente"], [
            {"tf": "A", "blanco": "B", "id_par": "p1", "pmid": "1",
             "id_item": "e-1", "veredicto_agente": "confirma"},
            {"tf": "A", "blanco": "C", "id_par": "p2", "pmid": "1",
             "id_item": "e-2", "veredicto_agente": "rechaza"},
            {"tf": "D", "blanco": "E", "id_par": "p3", "pmid": "2",
             "id_item": "e-3", "veredicto_agente": ""}], "\t")
        # El juez corrió otra hoja, con otros ids: la oración de e-1 dos
        # veces (una sola llamada) y la de e-2.
        j = os.path.join(self.d, "jurado", "juez_uno")
        _csv(os.path.join(j, "anotaciones.csv"), hoja, [
            {"id_item": "x-1", "oracion": "A activa a B.", "entidad_1": "A",
             "entidad_2": "B", "relacion": "si", "direccion": "1>2",
             "signo": "+"},
            {"id_item": "x-2", "oracion": "A activa a B.", "entidad_1": "A",
             "entidad_2": "B", "relacion": "si", "direccion": "1>2",
             "signo": "+"},
            {"id_item": "x-3", "oracion": "A y C.", "entidad_1": "A",
             "entidad_2": "C", "relacion": "no", "direccion": "ninguna",
             "signo": ""}])
        with io.open(os.path.join(j, "veredictos.jsonl"), "w",
                     encoding="utf-8") as f:
            f.write(json.dumps({"id_item": "x-2", "valor": {
                "motivo": "dice\tque A\nactiva a B", "fragmento": "activa"}})
                + "\n")
            f.write(json.dumps({"id_item": "x-3", "valor": {
                "motivo": "solo los nombra", "fragmento": ""}}) + "\n")

    def _filas(self):
        with io.open(os.path.join(self.d, "c", motivos.SALIDA),
                     encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f, delimiter="\t"))

    def test_une_por_texto_y_entidades_no_por_id(self):
        n = motivos.ejecutar(os.path.join(self.d, "c"),
                             [os.path.join(self.d, "jurado")],
                             log=lambda _m: None)
        filas = self._filas()
        self.assertEqual(n, 2)
        self.assertEqual([f["id_item"] for f in filas], ["e-1", "e-2"])
        self.assertEqual(filas[0]["juez"], "juez_uno")
        self.assertEqual(filas[0]["voto"], "si")
        self.assertEqual(filas[0]["signo"], "+")
        # El motivo de la oración repetida sirve para las dos, y va en una
        # sola línea.
        self.assertEqual(filas[0]["motivo"], "dice que A activa a B")
        self.assertEqual(filas[0]["fragmento"], "activa")
        self.assertEqual(filas[1]["voto"], "no")

    def test_la_oracion_sin_juicio_no_sale(self):
        motivos.ejecutar(os.path.join(self.d, "c"),
                         [os.path.join(self.d, "jurado")],
                         log=lambda _m: None)
        self.assertNotIn("e-3", [f["id_item"] for f in self._filas()])

    def test_si_dos_carpetas_traen_al_mismo_juez_vale_la_primera(self):
        otra = os.path.join(self.d, "otro", "juez_uno")
        shutil.copytree(os.path.join(self.d, "jurado", "juez_uno"), otra)
        with io.open(os.path.join(otra, "veredictos.jsonl"), "w",
                     encoding="utf-8") as f:
            f.write(json.dumps({"id_item": "x-1", "valor": {
                "motivo": "otro motivo", "fragmento": ""}}) + "\n")
        motivos.ejecutar(os.path.join(self.d, "c"),
                         [os.path.join(self.d, "jurado"),
                          os.path.join(self.d, "otro")], log=lambda _m: None)
        self.assertEqual(self._filas()[0]["motivo"], "dice que A activa a B")


if __name__ == "__main__":
    unittest.main()
