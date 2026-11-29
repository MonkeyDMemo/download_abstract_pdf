"""El lector por artículo: bloques, forma de la respuesta, comprobación de
las citas y la corrida con su caché. Con un artículo inventado, el
diccionario sintético de `test_herramientas` y un lector falso: ni base real,
ni red, ni Strands.

    python -m unittest grn_ouroboros.test_curador
"""

import io
import json
import os
import unittest
from unittest import mock

from grn_bronce import db as bdb
from grn_ouroboros import curador
from grn_ouroboros.test_herramientas import Base

UNIDADES = [
    ("abstract", "", 0, "RegA controls efflux in this invented organism."),
    ("abstract", "", 1, "We studied the opeA gene."),
    ("xml", "results", 0, "Deletion of regA lowered the transcript."),
    ("xml", "results", 1, "The transcript measured was opeA."),
    ("xml", "results", 2, "The tag gene did not change."),
    ("xml", "discussion", 3, "A regulator named zzzQ may act on opeB."),
]


def _relacion(citas, regulador, blanco, efecto="activates", tipo="no_se"):
    return {"oraciones": list(citas), "regulador": regulador,
            "blanco": blanco, "efecto": efecto, "tipo": tipo}


class PruebasArticulo(unittest.TestCase):

    def setUp(self):
        self.oraciones = curador.articulo(UNIDADES)

    def test_el_identificador_lleva_la_fuente_y_el_numero(self):
        self.assertEqual([o.id for o in self.oraciones],
                         ["a0", "a1", "x0", "x1", "x2", "x3"])
        self.assertEqual(curador.identificador("pdf", "45"), "p45")

    def test_las_secciones_que_el_bronce_excluye_no_se_leen(self):
        unidades = UNIDADES + [("xml", "excluir", 4, "Strains and primers.")]
        self.assertEqual(curador.articulo(unidades), self.oraciones)
        todas = curador.articulo(unidades, fuera=())
        self.assertEqual(todas[-1].id, "x4")

    def test_una_fuente_desconocida_es_un_error(self):
        with self.assertRaises(ValueError):
            curador.identificador("ocr", 1)

    def test_lee_de_la_base_en_orden_de_lectura(self):
        con = bdb.conectar(":memory:")
        self.addCleanup(con.close)
        con.execute("""INSERT INTO documentos (pmid, titulo, anio,
                       extraido_en) VALUES ('7', 'T', '2020', ?)""",
                    (bdb.ahora(),))
        corrida = bdb.abrir_corrida(con, "1", "m", "1")
        for fuente, seccion, num, texto in reversed(UNIDADES):
            bdb.guardar_unidad(con, corrida, {
                "pmid": "7", "fuente_texto": fuente, "seccion": seccion,
                "num_oracion": num, "texto": texto, "offset_ini": 0,
                "offset_fin": len(texto)})
        self.assertEqual(curador.leer_articulo(con, corrida, "7"),
                         self.oraciones)
        self.assertEqual(curador.leer_articulo(con, corrida, "8"), [])

    def test_un_articulo_que_cabe_va_en_un_bloque(self):
        self.assertEqual(curador.bloques(self.oraciones), [self.oraciones])

    def test_los_bloques_no_parten_una_seccion_que_cabe(self):
        # El resumen cabe solo; «results» cabe solo; juntos no.
        tope = sum(curador._largo(o) for o in self.oraciones[2:5])
        partes = curador.bloques(self.oraciones, tope)
        self.assertEqual([[o.id for o in b] for b in partes],
                         [["a0", "a1"], ["x0", "x1", "x2"], ["x3"]])

    def test_una_seccion_que_no_cabe_se_parte_entre_oraciones(self):
        partes = curador.bloques(self.oraciones, 60)
        self.assertEqual([o for b in partes for o in b], self.oraciones,
                         "cada oración una vez y en orden")
        self.assertTrue(all(len(b) == 1 for b in partes))

    def test_el_texto_lleva_identificadores_y_encabezados(self):
        texto = curador.texto_bloque(self.oraciones)
        self.assertTrue(texto.startswith("## RESUMEN\n[a0] RegA controls"))
        self.assertIn("\n\n## results\n[x0] Deletion of regA", texto)
        self.assertIn("\n\n## discussion\n[x3] ", texto)
        self.assertEqual(texto.count("## "), 3)
        self.assertEqual(len(curador.huella_bloque(self.oraciones)), 16)


