"""Pruebas de `grn_ouroboros/subagentes.py`, con llamadores falsos."""

import io
import json
import os
import shutil
import sys
import tempfile
import threading
import unittest

_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _RAIZ)

from grn_ouroboros import anotar, gasto, subagentes as S  # noqa: E402

FINAL = {"fragmento": "lasR activates rhlA", "motivo": "afirma",
         "relacion": "si", "direccion": "1>2", "signo": "+",
         "tipo": "no_se", "negada": "no", "especulativa": "no",
         "comentario": ""}


class Recursos(object):
    class diccionario(object):
        @staticmethod
        def buscar(nombre):
            tabla = {"lasR": "PA1430", "rhlA": "PA3479"}
            if nombre in tabla:
                return [{"locus_tag": tabla[nombre], "simbolo": nombre,
                         "producto": "x", "de_refseq": True}]
            return []
    operones_por_locus = {}


def falso(respuestas, registro, nombre):
    def llamar(mensaje):
        registro.append((nombre, mensaje))
        return {"texto": json.dumps(respuestas[nombre]),
                "uso": {"entrada": 1000, "salida": 100}}
    return llamar


class PruebasJurado(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.sistemas = dict((n, "sistema de " + n) for n in S.SUBAGENTES)
        self.registro = []
        self.respuestas = {
            "nombres": {"entidad_1": {"es": "gen", "locus": "PA1430"},
                        "entidad_2": {"es": "gen", "locus": "PA3479"}},
            "lector": FINAL, "direccion": {"direccion": "1>2", "signo": "+"},
            "coordinador": FINAL,
            "evidencia": {"oraciones": [{"n": 1, "juicio": "coincide"}]}}
        tsv = os.path.join(self.tmp, "ev.tsv")
        with io.open(tsv, "w", encoding="utf-8") as f:
            f.write("tf\tblanco\tpmid\toracion\n"
                    "lasR\trhlA\t111\tLasR induces rhlA.\n"
                    "lasR\trhlA\t222\tthe same item\n")
        self.evidencia = S.Evidencia(tsv, Recursos())
        self.item = {"id_item": "m-0001",
                     "oracion": "lasR activates rhlA in PAO1.",
                     "entidad_1": "lasR", "entidad_2": "rhlA"}

    def jurado(self, tope=1.0, evidencia=True):
        llamadores = dict((n, falso(self.respuestas, self.registro, n))
                          for n in S.SUBAGENTES)
        self.gasto = S.Gasto(tope)
        return S.Jurado(llamadores, self.sistemas, Recursos(), self.gasto,
                        S.Cache(os.path.join(self.tmp, "c.jsonl")),
                        evidencia=self.evidencia if evidencia else None,
                        pmid_de={"m-0001": "222"})

    def test_los_cinco_pasos_y_el_veredicto(self):
        r = self.jurado()(self.item)
        v = anotar.juzgar(self.item, r)
        self.assertFalse(v["abstencion"])
        self.assertEqual(v["valores"]["relacion"], "si")
        self.assertEqual([n for n, _m in self.registro],
                         ["nombres", "lector", "direccion", "coordinador",
                          "evidencia"])
        respaldo = r["trayectoria"][-1]["respaldo"]
        self.assertEqual(respaldo["oraciones"], 1)  # sin la del mismo pmid
        self.assertEqual(respaldo["conteo"], {"coincide": 1})
        self.assertNotIn("the same item", self.registro[-1][1])
        self.assertGreater(self.gasto.resumen()["usd"], 0)

    def test_la_evidencia_no_llega_al_coordinador(self):
        self.jurado()(self.item)
        coord = dict(self.registro)["coordinador"]
        self.assertNotIn("LasR induces rhlA", coord)

    def test_sin_relacion_no_hay_direccion_ni_evidencia(self):
        no = dict(FINAL, relacion="no", direccion="ninguna", signo="",
                  tipo="")
        self.respuestas["lector"] = no
        self.respuestas["coordinador"] = no
        r = self.jurado()(self.item)
        self.assertEqual([n for n, _m in self.registro],
                         ["nombres", "lector", "coordinador"])
        self.assertEqual(r["trayectoria"][-1]["respaldo"]["estado"],
                         "sin_relacion")

    def test_la_cache_no_vuelve_a_pagar(self):
        self.jurado()(self.item)
        antes = len(self.registro)
        j = self.jurado()
        j(self.item)
        self.assertEqual(len(self.registro), antes)
        self.assertEqual(self.gasto.resumen()["usd"], 0)
        self.assertEqual(
            self.gasto.resumen()["por_subagente"]["lector"]["de_cache"], 1)

    def test_cambiar_un_prompt_solo_repite_ese_y_los_que_siguen(self):
        self.jurado()(self.item)
        self.sistemas["coordinador"] = "otro sistema"
        del self.registro[:]
        self.jurado()(self.item)
        self.assertEqual([n for n, _m in self.registro], ["coordinador"])

    def test_el_tope(self):
        with self.assertRaises(gasto.TopeAlcanzado):
            self.jurado(tope=0.0001)(self.item)

    def test_respuesta_invalida_de_un_subagente(self):
        self.respuestas["nombres"] = "no es un objeto"
        r = self.jurado(evidencia=False)(self.item)
        self.assertFalse(r["trayectoria"][0]["valido"])
        self.assertIn("no dio una respuesta válida",
                      dict(self.registro)["lector"])

    def test_los_sistemas_reales_y_las_entradas(self):
        sis = S.sistemas()
        self.assertEqual(list(sis), list(S.SUBAGENTES))
        self.assertTrue(sis["coordinador"].startswith(
            "# Anotador de relaciones"))
        e = S.entradas(sis, "us-west-2", {}, False)
        for clave in anotar.CLAVES_ENTRADAS:
            self.assertIn(clave, e)
        for m, _c, _v, _a in S.SUBAGENTES.values():
            self.assertNotIn("claude", m)
            self.assertIsNotNone(gasto.precio(m))

    def test_la_version_2_lee_dos_lectores(self):
        self.respuestas["lector_b"] = FINAL
        llamadores = dict((n, falso(self.respuestas, self.registro, n))
                          for n in S.SUBAGENTES_V2)
        sistemas = dict((n, "sistema de " + n) for n in S.SUBAGENTES_V2)
        j = S.Jurado(llamadores, sistemas, Recursos(), S.Gasto(1.0),
                     S.Cache(os.path.join(self.tmp, "c2.jsonl")), version=2)
        j(self.item)
        self.assertEqual([n for n, _m in self.registro],
                         ["nombres", "lector", "lector_b", "direccion",
                          "coordinador"])
        self.assertIn("segundo lector", dict(self.registro)["coordinador"])
        self.assertEqual(list(S.sistemas(version=2)), list(S.SUBAGENTES_V2))
        with self.assertRaises(ValueError):
            S.de_version(9)

    def test_respaldos(self):
        r = self.jurado()(self.item)
        c = S.respaldos({"m-0001": {"trayectoria": r["trayectoria"]}})
        self.assertEqual(c["estados"], {"juzgada": 1})
        self.assertEqual(c["juzgadas"]["alguna_coincide"], 1)


class PruebasSeparar(unittest.TestCase):

    def test_un_item_repetido_toma_el_veredicto_del_primero(self):
        from grn_ouroboros import rubrica
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp, True)
        hoja = os.path.join(tmp, "hoja.csv")
        with io.open(hoja, "w", encoding="utf-8-sig", newline="") as f:
            f.write(",".join(rubrica.COLUMNAS_HOJA) + "\n")
            for i in ("m-0001", "m-0002"):
                f.write(i + ",lasR activates rhlA.,lasR,rhlA,,,,,,,\n")
        tray = [{"subagente": j, "respuesta": FINAL}
                for j in ("lector", "lector_b", "coordinador")]
        with io.open(os.path.join(tmp, anotar.VEREDICTOS), "w",
                     encoding="utf-8") as f:
            f.write(json.dumps({"id_item": "m-0001", "llave": "x",
                                "valor": {"trayectoria": tray}}) + "\n")
        validas = S.separar(hoja, tmp)
        self.assertEqual(dict(validas),
                         {"lector": 2, "lector_b": 2, "coordinador": 2})


class PruebasGasto(unittest.TestCase):

    def test_entre_hilos(self):
        g = S.Gasto(10)

        def uno():
            for _ in range(100):
                g.reservar(0.01)
                g.liberar(0.01, "lector", {"entrada": 1, "salida": 1}, 0.001)

        hilos = [threading.Thread(target=uno) for _ in range(4)]
        for h in hilos:
            h.start()
        for h in hilos:
            h.join()
        r = g.resumen()
        self.assertAlmostEqual(r["usd"], 0.4)
        self.assertEqual(r["por_subagente"]["lector"]["llamadas"], 400)


if __name__ == "__main__":
    unittest.main()
