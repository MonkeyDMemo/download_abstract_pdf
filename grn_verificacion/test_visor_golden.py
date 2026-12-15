"""Pruebas del visor de la base curada, sobre datos SINTÉTICOS.

Los locus son de un rango que PAO1 no tiene (PA9001 y siguientes) y los PMIDs
están por encima de los que existen: nada viene de la base del laboratorio.

    fila  par            motivo     red        a_con_expansion  qué prueba
     1    9001 -> 9002   exigible   dirigido   si               recuperada, nivel alta
     2    9001 -> 9002   exigible   dirigido   si               misma relación: 2 filas
     3    9003 -> 9004   exigible   inverso    si               al revés
     4    9005 -> 9006   exigible   no         si               al alcance
     5    9007 -> 9008   exigible   no         no               fuera
     6    9009 -> 9009   exigible   no         no               autorregulación
     7    9010 -> 9011   exigible   dirigido   si               estrato BioBERT
     8    9012 -> 9013   homologia  no         no               otra capa

La red tiene además 9020 -> 9021 (alta) y 9022 -> 9023 (media), que la base
no registra, y 9002 -> 9001, que sí (al revés de la fila 1): no es nueva.
"""

import csv
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

from grn_verificacion import contraste as C
from grn_verificacion import reentrenar as R
from grn_verificacion import visor_golden as G

P1, P2 = "91000001", "91000002"


def _fila(n, a, b, motivo="exigible", red="no", alcance="no", origen="historica",
          signo="+", grupo="con_xml", red_signo="", juicio=""):
    return {"fila_origen": n, "motivo": motivo, "regulador": a, "blanco": b,
            "signo": signo, "origen": origen, "pmids": P1, "grupo": grupo,
            "autorregulacion": "si" if a == b else "no",
            "a_con_expansion": alcance, "a_sin_expansion": alcance,
            "b_con_expansion": "no", "b_sin_expansion": "no", "red": red,
            "red_signo": red_signo, "juicio_signo": juicio, "test": "",
            "red_test": ""}


FILAS = [
    _fila(1, "PA9001", "PA9002", red="dirigido", alcance="si",
          red_signo="activates", juicio="acuerdo"),
    _fila(2, "PA9001", "PA9002", red="dirigido", alcance="si", signo="-",
          red_signo="activates", juicio="contrario"),
    _fila(3, "PA9003", "PA9004", red="inverso", alcance="si"),
    _fila(4, "PA9005", "PA9006", alcance="si", grupo="solo_abstract"),
    _fila(5, "PA9007", "PA9008", grupo="fuera"),
    _fila(6, "PA9009", "PA9009"),
    _fila(7, "PA9010", "PA9011", red="dirigido", alcance="si",
          origen="biobert"),
    _fila(8, "PA9012", "PA9013", motivo="homologia"),
]
# (tf, blanco, signo, locus del tf, locus del blanco, nivel)
ARISTAS = [
    ("GenA", "genB", "activates", "PA9001", "PA9002", "alta"),
    ("GenB", "genA", "regulates", "PA9002", "PA9001", "sin_respaldo"),
    ("GenD", "genC", "represses", "PA9004", "PA9003", "media"),
    ("GenJ", "genK", "activates", "PA9010", "PA9011", "media"),
    ("GenX", "genY", "activates", "PA9020", "PA9021", "alta"),
    ("GenZ", "genW", "represses", "PA9022", "PA9023", "media"),
]


def _tsv(ruta, columnas, filas):
    with io.open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(columnas)
        for fila in filas:
            w.writerow([fila[c] for c in columnas])