class PruebasRespuesta(unittest.TestCase):

    def test_el_esquema_es_json_y_pide_las_citas_primero(self):
        esquema = json.loads(json.dumps(curador.esquema()))
        item = esquema["properties"]["relaciones"]["items"]
        self.assertEqual(list(curador.esquema()["properties"]["relaciones"]
                              ["items"]["properties"])[0], "oraciones")
        self.assertEqual(item["properties"]["efecto"]["enum"],
                         ["activates", "represses", "regulates"])
        self.assertEqual(item["properties"]["tipo"]["enum"],
                         ["directa", "indirecta", "no_se"])

    def test_limpia_y_no_repite(self):
        r = _relacion(["[x0]", "x1"], " regA ", "opeA")
        igual = _relacion(["x1", "x0"], "regA", "opeA")
        salida = curador.validar_respuesta({"relaciones": [r, igual]})
        self.assertEqual(len(salida), 1)
        self.assertEqual(salida[0]["oraciones"], ["x0", "x1"])
        self.assertEqual(salida[0]["regulador"], "regA")

    def test_sin_relaciones_es_una_respuesta_valida(self):
        self.assertEqual(curador.validar_respuesta({"relaciones": []}), [])

    def test_rechaza_lo_que_no_tiene_la_forma(self):
        malas = [
            [],
            {"relaciones": [], "nota": "x"},
            {"relaciones": "ninguna"},
            {"relaciones": [_relacion([], "regA", "opeA")]},
            {"relaciones": [_relacion(["x0", "x0"], "regA", "opeA")]},
            {"relaciones": [_relacion(["x0", "x1", "x2", "x3"], "regA",
                                      "opeA")]},
            {"relaciones": [_relacion(["x0"], "", "opeA")]},
            {"relaciones": [_relacion(["x0"], "regA", "opeA",
                                      efecto="induces")]},
            {"relaciones": [_relacion(["x0"], "regA", "opeA", tipo="?")]},
            {"relaciones": [dict(_relacion(["x0"], "regA", "opeA"),
                                 motivo="porque sí")]},
        ]
        for mala in malas:
            with self.assertRaises(curador.RespuestaInvalida, msg=mala):
                curador.validar_respuesta(mala)


