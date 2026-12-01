# -*- coding: utf-8 -*-
"""Pruebas de grn_etl/manual.py (solo el emparejamiento, sin base)."""
import unittest

from grn_etl import manual

RELLENO = " palabra" * 800  # es_el_articulo pide 5,000 caracteres


class PruebasEmparejar(unittest.TestCase):

    def test_reconoce_por_el_titulo(self):
        titulos = {"111": "LasR controls rhlR expression in biofilms",
                   "222": "Iron starvation induces pyoverdine synthesis"}
        textos = {"a.pdf": "LasR controls rhlR expression in biofilms."
                  + RELLENO,
                  "b.pdf": "Something unrelated entirely." + RELLENO}
        pares, cuenta = manual.emparejar(textos, titulos)
        self.assertEqual(pares, {"a.pdf": "111"})
        self.assertEqual(cuenta["reconocidos"], 1)
        self.assertEqual(cuenta["sin_coincidir"], 1)

    def test_el_mismo_articulo_dos_veces(self):
        titulos = {"111": "LasR controls rhlR expression in biofilms"}
        texto = "LasR controls rhlR expression in biofilms." + RELLENO
        pares, cuenta = manual.emparejar({"a.pdf": texto, "b.pdf": texto},
                                         titulos)
        self.assertEqual(list(pares.values()), ["111"])
        self.assertEqual(cuenta["repetidos"], 1)


if __name__ == "__main__":
    unittest.main()