class PruebasVisorGolden(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.conf = os.path.join(self.tmp, "confidencial")
        self.flujo = os.path.join(self.tmp, "corrida_prueba")
        os.makedirs(self.conf)
        os.makedirs(self.flujo)
        _tsv(os.path.join(self.conf, C.ARCHIVO_POR_FILA), C.COLUMNAS_POR_FILA,
             FILAS)
        red, evidencias, niveles = [], [], []
        with io.open(os.path.join(self.flujo, "pares.jsonl"), "w",
                     encoding="utf-8") as f:
            for i, (tf, bl, signo, la, lb, nivel) in enumerate(ARISTAS):
                red.append({"tf": tf, "blanco": bl, "signo": signo,
                            "pmids": P2})
                evidencias.append({"tf": tf, "blanco": bl,
                                   "id_par": "p%d" % i, "pmid": P2})
                niveles.append({"tf": tf, "blanco": bl, "nivel": nivel})
                f.write(json.dumps({"id_par": "p%d" % i, "tf_locus": [la],
                                    "target_locus": [lb]}) + "\n")
        _tsv(os.path.join(self.flujo, "red.tsv"),
             ("tf", "blanco", "signo", "pmids"), red)
        _tsv(os.path.join(self.flujo, "red_evidencias.tsv"),
             ("tf", "blanco", "id_par", "pmid"), evidencias)
        _tsv(os.path.join(self.flujo, "red_juez.tsv"),
             ("tf", "blanco", "nivel"), niveles)
        self.genes = os.path.join(self.tmp, "genes.tsv")
        _tsv(self.genes, ("locus_tag", "simbolo", "producto", "es_tf"),
             [{"locus_tag": "PA9001", "simbolo": "genA",
               "producto": "regulador inventado", "es_tf": "true"}])
        # La carpeta temporal puede caer dentro de una copia de git (el
        # directorio de trabajo de quien corre las pruebas): aquí no importa.
        parche = mock.patch.object(C, "exigir_confidencial_fuera",
                                   lambda ruta: None)
        parche.start()
        self.addCleanup(parche.stop)

    def _datos(self, niveles=("alta",)):
        lineas = []
        conteos = G.ejecutar(self.conf, self.flujo, self.genes, niveles,
                             lineas.append)
        with io.open(os.path.join(self.conf, G.ARCHIVO_VISOR),
                     encoding="utf-8") as f:
            pagina = f.read()
        return conteos, lineas, pagina

    def test_cuenta_por_fila_y_separa_el_estrato_biobert(self):
        conteos, _, _ = self._datos()
        self.assertEqual(conteos["filas"], 8)
        self.assertEqual(conteos["por_capa"]["exigible"], 7)
        self.assertEqual(conteos["por_capa"]["homologia"], 1)
        p = conteos["principal"]
        self.assertEqual(
            (p["filas"], p["recuperada"], p["al_reves"], p["al_alcance"],
             p["fuera"], p["autorregulacion"]), (6, 2, 1, 1, 1, 1))
        self.assertEqual(conteos["biobert"]["recuperada"], 1)

    def test_dos_filas_del_mismo_par_son_una_relacion(self):
        datos, _ = G.armar(FILAS, {}, {}, {})
        self.assertEqual(len(datos["golden"]), 7)
        primera = datos["golden"][0]
        self.assertEqual(primera[5], 2)          # filas
        self.assertEqual(primera[4], "+/-")      # los dos signos de la base

    def test_una_nueva_es_lo_que_la_base_no_registra_en_ninguna_direccion(self):
        conteos, _, _ = self._datos()
        # 9020 -> 9021 (alta) y 9022 -> 9023 (media); 9002 -> 9001 no: la
        # base tiene el par al revés.
        self.assertEqual(conteos["nuevas"]["alta"], 1)
        self.assertEqual(conteos["nuevas"]["media"], 1)
        self.assertEqual(conteos["nuevas"]["sin_respaldo"], 0)
        self.assertEqual(conteos["nuevas_dibujadas"], 1)
        conteos, _, _ = self._datos(("alta", "media"))
        self.assertEqual(conteos["nuevas_dibujadas"], 2)

    def test_la_recuperada_lleva_el_nivel_de_la_red(self):
        aristas, _ = C.aristas_en_locus(
            os.path.join(self.flujo, "red.tsv"),
            os.path.join(self.flujo, "red_evidencias.tsv"),
            os.path.join(self.flujo, "pares.jsonl"))
        niveles = G.leer_niveles(os.path.join(self.flujo, "red_juez.tsv"))
        datos, _ = G.armar(FILAS, aristas, niveles, {})
        por_estado = dict((datos["estados"][g[3]], g) for g in datos["golden"]
                          if g[6] == 0)
        self.assertEqual(datos["niveles"][por_estado["recuperada"][8]], "alta")
        # Al revés: el nivel es el de la arista contraria, que es la que hay.
        self.assertEqual(datos["niveles"][por_estado["al_reves"][8]], "media")
        self.assertEqual(por_estado["fuera"][8], -1)

    def test_los_nombres_salen_del_diccionario_y_no_de_la_base(self):
        _, _, pagina = self._datos()
        self.assertIn('["PA9001","genA","regulador inventado",1]', pagina)
        self.assertIn('["PA9002","","",0]', pagina)

    def test_a_la_terminal_solo_salen_conteos(self):
        _, lineas, _ = self._datos()
        texto = "\n".join(lineas)
        R.verificar_publicable(texto)
        for prohibido in ("PA9001", P1, P2, self.tmp, "genA"):
            self.assertNotIn(prohibido, texto)

    def test_el_visor_se_escribe_solo_en_la_carpeta_confidencial(self):
        self._datos()
        self.assertEqual(sorted(os.listdir(self.conf)),
                         sorted([C.ARCHIVO_POR_FILA, G.ARCHIVO_VISOR]))
        self.assertEqual(sorted(os.listdir(self.flujo)),
                         ["pares.jsonl", "red.tsv", "red_evidencias.tsv",
                          "red_juez.tsv"])

    def test_se_niega_dentro_del_repositorio(self):
        mock.patch.stopall()
        dentro = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "no_existe")
        with self.assertRaises(ValueError):
            G.ejecutar(dentro, self.flujo, self.genes)
        self.assertFalse(os.path.exists(dentro))

    def test_sin_el_contraste_o_sin_niveles_lo_dice(self):
        os.remove(os.path.join(self.flujo, "red_juez.tsv"))
        with self.assertRaises(ValueError) as e:
            G.ejecutar(self.conf, self.flujo, self.genes)
        self.assertIn("red_juez.tsv", str(e.exception))
        os.remove(os.path.join(self.conf, C.ARCHIVO_POR_FILA))
        with self.assertRaises(ValueError) as e:
            G.ejecutar(self.conf, self.flujo, self.genes)
        self.assertIn(C.ARCHIVO_POR_FILA, str(e.exception))

    def test_un_nivel_que_no_existe_se_rechaza(self):
        with self.assertRaises(ValueError):
            G.ejecutar(self.conf, self.flujo, self.genes, ("altisima",))

    def test_la_pagina_no_carga_nada_de_internet(self):
        _, _, pagina = self._datos()
        self.assertNotIn("<script src", pagina)
        self.assertNotIn("<link", pagina)
        self.assertNotIn("__DATOS__", pagina)


if __name__ == "__main__":
    unittest.main()