class PruebasVerificar(Base):

    def setUp(self):
        super(PruebasVerificar, self).setUp()
        self.bloque = curador.articulo(UNIDADES)

    def estado(self, *args, **kwargs):
        return curador.verificar(_relacion(*args, **kwargs), self.bloque,
                                 self.recursos)

    def test_una_relacion_repartida_en_dos_oraciones_es_valida(self):
        v = self.estado(["x0", "x1"], "regA", "opeA")
        self.assertEqual(v["estado"], "valida")
        self.assertEqual((v["locus_regulador"], v["locus_blanco"]),
                         ("PA0001", "PA0003"))

    def test_el_gen_y_su_proteina_son_el_mismo_nombre(self):
        self.assertEqual(self.estado(["a0", "a1"], "regA", "OPEA")["estado"],
                         "valida")

    def test_una_cita_que_no_esta_en_el_bloque(self):
        self.assertEqual(self.estado(["x9"], "regA", "opeA")["estado"],
                         "cita_inexistente")

    def test_un_nombre_que_no_esta_en_lo_citado(self):
        v = self.estado(["x0"], "regA", "opeA")
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")
        self.assertEqual(v["locus_blanco"], "")

    def test_el_nombre_tiene_que_ser_una_palabra_entera(self):
        # «tag» no es «tagged», y «opeA» no es «opeAB».
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA tagged the opeAB operon.")])
        v = curador.verificar(_relacion(["x0"], "regA", "tag"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")

    def test_un_nombre_que_el_diccionario_no_conoce(self):
        self.assertEqual(self.estado(["x3"], "zzzQ", "opeB")["estado"],
                         "sin_locus")

    def test_un_nombre_con_dos_locus_es_ambiguo(self):
        bloque = curador.articulo([("xml", "r", 0, "RegA represses dup.")])
        v = curador.verificar(_relacion(["x0"], "regA", "dup"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "ambigua")

    def test_el_guion_del_texto_y_el_del_modelo(self):
        bloque = curador.articulo([
            ("pdf", "r", 0, u"RegA activates the opeAB\u2013tag operon.")])
        v = curador.verificar(_relacion(["p0"], "RegA", u"opeAB\u2011tag"),
                              bloque, self.recursos)
        self.assertEqual((v["estado"], v["nodo_blanco"]),
                         ("valida", "opeAB-tag"))

    def test_el_promotor_del_blanco_es_el_blanco(self):
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA inhibits PopeA transcription in vivo.")])
        v = curador.verificar(_relacion(["x0"], "RegA", "opeA"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "valida")
        # La P solo vale para el blanco: el regulador va con su nombre.
        bloque = curador.articulo([
            ("xml", "r", 0, "The PregA fusion responds to opeA.")])
        v = curador.verificar(_relacion(["x0"], "regA", "opeA"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")

    def test_las_palabras_que_acompanan_al_nombre_no_son_el_nombre(self):
        for con, sin in (("opeAB operon", "opeAB"), ("the opeA gene", "opeA"),
                         ("opeA promoter region", "opeA"),
                         ("RegA protein", "RegA"), ("opeA genes", "opeA"),
                         ("regA regulon", "regA regulon"),
                         ("ope system", "ope system"), ("operon", "operon"),
                         ("opeA", "opeA")):
            self.assertEqual(curador.nucleo(con), sin, con)
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA activates the opeAB operon in vivo.")])
        v = curador.verificar(
            _relacion(["x0"], "RegA protein", "the opeAB operon"), bloque,
            self.recursos)
        self.assertEqual((v["estado"], v["nodo_blanco"], v["blanco"]),
                         ("valida", "opeAB", "the opeAB operon"))
        # El regulón de un gen no es el gen.
        v = curador.verificar(_relacion(["x0"], "RegA", "regA regulon"),
                              bloque, self.recursos)
        self.assertNotEqual(v["estado"], "valida")

    def test_completa_la_cita_con_la_oracion_de_junto(self):
        # x0 nombra a regA y x1 a opeA: el lector citó solo una.
        v = self.estado(["x1"], "regA", "opeA")
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")
        self.assertEqual(v["citas_agregadas"], [])
        v = curador.verificar(_relacion(["x1"], "regA", "opeA"), self.bloque,
                              self.recursos, completar=True)
        self.assertEqual((v["estado"], v["oraciones"], v["citas_agregadas"]),
                         ("valida", ["x0", "x1"], ["x0"]))
        # La siguiente también vale, y las citas quedan en orden.
        v = curador.verificar(_relacion(["x0"], "regA", "opeA"), self.bloque,
                              self.recursos, completar=True)
        self.assertEqual((v["estado"], v["oraciones"], v["citas_agregadas"]),
                         ("valida", ["x0", "x1"], ["x1"]))
        # Si ya estaba completa, no agrega nada.
        v = curador.verificar(_relacion(["x0", "x1"], "regA", "opeA"),
                              self.bloque, self.recursos, completar=True)
        self.assertEqual((v["oraciones"], v["citas_agregadas"]),
                         (["x0", "x1"], []))

    def test_completar_solo_mira_la_vecina_inmediata_del_mismo_texto(self):
        # A dos oraciones no alcanza: x3 nombra a opeB y x1 no es su vecina.
        v = curador.verificar(_relacion(["x1"], "regA", "opeB"), self.bloque,
                              self.recursos, completar=True)
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")
        # a1 (resumen) y x0 (cuerpo) van seguidas en el bloque, pero no son
        # vecinas: son de textos distintos.
        v = curador.verificar(_relacion(["a1"], "regA", "opeA"), self.bloque,
                              self.recursos, completar=True)
        self.assertEqual((v["estado"], v["oraciones"]),
                         ("valida", ["a0", "a1"]))
        bloque = curador.articulo([
            ("abstract", "", 0, "We studied the opeA gene."),
            ("xml", "r", 1, "RegA is a regulator.")])
        v = curador.verificar(_relacion(["a0"], "regA", "opeA"), bloque,
                              self.recursos, completar=True)
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")
        # Un hueco en la numeración tampoco es vecindad.
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA is a regulator."),
            ("xml", "r", 5, "It activates opeA.")])
        v = curador.verificar(_relacion(["x5"], "regA", "opeA"), bloque,
                              self.recursos, completar=True)
        self.assertEqual(v["estado"], "entidad_fuera_de_la_cita")

    def test_completar_no_pasa_de_tres_citas(self):
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA is a regulator."),
            ("xml", "r", 1, "It was deleted."),
            ("xml", "r", 2, "Growth was normal."),
            ("xml", "r", 3, "The transcript fell."),
            ("xml", "r", 4, "That transcript was opeA.")])
        v = curador.verificar(_relacion(["x1", "x2", "x3"], "regA", "opeA"),
                              bloque, self.recursos, completar=True)
        self.assertEqual((v["estado"], v["oraciones"], v["citas_agregadas"]),
                         ("entidad_fuera_de_la_cita", ["x1", "x2", "x3"], []))
        # Con dos citas cabe una más: entra el regulador y falta el blanco.
        v = curador.verificar(_relacion(["x1", "x3"], "regA", "opeA"), bloque,
                              self.recursos, completar=True)
        self.assertEqual((v["estado"], v["oraciones"], v["citas_agregadas"]),
                         ("entidad_fuera_de_la_cita", ["x0", "x1", "x3"],
                          ["x0"]))

    def test_un_blanco_que_es_un_operon_del_catalogo(self):
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA activates the OpeAB operon and opeXY.")])
        v = curador.verificar(_relacion(["x0"], "RegA", "OpeAB"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "valida")
        self.assertEqual((v["nodo_regulador"], v["nodo_blanco"],
                          v["locus_regulador"], v["locus_blanco"]),
                         ("regA", "opeAB", "PA0001", "PA0003|PA0004"))
        # Solo por tabla: un nombre que parece operón y no está, no se expande.
        v = curador.verificar(_relacion(["x0"], "RegA", "opeXY"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "sin_locus")

    def test_un_operon_no_es_un_regulador(self):
        bloque = curador.articulo([
            ("xml", "r", 0, "The opeAB system represses tag here.")])
        v = curador.verificar(_relacion(["x0"], "opeAB", "tag"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "regulador_operon")

    def test_el_mismo_gen_no_es_una_arista(self):
        bloque = curador.articulo([
            ("xml", "r", 0, "RegA binds the PA0001 promoter.")])
        v = curador.verificar(_relacion(["x0"], "RegA", "PA0001"), bloque,
                              self.recursos)
        self.assertEqual(v["estado"], "mismo_gen")

    def test_los_conteos_traen_todos_los_estados(self):
        c = curador.conteos([self.estado(["x0", "x1"], "regA", "opeA"),
                             self.estado(["x9"], "regA", "opeA")])
        self.assertEqual(list(c), list(curador.ESTADOS))
        self.assertEqual((c["valida"], c["cita_inexistente"], c["ambigua"]),
                         (1, 1, 0))


ENTRADAS = curador.armar_entradas(
    {"proveedor": "bedrock", "modelo": "qwen.inventado-v1:0",
     "region": "us-west-2"},
    {"temperature": 0.0, "max_tokens": 8192}, curador.huella_prompt("P"))


def _respuesta(relaciones, **extra):
    r = {"texto": json.dumps({"relaciones": relaciones}),
         "done_reason": "stop", "truncado": False,
         "uso": {"entrada": 1000, "salida": 100}}
    r.update(extra)
    return r


class LectorFalso(object):
    """Contesta lo mismo a todo y cuenta las llamadas."""

    def __init__(self, relaciones=None, respuesta=None):
        self.respuesta = respuesta or _respuesta(relaciones or [])
        self.mensajes = []

    def __call__(self, texto):
        self.mensajes.append(texto)
        return dict(self.respuesta)


class PruebasInterpretar(unittest.TestCase):

    def test_el_mensaje_lleva_la_parte_y_los_identificadores(self):
        m = curador.mensaje(curador.articulo(UNIDADES), 2, 3)
        self.assertIn("parte 2 de 3", m)
        self.assertIn("[x1] The transcript measured was opeA.", m)

    def test_la_llave_cambia_con_el_mensaje_y_con_las_entradas(self):
        otras = curador.armar_entradas(
            ENTRADAS["modelo"], ENTRADAS["decodificacion"],
            curador.huella_prompt("otro prompt"))
        llaves = {curador.llave_cache("m", ENTRADAS),
                  curador.llave_cache("m2", ENTRADAS),
                  curador.llave_cache("m", otras)}
        self.assertEqual(len(llaves), 3)
        self.assertEqual(curador.llave_cache("m", ENTRADAS),
                         curador.llave_cache("m", dict(ENTRADAS)))

    def test_una_respuesta_buena(self):
        r = _relacion(["x0", "x1"], "regA", "opeA")
        self.assertEqual(curador.interpretar(_respuesta([r])),
                         ("ok", curador.validar_respuesta({"relaciones": [r]}),
                          0))
        cercada = _respuesta([])
        cercada["texto"] = ("<think>veamos {</think>```json\n"
                            + json.dumps({"relaciones": [r]}) + "\n```")
        self.assertEqual(curador.interpretar(cercada)[0], "ok")
        self.assertEqual(len(curador.interpretar(cercada)[1]), 1)

    def test_lo_que_no_es_una_respuesta_no_trae_relaciones(self):
        r = _relacion(["x0"], "regA", "opeA")
        casos = [
            ("truncada", _respuesta([r], truncado=True)),
            ("contexto_excedido", _respuesta([r],
                                             motivo="contexto_excedido")),
            ("sin_json", dict(_respuesta([]), texto="No encontré nada.")),
            ("respuesta_invalida", dict(_respuesta([]),
                                        texto='{"relaciones": {"x": 1}}')),
            ("respuesta_invalida", dict(_respuesta([]),
                                        texto='{"otra": []}')),
        ]
        for estado, respuesta in casos:
            self.assertEqual(curador.interpretar(respuesta), (estado, [], 0),
                             estado)

    def test_una_relacion_mal_formada_no_tira_las_demas(self):
        buena = _relacion(["x0", "x1"], "regA", "opeA")
        malas = [_relacion(["x0", "x1", "x2", "x3"], "regA", "opeA"),
                 _relacion(["x0"], "regA", "opeA", tipo="auto"),
                 _relacion(["x0", "x0"], "regA", "opeA"),
                 {"x": 1}, "texto"]
        estado, relaciones, mal = curador.interpretar(
            _respuesta([buena] + malas))
        self.assertEqual((estado, len(relaciones), mal), ("ok", 1, 5))
        with self.assertRaises(curador.RespuestaInvalida):
            curador.validar_respuesta({"relaciones": [buena] + malas})

    def test_los_guiones_y_espacios_raros_se_normalizan(self):
        r = _relacion(["x0"], u"Reg\u2011A", u"opeAB\u2013tag\u00a0operon")
        limpia = curador.validar_respuesta({"relaciones": [r]})[0]
        self.assertEqual((limpia["regulador"], limpia["blanco"]),
                         ("Reg-A", "opeAB-tag operon"))

    def test_la_configuracion(self):
        self.assertEqual(curador.configuracion("lector")["temperature"], 0.0)
        c = curador.configuracion("lector_razonador", "medium")
        self.assertEqual(c["razonamiento"], "medium")
        self.assertEqual(curador.LECTOR_RAZONADOR["razonamiento"], "low")
        for argumentos in (("otra",), ("lector", "low"),
                           ("lector_razonador", "enorme")):
            with self.assertRaises(ValueError):
                curador.configuracion(*argumentos)


class PruebasEjecutar(Base):

    def setUp(self):
        super().setUp()
        self.salida = os.path.join(self.tmp, "curador")
        self.articulos = [("11", curador.articulo(UNIDADES)),
                          ("22", curador.articulo(UNIDADES[:2])),
                          ("33", [])]
        self.relaciones = [_relacion(["x0", "x1"], "regA", "opeA"),
                           _relacion(["x9"], "regA", "opeA"),
                           _relacion(["a1"], "zzzQ", "opeA")]

    def _correr(self, lector, **kw):
        return curador.ejecutar(self.articulos, self.salida, lector,
                                kw.pop("entradas", ENTRADAS), self.recursos,
                                **kw)

    def _leer(self, nombre):
        with io.open(os.path.join(self.salida, nombre),
                     encoding="utf-8") as f:
            return f.read()

    def test_escribe_las_tres_salidas(self):
        lector = LectorFalso(self.relaciones)
        r = self._correr(lector, precio=(1.0, 2.0))
        self.assertEqual(len(lector.mensajes), 2)
        self.assertEqual((r["articulos"], r["articulos_sin_texto"],
                          r["llamadas"], r["llamadas_nuevas"]), (3, 1, 2, 2))
        self.assertEqual(r["lecturas"]["ok"], 2)
        # El artículo 22 solo tiene el resumen: x0 y x1 no existen ahí.
        self.assertEqual(dict(r["relaciones_por_estado"]),
                         {"cita_inexistente": 3, "entidad_fuera_de_la_cita": 2,
                          "sin_locus": 0, "ambigua": 0, "regulador_operon": 0,
                          "mismo_gen": 0, "valida": 1})
        self.assertEqual(r["articulos_con_relacion_valida"], 1)
        self.assertEqual(r["pares_validos"], 1)
        self.assertAlmostEqual(r["costo"]["usd_total"],
                               2 * (1000 * 1.0 + 100 * 2.0) / 1e6)
        filas = self._leer(curador.RELACIONES).splitlines()
        self.assertEqual(filas[0].split("\t"), curador.COLUMNAS_RELACIONES)
        self.assertEqual(filas[1].split("\t"),
                         ["11", "1", "x0|x1", "regA", "opeA", "regA", "opeA",
                          "PA0001", "PA0003", "activates", "no_se", "valida",
                          ""])
        self.assertEqual(len(filas), 7)
        corrida = json.loads(self._leer(curador.CORRIDA))
        self.assertEqual(corrida["entradas"], json.loads(json.dumps(ENTRADAS)))
        self.assertEqual(corrida["resumen"]["relaciones"], 6)
        lecturas = [json.loads(x) for x in
                    self._leer(curador.LECTURAS).splitlines()]
        self.assertEqual([x["pmid"] for x in lecturas], ["11", "22"])
        self.assertEqual(lecturas[0]["n_oraciones"], 6)
        self.assertEqual(r["relaciones_mal_formadas"], 0)

    def test_completar_las_citas_no_vuelve_a_leer(self):
        relaciones = [_relacion(["x1"], "regA", "opeA")]
        r = self._correr(LectorFalso(relaciones))
        self.assertEqual((r["relaciones_por_estado"]["valida"],
                          r["validas_con_cita_completada"]), (0, 0))
        otro = LectorFalso([])
        r = self._correr(otro, completar=True)
        self.assertEqual(otro.mensajes, [])
        self.assertEqual((r["relaciones_por_estado"]["valida"],
                          r["validas_con_cita_completada"]), (1, 1))
        fila = self._leer(curador.RELACIONES).splitlines()[1].split("\t")
        self.assertEqual((fila[2], fila[-2], fila[-1]),
                         ("x0|x1", "valida", "x0"))

    def test_lo_guardado_se_vuelve_a_interpretar(self):
        """Lo que se guarda es el texto del modelo: si la regla de forma
        cambia, la misma lectura da otras relaciones sin otra llamada."""
        self._correr(LectorFalso(self.relaciones))
        lector = LectorFalso([])
        with mock.patch.object(curador, "MAX_CITAS", 1):
            r = self._correr(lector)
        self.assertEqual(lector.mensajes, [])
        # La de dos citas ya no tiene la forma; quedan dos por artículo.
        self.assertEqual((r["relaciones"], r["relaciones_mal_formadas"]),
                         (4, 2))

    def test_lo_ya_leido_no_se_vuelve_a_pedir(self):
        self._correr(LectorFalso(self.relaciones))
        antes = self._leer(curador.RELACIONES)
        otro = LectorFalso([])
        r = self._correr(otro)
        self.assertEqual(otro.mensajes, [])
        self.assertEqual(r["llamadas_nuevas"], 0)
        self.assertEqual(self._leer(curador.RELACIONES), antes)

    def test_un_renglon_cortado_se_vuelve_a_leer(self):
        self._correr(LectorFalso(self.relaciones))
        ruta = os.path.join(self.salida, curador.LECTURAS)
        with open(ruta, "rb") as f:
            contenido = f.read()
        with open(ruta, "wb") as f:
            f.write(contenido[:-40])
        lector = LectorFalso(self.relaciones)
        self._correr(lector)
        self.assertEqual(len(lector.mensajes), 1)
        self.assertEqual(len(curador.leer_lecturas(ruta)), 2)

    def test_otra_corrida_no_cabe_en_la_misma_carpeta(self):
        self._correr(LectorFalso([]))
        otras = curador.armar_entradas(
            ENTRADAS["modelo"], ENTRADAS["decodificacion"],
            curador.huella_prompt("otro prompt"))
        with self.assertRaises(curador.CarpetaOcupada):
            self._correr(LectorFalso([]), entradas=otras)

    def test_si_el_lector_falla_la_corrida_se_detiene_y_se_retoma(self):
        class Falla(LectorFalso):
            def __call__(self, texto):
                if len(self.mensajes) == 1:
                    raise RuntimeError("sin red")
                return super().__call__(texto)

        with self.assertRaises(RuntimeError):
            self._correr(Falla(self.relaciones))
        self.assertFalse(os.path.exists(
            os.path.join(self.salida, curador.CORRIDA)))
        lector = LectorFalso(self.relaciones)
        r = self._correr(lector)
        self.assertEqual(len(lector.mensajes), 1)
        self.assertEqual(r["llamadas_nuevas"], 1)

    def test_en_paralelo_sale_lo_mismo(self):
        self._correr(LectorFalso(self.relaciones))
        en_serie = self._leer(curador.RELACIONES)
        self.salida = os.path.join(self.tmp, "curador_paralelo")
        self._correr(LectorFalso(self.relaciones), paralelo=4)
        self.assertEqual(self._leer(curador.RELACIONES), en_serie)

    def test_una_lectura_que_no_sirve_se_cuenta(self):
        r = self._correr(LectorFalso(respuesta=_respuesta(
            self.relaciones, truncado=True)))
        self.assertEqual(r["lecturas"]["truncada"], 2)
        self.assertEqual(r["relaciones"], 0)

    def test_un_articulo_largo_va_en_varias_llamadas(self):
        lector = LectorFalso([])
        r = self._correr(lector, max_caracteres=120)
        self.assertGreater(r["llamadas"], 2)
        self.assertEqual(len(lector.mensajes), r["llamadas"])
        self.assertTrue(any("parte 2 de" in m for m in lector.mensajes))

    def test_la_salida_no_cae_en_la_carpeta_del_experto(self):
        self.salida = os.path.join(self.tmp, "salidas", "revision", "x")
        with self.assertRaises(ValueError):
            self._correr(LectorFalso([]))


def _fila(pmid, citas, regulador, blanco, estado="valida", efecto="activates"):
    return {"pmid": pmid, "oraciones": citas, "regulador": regulador,
            "blanco": blanco, "nodo_regulador": regulador.split()[0],
            "nodo_blanco": blanco.split()[0], "efecto": efecto,
            "tipo": "no_se", "estado": estado}


class PruebasMuestra(unittest.TestCase):

    def setUp(self):
        self.lecturas = {
            "uno": [_fila("11", "x0|x1", "regA", "opeA"),
                    _fila("11", "a0", "RegA", "opeA"),
                    _fila("11", "x9", "regA", "opeA", estado="cita_inexistente"),
                    _fila("22", "a1", "regA", "opeB")],
            "dos": [_fila("11", "x1|x0", "RegA", "opeA", efecto="regulates"),
                    _fila("33", "a0", "regA", "tag")],
        }

    def test_las_distintas_una_vez_y_con_sus_lectores(self):
        todas = curador.muestra(self.lecturas, 99, 1)
        self.assertEqual(len(todas), 4)
        doble = [r for r in todas if len(r["lectores"]) == 2]
        self.assertEqual(len(doble), 1)
        # La misma relación aunque cambie el orden de las citas y la
        # mayúscula; las etiquetas son las del primer lector en orden.
        self.assertEqual((doble[0]["oraciones"], doble[0]["lectores"],
                          doble[0]["efecto"]),
                         ("x1|x0", ["dos", "uno"], "regulates"))
        self.assertTrue(all(r["estado"] == "valida" for r in todas))

    def test_fuera_de_una_red(self):
        def con_locus(fila, reg, blanco):
            return dict(fila, locus_regulador=reg, locus_blanco=blanco)
        lecturas = {"uno": [
            con_locus(_fila("11", "x0", "regA", "opeA"), "PA0001", "PA0003"),
            con_locus(_fila("11", "x1", "regA", "opeB"), "PA0001",
                      "PA0004|PA0005"),
            con_locus(_fila("22", "x0", "opeA", "regA"), "PA0003", "PA0001"),
            con_locus(_fila("33", "x0", "regA", "tag"), "PA0001", "PA0002")]}
        self.assertEqual(len(curador.muestra(lecturas, 99, 1)), 4)
        # Fuera la que está en la red, y la del operón con un gen en ella; la
        # flecha contraria sí entra: es otra relación.
        quedan = curador.muestra(lecturas, 99, 1, {("PA0001", "PA0003"),
                                                   ("PA0001", "PA0005")})
        self.assertEqual(sorted(r["pmid"] for r in quedan), ["22", "33"])
        self.assertEqual(curador.pares_de(lecturas["uno"][1]),
                         {("PA0001", "PA0004"), ("PA0001", "PA0005")})

    def test_los_ids_con_otro_prefijo_y_otro_inicio(self):
        oraciones = curador.articulo(UNIDADES)
        relaciones = [dict(_fila("11", "x0", "regA", "opeA"), lectores=["a"])]
        items, _c, llave = curador.items_del_jurado(
            relaciones, lambda pmid: oraciones,
            lambda pmid, fuente, num: {"anterior": "", "siguiente": ""},
            prefijo="m", inicio=3001)
        self.assertEqual((items[0]["id_item"], llave[0]["id_item"]),
                         ("m-3001", "m-3001"))

    def test_lee_los_pares_de_una_red(self):
        import tempfile
        ruta = os.path.join(tempfile.mkdtemp(), "red.tsv")
        with io.open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write("tf\tblanco\tsigno\nPA0001\tPA0003\tactivates\n"
                    "PA0001\tPA0003\trepresses\nPA0002\tPA0527.1\tx\n")
        self.assertEqual(curador.leer_pares_de_red(ruta),
                         {("PA0001", "PA0003"), ("PA0002", "PA0527.1")})
        with io.open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write("a\tb\n")
        with self.assertRaises(ValueError):
            curador.leer_pares_de_red(ruta)

    def test_el_sorteo_es_fijo_y_no_depende_del_orden(self):
        a = curador.muestra(self.lecturas, 2, 7)
        al_reves = dict((k, list(reversed(v)))
                        for k, v in self.lecturas.items())
        b = curador.muestra(al_reves, 2, 7)
        llave = lambda r: (r["pmid"], sorted(r["oraciones"].split("|")),
                           r["nodo_blanco"])
        self.assertEqual(len(a), 2)
        self.assertEqual([llave(r) for r in a], [llave(r) for r in b])
        otra = [curador.muestra(self.lecturas, 2, s) for s in range(12)]
        self.assertGreater(len(set(str([llave(r) for r in m])
                                   for m in otra)), 1)

    def test_los_items_del_jurado(self):
        oraciones = curador.articulo(UNIDADES)
        pedidas = []

        def vecinas_de(pmid, fuente, num):
            pedidas.append((pmid, fuente, num))
            return {"anterior": "ANTES %s%d" % (fuente[0], num),
                    "siguiente": None if num == 1 else "DESPUES"}

        relaciones = [dict(_fila("11", "x1|x0", "the regA gene",
                                 "opeA operon"), lectores=["uno", "dos"])]
        items, contexto, llave = curador.items_del_jurado(
            relaciones, lambda pmid: oraciones, vecinas_de)
        self.assertEqual(items, [{
            "id_item": "cur-0001",
            "oracion": "Deletion of regA lowered the transcript. The "
                       "transcript measured was opeA.",
            "entidad_1": "regA", "entidad_2": "opeA"}])
        # La anterior a la primera citada y la siguiente a la última.
        self.assertEqual(pedidas, [("11", "xml", 0), ("11", "xml", 1)])
        self.assertEqual(contexto, [{"id_item": "cur-0001",
                                     "anterior": "ANTES x0", "siguiente": ""}])
        self.assertEqual((llave[0]["id_item"], llave[0]["lectores"],
                          llave[0]["oraciones"], llave[0]["pmid"]),
                         ("cur-0001", "uno|dos", "x1|x0", "11"))
        self.assertEqual(sorted(llave[0]), sorted(
            curador.COLUMNAS_LLAVE_MUESTRA))


if __name__ == "__main__":
    unittest.main()
