"""CLI de Ouroboros v0, el único módulo del paquete que imprime.

    python -m grn_ouroboros.cli humo [--host URL]
    python -m grn_ouroboros.cli anotar --hoja H --salida D
        --config {principal,con_think} [--semilla S] [--num-ctx N]
        [--kv-cache {f16,q8_0,q4_0}]
        [--herramientas {ninguna,buscar_locus,todas}]
        [--llave L --corrida-bronce N [--db DB]] [--prompt RUTA] [--host URL]
    python -m grn_ouroboros.cli anotar --hoja H --salida D --config principal
        --proveedor bedrock [--modelo ID] [--region R] [--perfil-aws P]
        [--paralelo N] [--contexto C] [--tope-usd X] [--precios E,S]
    python -m grn_ouroboros.cli anotar --hoja H --salida D --config razonador
        --proveedor bedrock --modelo openai.gpt-oss-120b-1:0
        [--razonamiento {low,medium,high}] [...lo mismo]
    python -m grn_ouroboros.cli contexto --hoja H --llave L
        --corrida-bronce N [--db DB] --salida C.csv
    python -m grn_ouroboros.cli calibracion --anotacion A
    python -m grn_ouroboros.cli evals --salida D [--contexto C]

Corre en el servidor, con el Python de `.venv-ouroboros`; los pasos, en el
orden en que se corren, están en `docs/ouroboros-v0.md`. Parsea, llama y
formatea: la lógica vive en los módulos.

- `humo`: la versión de Ollama, el digest y la cuantización del modelo, si es
  el pre-registrado y si con think = false la respuesta llega sin
  razonamiento.
- `anotar`: anota una hoja de la rúbrica. Antes llama a `motor.exigir`: un
  digest o una cuantización distintos detienen la corrida con código 1, sin
  anotar nada. Con `--proveedor bedrock` no se toca Ollama: el juez es un
  Qwen o un gpt-oss de Bedrock que pasa el candado de
  `agente.validar_modelo_bedrock`, sin herramientas; un Qwen con la
  configuración principal y gpt-oss con `razonador`. `--paralelo N` anota N
  ítems a la vez con las mismas salidas que en serie, `--contexto` agrega a
  cada ítem sus dos oraciones vecinas (`contexto.py`) y `--tope-usd` detiene
  la corrida antes de pasar de ese gasto (`gasto.py`).
- `contexto`: escribe las vecinas de cada ítem de una hoja, desde la llave
  del sorteo y la base, para `anotar --contexto`.
- `calibracion`: el acuerdo de una anotación con la llave de la calibración,
  por campo y por ítem.
- `evals`: Strands Evals sobre una corrida ya hecha, sin volver a llamar al
  modelo.

Lo que imprime son conteos, versiones y huellas, nunca una oración ni el
veredicto de un ítem: la tanda 2 es ciega para toda sesión de Claude hasta
evaluarla, y la terminal es lo que esas sesiones ven. La excepción es
`calibracion`, que da los desacuerdos por ítem, porque sus ítems son
sintéticos y públicos.

`--salida` nunca cae dentro de salidas/revision, la carpeta del experto: las
salidas de Ouroboros van a salidas/ouroboros/ (`anotar.validar_salida`).

Códigos de salida: 0 bien; 1 el modelo no es el pre-registrado, Ollama no
contesta o la corrida se detuvo (con Bedrock, también un error que sobrevivió
a los reintentos o el tope de gasto); 2 argumentos o entradas que no sirven;
3 interrumpida (lo hecho queda en la caché, y volver a correr lo retoma).
"""

import argparse
import csv
import hashlib
import io
import json
import os
import sys

_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _RAIZ not in sys.path:
    sys.path.insert(0, _RAIZ)

from grn_bronce import alias  # noqa: E402
from grn_bronce import db as bdb  # noqa: E402
from grn_comun import procedencia, rutas  # noqa: E402
from grn_ouroboros import (agente, anotar, calibracion, contexto,  # noqa: E402
                           curador, evals, gasto, herramientas, motor,
                           rubrica, subagentes)

BIEN, FALLA, ENTRADA, INTERRUMPIDA = 0, 1, 2, 3

# Se declara con --kv-cache; si no, vale la del entorno, que es la que lee
# Ollama al arrancar cuando se lanza desde la misma terminal.
VARIABLE_KV = "OLLAMA_KV_CACHE_TYPE"

SIN_STRANDS = ("Strands no está instalado: corre con el Python de "
               ".venv-ouroboros (docs/ouroboros-v0.md).")


def log(mensaje):
    # Con flush: en el servidor la corrida va con nohup a un archivo, y sin él
    # el avance llegaría en bloques, al final.
    print(mensaje, flush=True)


def consola_tolerante():
    """La consola de Windows imprime cp1252: lo que no cabe se reemplaza en
    vez de tumbar la corrida."""
    for flujo_salida in (sys.stdout, sys.stderr):
        if hasattr(flujo_salida, "reconfigure"):
            flujo_salida.reconfigure(errors="replace")


def _porcentaje(k, n):
    return "%d/%d (%.0f %%)" % (k, n, 100.0 * k / n) if n else "%d/%d" % (k, n)


def _mostrar_modelo(d):
    log("Ollama %s en %s" % (d["ollama"], d["host"]))
    log("modelo %s: digest %s, cuantización %s, %s %s"
        % (d["modelo"], d["digest"][:12], d["cuantizacion"] or "(ninguna)",
           d["familia"], d["parametros"]))
    log("capacidades: %s" % (", ".join(d["capacidades"]) or "(ninguna)"))


# ---------------------------------------------------------------- humo

def cmd_humo(args):
    try:
        r = motor.humo(args.host)
    except motor.ErrorMotor as e:
        log("ERROR: %s" % e)
        return FALLA
    _mostrar_modelo(r["descripcion"])
    for problema in r["problemas"]:
        log("NO ES EL PRE-REGISTRADO: %s" % problema)
    if not r["problemas"]:
        log("Es el pre-registrado (digest %s, %s)."
            % (motor.DIGEST_PREFIJO, motor.CUANTIZACION))
    estado = ("sin razonamiento" if r["sin_razonamiento"] else
              "TRAE RAZONAMIENTO (%d caracteres)"
              % r["caracteres_de_razonamiento"])
    log("think = false: %s (done_reason %s, %s tokens, %.1f s)"
        % (estado, r["done_reason"], r["tokens"], r["segundos"]))
    return BIEN if not r["problemas"] and r["sin_razonamiento"] else FALLA


# -------------------------------------------------------------- anotar

def _recursos(args, items):
    """Los recursos de las herramientas pedidas, o None. Con `todas`,
    `contexto` necesita la llave del sorteo, la base y la corrida del bronce,
    y se comprueba antes de correr que sean los de esta hoja."""
    if args.herramientas == "ninguna":
        return None
    if args.herramientas == "buscar_locus":
        return herramientas.Recursos()
    faltan = [nombre for nombre, valor in (("--llave", args.llave),
                                           ("--corrida-bronce",
                                            args.corrida_bronce))
              if valor is None]
    if faltan:
        raise ValueError("Con --herramientas todas, contexto necesita %s."
                         % " y ".join(faltan))
    recursos = herramientas.Recursos(
        ruta_llave=args.llave, ruta_db=args.db or rutas.ruta("grn.db"),
        corrida_bronce=args.corrida_bronce)
    recursos.verificar_contexto(items)
    return recursos


def _mostrar_conteos(resumen):
    c = resumen["conteos"]
    motivos = ", ".join("%s %d" % par
                        for par in c["abstenciones_por_motivo"].items())
    log("Listo: %d ítems, %d válidos y %d abstenciones%s."
        % (c["items"], c["validas"], c["abstenciones"],
           " (%s)" % motivos if motivos else ""))
    log("fragmentos que no están literales: %d; con avisos de la rúbrica: %d"
        % (c["fragmentos_invalidos"], c["con_avisos"]))
    if c["llamadas_a_herramientas"]:
        log("llamadas a herramientas: %d" % c["llamadas_a_herramientas"])
    log("nuevos: %d, de la caché: %d; %.1f s del modelo en total, %.1f s en "
        "esta corrida" % (resumen["nuevas"], resumen["reutilizadas"],
                          c["segundos_totales"],
                          resumen["segundos_esta_corrida"]))


def _mostrar_bedrock(d, perfil_aws):
    log("Bedrock en %s: modelo %s, perfil de AWS %s"
        % (d["region"], d["modelo"], perfil_aws or "(el del entorno)"))


def _opciones_del_proveedor(args):
    """(modelo, región) de Bedrock, o (None, None) con Ollama; ValueError
    con la opción que no va con el proveedor pedido."""
    if args.proveedor == "ollama":
        sobran = [nombre for nombre, valor in (("--modelo", args.modelo),
                                               ("--region", args.region),
                                               ("--perfil-aws",
                                                args.perfil_aws),
                                               ("--tope-usd", args.tope_usd),
                                               ("--precios", args.precios))
                  if valor is not None]
        if sobran:
            raise ValueError("%s son de --proveedor bedrock; con ollama el "
                             "modelo es el pre-registrado (%s)."
                             % (", ".join(sobran), motor.MODELO))
        motor.validar_host(args.host)
        return None, None
    sobran = [nombre for nombre, valor in (("--semilla", args.semilla),
                                           ("--num-ctx", args.num_ctx))
              if valor is not None]
    if sobran:
        raise ValueError("%s no van con bedrock: Converse no los recibe."
                         % ", ".join(sobran))
    modelo = agente.validar_modelo_bedrock(
        agente.MODELO_BEDROCK if args.modelo is None else args.modelo)
    region = agente.validar_region(
        agente.REGION_BEDROCK if args.region is None else args.region)
    return modelo, region


def _contexto(args, items):
    """{id_item: vecinas} de `--contexto`, o None. Con `--herramientas
    todas` no va: ahí el contexto lo pide el modelo con su herramienta."""
    if args.contexto is None:
        return None
    if args.herramientas == "todas":
        raise ValueError("--contexto no va con --herramientas todas, que ya "
                         "tiene la herramienta contexto.")
    return contexto.para_hoja(items, args.contexto)


def _gasto(args, modelo):
    """(precio, tope) de Bedrock: el precio por millón (de la tabla de
    `gasto.py` o de --precios) y el `gasto.Tope` de --tope-usd, o None."""
    if args.proveedor != "bedrock":
        return None, None
    precio = gasto.precio(modelo, args.precios)
    if args.tope_usd is None:
        return precio, None
    if precio is None:
        raise ValueError("No hay precio de lista para %s en gasto.py: para "
                         "el tope, dalo con --precios ENTRADA,SALIDA (USD "
                         "por millón de tokens)." % modelo)
    return precio, gasto.Tope(args.tope_usd, precio)


def _mostrar_costo(resumen, tope):
    costo = resumen.get("costo")
    if costo:
        log("costo: US$%.4f esta corrida, US$%.4f la hoja entera (US$%s y "
            "US$%s por millón de tokens de entrada y de salida)"
            % (costo["usd_esta_corrida"], costo["usd_total"],
               costo["precio_usd_por_millon"][0],
               costo["precio_usd_por_millon"][1]))
    if tope is not None:
        log("tope de gasto: US$%.4f de US$%.2f en %d llamadas"
            % (tope.gastado, tope.usd, tope.llamadas))


def cmd_anotar(args):
    herr = args.herramientas
    bedrock = args.proveedor == "bedrock"
    try:
        anotar.validar_salida(args.salida)
        # Con bedrock no se toca Ollama: ni el host ni el digest.
        modelo, region = _opciones_del_proveedor(args)
        agente.validar_paralelo(args.paralelo, args.proveedor)
        items = calibracion.leer_hoja(args.hoja)
        config = agente.configuracion(args.config, semilla=args.semilla,
                                      num_ctx=args.num_ctx,
                                      kv_cache=args.kv_cache,
                                      razonamiento=args.razonamiento)
        agente.validar_bedrock(config, herr, args.proveedor)
        if bedrock:
            agente.validar_modelo_y_config(modelo, config)
        prompt = agente.leer_prompt(args.prompt)
        recursos = _recursos(args, items)
        vecinas = _contexto(args, items)
        precio, tope = _gasto(args, modelo)
    except (ValueError, OSError, bdb.ErrorBase, motor.ErrorMotor) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    if bedrock:
        descripcion = agente.describir_bedrock(modelo, region)
        _mostrar_bedrock(descripcion, args.perfil_aws)
    else:
        try:
            descripcion = motor.exigir(motor.describir(args.host))
        except motor.ErrorMotor as e:
            log("ERROR: %s" % e)
            return FALLA
        _mostrar_modelo(descripcion)
    try:
        if bedrock:
            anotador = agente.crear_anotador(
                config, prompt, herramientas=herr, recursos=recursos,
                modelo=modelo, proveedor="bedrock", region=region,
                perfil_aws=args.perfil_aws)
        else:
            anotador = agente.crear_anotador(config, prompt, host=args.host,
                                             herramientas=herr,
                                             recursos=recursos)
    except ImportError:
        log("ERROR: %s" % SIN_STRANDS)
        return ENTRADA
    except ValueError as e:
        # Un perfil de AWS que no existe o sin credenciales.
        log("ERROR: %s" % e)
        return ENTRADA
    con_contexto = vecinas is not None
    decodificacion = agente.decodificacion(config, herr, args.proveedor)
    entradas = anotar.armar_entradas(
        descripcion, decodificacion,
        agente.huella_prompt(prompt, herr, con_contexto), herr,
        recursos.huellas(herr) if recursos else {})
    configuracion = dict(config, herramientas=herr,
                         prompt=os.path.basename(args.prompt))
    if con_contexto:
        # Las vecinas de cada ítem entran a su llave; el archivo, a las
        # entradas, para que otra carpeta de contexto no se mezcle.
        entradas["contexto"] = {"plantilla": "vecinas",
                                "archivo": procedencia.huella(args.contexto)}
        configuracion["contexto"] = os.path.basename(args.contexto)
    paquetes = anotar.PAQUETES
    if bedrock:
        # Lo que se mandó, no lo que la configuración de Ollama decía: la
        # semilla, num_ctx y la caché KV no llegan a Converse.
        configuracion = dict(decodificacion, herramientas=herr,
                             prompt=os.path.basename(args.prompt),
                             proveedor="bedrock", model_id=modelo,
                             region=region, paralelo=args.paralelo)
        if con_contexto:
            configuracion["contexto"] = os.path.basename(args.contexto)
        if tope is not None:
            configuracion["tope_usd"] = tope.usd
        paquetes = anotar.PAQUETES + agente.PAQUETES_BEDROCK
        modo = ("razonamiento %s" % config["razonamiento"]
                if config.get("razonamiento") else "sin think")
        log("Anotando %d ítems con Bedrock: %s (%s, T %s, max_tokens %d, "
            "formato en el prompt), herramientas: %s, %d a la vez%s."
            % (len(items), config["nombre"], modo, config["temperature"],
               decodificacion["max_tokens"], herr, args.paralelo,
               ", con contexto" if con_contexto else ""))
        if precio is not None:
            texto_sistema = agente.sistema(prompt, herr)

            def medir(item):
                return len(texto_sistema) + len(agente.mensaje(item))

            medibles = [dict(it, contexto=vecinas[it["id_item"]])
                        if con_contexto else it for it in items]
            log("costo máximo si nada saliera de la caché: US$%.2f"
                % gasto.cota_de_la_corrida(medibles, medir,
                                           decodificacion["max_tokens"],
                                           precio))
            if tope is not None:
                anotador = gasto.con_tope(anotador, tope, medir,
                                          decodificacion["max_tokens"])
    else:
        log("Anotando %d ítems: %s (%s, T %s, semilla %d, num_ctx %d, "
            "num_predict %d, caché KV %s), herramientas: %s%s."
            % (len(items), config["nombre"],
               "con think" if config["think"] else "sin think",
               config["temperature"], config["seed"], config["num_ctx"],
               config["num_predict"], config["kv_cache"], herr,
               ", con contexto" if con_contexto else ""))
    try:
        r = anotar.ejecutar(
            args.hoja, args.salida, anotador, entradas,
            configuracion=configuracion, descripcion=descripcion, log=log,
            paralelo=args.paralelo, paquetes=paquetes, contexto=vecinas,
            precio=precio)
    except anotar.CarpetaOcupada as e:
        log("ERROR: %s" % e)
        return ENTRADA
    except KeyboardInterrupt:
        log("Interrumpida. Lo hecho queda en %s, y volver a correr lo retoma."
            % anotar.VEREDICTOS)
        return INTERRUMPIDA
    except gasto.TopeAlcanzado as e:
        log("ALTO: %s Lo hecho queda en %s, y volver a correr con un tope "
            "mayor lo retoma sin pagarlo otra vez." % (e, anotar.VEREDICTOS))
        _mostrar_costo({}, tope)
        return FALLA
    except Exception as e:
        # Solo el tipo: el mensaje de una excepción del cliente o de Strands
        # puede traer el texto de la petición, que lleva la oración.
        log("ERROR: la corrida se detuvo (%s). Lo hecho queda en %s, y volver "
            "a correr lo retoma." % (type(e).__name__, anotar.VEREDICTOS))
        return FALLA
    _mostrar_conteos(r["resumen"])
    _mostrar_costo(r["resumen"], tope)
    return BIEN


# ------------------------------------------------- jurado de subagentes

def cmd_jurado_subagentes(args):
    """El jurado de subagentes (`docs/jurado-subagentes.md`) sobre una hoja.
    Imprime solo conteos y gasto."""
    try:
        anotar.validar_salida(args.salida)
        agente.validar_paralelo(args.paralelo, "bedrock")
        region = agente.validar_region(args.region)
        items = calibracion.leer_hoja(args.hoja)
        vecinas = (contexto.para_hoja(items, args.contexto)
                   if args.contexto else None)
        subs = subagentes.de_version(args.version)
        sistemas = subagentes.sistemas(version=args.version)
        recursos = herramientas.Recursos(
            ruta_alias=alias.RUTA if args.alias_adicionales else None)
        evidencia = pmids = None
        if args.evidencia:
            if not args.llave_pmid:
                raise ValueError("--evidencia necesita --llave-pmid, para no "
                                 "contar el artículo del ítem.")
            evidencia = subagentes.Evidencia(args.evidencia, recursos)
            pmids = subagentes.leer_pmids(args.llave_pmid)
        tope = subagentes.Gasto(args.tope_usd)
    except (ValueError, OSError) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    os.makedirs(args.salida, exist_ok=True)
    cache = subagentes.Cache(os.path.join(args.salida,
                                          subagentes.SUBLLAMADAS))
    try:
        llamadores = subagentes.crear_llamadores(region, args.perfil_aws,
                                                 sistemas, args.version)
    except ImportError:
        log("ERROR: %s" % SIN_STRANDS)
        return ENTRADA
    except ValueError as e:
        log("ERROR: %s" % e)
        return ENTRADA
    jurado = subagentes.Jurado(llamadores, sistemas, recursos, tope, cache,
                               evidencia=evidencia, pmid_de=pmids,
                               version=args.version)
    entradas = subagentes.entradas(
        sistemas, region, recursos.huellas("buscar_locus"),
        evidencia is not None,
        procedencia.huella(args.evidencia) if evidencia else None,
        procedencia.huella(args.contexto) if args.contexto else None,
        version=args.version)
    configuracion = {"metodo": "jurado-subagentes-v%d" % args.version,
                     "subagentes": dict(
                         (n, {"modelo": m, "config": c})
                         for n, (m, c, _v, _a) in subs.items()),
                     "evidencia": bool(evidencia), "tope_usd": tope.usd,
                     "paralelo": args.paralelo}
    log("Jurado de subagentes sobre %d ítems, %d a la vez, tope US$%.2f, "
        "evidencia %s; %d subllamadas en la caché."
        % (len(items), args.paralelo, tope.usd,
           "sí" if evidencia else "no", len(cache)))
    codigo = BIEN
    try:
        r = anotar.ejecutar(
            args.hoja, args.salida, jurado, entradas,
            configuracion=configuracion,
            descripcion={"proveedor": "bedrock", "region": region,
                         "modelos": sorted(set(
                             m for m, _c, _v, _a in subs.values()))},
            log=log, paralelo=args.paralelo,
            paquetes=anotar.PAQUETES + agente.PAQUETES_BEDROCK,
            contexto=vecinas)
    except anotar.CarpetaOcupada as e:
        log("ERROR: %s" % e)
        return ENTRADA
    except KeyboardInterrupt:
        log("Interrumpida; volver a correr lo retoma.")
        codigo, r = INTERRUMPIDA, None
    except gasto.TopeAlcanzado as e:
        log("ALTO: %s Volver a correr con un tope mayor lo retoma sin pagar "
            "lo hecho." % e)
        codigo, r = FALLA, None
    except Exception as e:
        log("ERROR: la corrida se detuvo (%s); volver a correr lo retoma."
            % type(e).__name__)
        codigo, r = FALLA, None
    resumen = tope.resumen()
    if r is not None:
        resumen["respaldo_corpus"] = subagentes.respaldos(r["resultados"])
        _mostrar_conteos(r["resumen"])
    with io.open(os.path.join(args.salida, subagentes.GASTO), "w",
                 encoding="utf-8") as f:
        json.dump(resumen, f, ensure_ascii=False, indent=1)
    for n, d in resumen["por_subagente"].items():
        if n not in subs:
            continue
        log("  %s: %d llamadas, %d de la caché, US$%.4f"
            % (n, d["llamadas"], d["de_cache"], d["usd"]))
    log("Gasto de esta corrida: US$%.4f de US$%.2f." % (resumen["usd"],
                                                        tope.usd))
    if r is not None and evidencia is not None:
        log("Respaldo en el corpus: %s" % json.dumps(
            resumen["respaldo_corpus"], ensure_ascii=False))
    return codigo


def cmd_separar_subagentes(args):
    try:
        validas = subagentes.separar(args.hoja, args.carpeta, args.contexto)
    except (ValueError, OSError) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    for juez, n in validas.items():
        log("%s: %d anotaciones válidas" % (juez, n))
    return BIEN


# --------------------------------------------------------------- curar

def _pmids_de(ruta):
    """Los PMID de un archivo: uno por renglón (o la primera columna de un
    TSV o un CSV), sin repetir y en su orden. Los renglones vacíos, los que
    empiezan con # y un encabezado `pmid` no cuentan."""
    salida, vistos = [], set()
    with io.open(ruta, encoding="utf-8-sig") as f:
        for linea in f:
            valor = linea.replace(",", "\t").split("\t")[0].strip()
            if (not valor or valor.startswith("#") or valor.lower() == "pmid"
                    or valor in vistos):
                continue
            if not valor.isdigit():
                raise ValueError("%s: un PMID es un número."
                                 % os.path.basename(ruta))
            vistos.add(valor)
            salida.append(valor)
    return salida


def _articulos_a_leer(args):
    """([(pmid, oraciones)], cuántos PMID pedidos no están en la corrida).

    Sin `--pmids`, todos los artículos de la corrida del bronce. Con
    `--limite N`, los N primeros de un orden fijo que sale del PMID y de la
    semilla: la misma muestra cada vez, y la de N está dentro de la de N+1.
    """
    if args.limite is not None and args.limite < 1:
        raise ValueError("--limite es un entero positivo.")
    con = bdb.conectar_lectura(args.db or rutas.ruta("grn.db"))
    try:
        en_corrida = bdb.pmids_con_texto(con, args.corrida_bronce)
        if not en_corrida:
            raise ValueError("La corrida %d del bronce no tiene texto."
                             % args.corrida_bronce)
        pmids, fuera = en_corrida, 0
        if args.pmids is not None:
            pedidos = _pmids_de(args.pmids)
            presentes = set(en_corrida)
            pmids = [p for p in pedidos if p in presentes]
            fuera = len(pedidos) - len(pmids)
        if args.limite is not None:
            pmids = sorted(pmids, key=lambda p: hashlib.sha256(
                ("%d:%s" % (args.semilla, p)).encode("utf-8")).hexdigest())
            pmids = pmids[:args.limite]
        return [(p, curador.leer_articulo(con, args.corrida_bronce, p))
                for p in pmids], fuera
    finally:
        con.close()


def _mostrar_curador(resumen):
    log("lecturas: %s" % ", ".join(
        "%s %d" % (k, v) for k, v in resumen["lecturas"].items() if v))
    log("relaciones: %d (%s); mal formadas y fuera: %d"
        % (resumen["relaciones"], ", ".join(
            "%s %d" % (k, v)
            for k, v in resumen["relaciones_por_estado"].items()),
           resumen["relaciones_mal_formadas"]))
    log("artículos con alguna relación válida: %s; pares distintos: %d; "
        "válidas con una cita completada por el programa: %d"
        % (_porcentaje(resumen["articulos_con_relacion_valida"],
                       resumen["articulos"] - resumen["articulos_sin_texto"]),
           resumen["pares_validos"], resumen["validas_con_cita_completada"]))


def cmd_curar(args):
    """El lector por artículo sobre una corrida del bronce. Imprime conteos,
    nunca una oración ni un PMID."""
    try:
        anotar.validar_salida(args.salida)
        modelo = agente.validar_modelo_bedrock(args.modelo)
        region = agente.validar_region(
            agente.REGION_BEDROCK if args.region is None else args.region)
        agente.validar_paralelo(args.paralelo, "bedrock")
        config = curador.configuracion(args.config, args.razonamiento)
        agente.validar_bedrock(config, "ninguna", "bedrock")
        agente.validar_modelo_y_config(modelo, config)
        prompt = agente.leer_prompt(args.prompt)
        articulos, fuera = _articulos_a_leer(args)
        precio = gasto.precio(modelo, args.precios)
        if precio is None:
            raise ValueError("No hay precio de lista para %s en gasto.py: "
                             "dalo con --precios ENTRADA,SALIDA (USD por "
                             "millón de tokens)." % modelo)
        tope = gasto.Tope(args.tope_usd, precio)
        recursos = herramientas.Recursos(
            ruta_alias=alias.RUTA if args.alias_adicionales else None)
        huella_alias = (procedencia.huella_texto(alias.RUTA)
                        if args.alias_adicionales else None)
        # Leerla ya: una capa mal hecha falla antes de la primera lectura.
        recursos.diccionario
    except (ValueError, OSError, bdb.ErrorBase) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    descripcion = agente.describir_bedrock(modelo, region)
    _mostrar_bedrock(descripcion, args.perfil_aws)
    decodificacion = agente.decodificacion(config, "ninguna", "bedrock")
    entradas = curador.armar_entradas(descripcion, decodificacion,
                                      curador.huella_prompt(prompt))
    try:
        lector = agente.crear_lector(config, prompt, modelo=modelo,
                                     region=region,
                                     perfil_aws=args.perfil_aws)
    except ImportError:
        log("ERROR: %s" % SIN_STRANDS)
        return ENTRADA
    except ValueError as e:
        log("ERROR: %s" % e)
        return ENTRADA

    def medir(texto):
        return len(prompt) + len(texto)

    por_leer = curador.tareas(articulos, entradas)
    if fuera:
        log("%d de los PMID pedidos no están en la corrida %d del bronce."
            % (fuera, args.corrida_bronce))
    log("Leyendo %d artículos (%d llamadas, %.1f millones de caracteres) "
        "con %s (%s, T %s, max_tokens %d), %d a la vez."
        % (len(articulos), len(por_leer),
           sum(len(t["mensaje"]) for t in por_leer) / 1e6, config["nombre"],
           "razonamiento %s" % config["razonamiento"]
           if config.get("razonamiento") else "sin razonamiento",
           config["temperature"], decodificacion["max_tokens"],
           args.paralelo))
    log("costo máximo si nada saliera de la caché: US$%.2f"
        % gasto.cota_de_la_corrida([t["mensaje"] for t in por_leer], medir,
                                   decodificacion["max_tokens"], precio))
    lector = gasto.con_tope(lector, tope, medir, decodificacion["max_tokens"])
    configuracion = dict(
        decodificacion, prompt=os.path.basename(args.prompt),
        proveedor="bedrock", model_id=modelo, region=region,
        paralelo=args.paralelo, tope_usd=tope.usd,
        corrida_bronce=args.corrida_bronce, limite=args.limite,
        semilla=args.semilla, completar_citas=bool(args.completar_citas),
        alias_adicionales=huella_alias,
        pmids=procedencia.huella(args.pmids) if args.pmids else None)
    try:
        resumen = curador.ejecutar(
            articulos, args.salida, lector, entradas, recursos,
            paralelo=args.paralelo, precio=precio,
            configuracion=configuracion, log=log,
            paquetes=anotar.PAQUETES + agente.PAQUETES_BEDROCK,
            completar=args.completar_citas)
    except curador.CarpetaOcupada as e:
        log("ERROR: %s" % e)
        return ENTRADA
    except KeyboardInterrupt:
        log("Interrumpida. Lo leído queda en %s, y volver a correr lo retoma."
            % curador.LECTURAS)
        return INTERRUMPIDA
    except gasto.TopeAlcanzado as e:
        log("ALTO: %s Lo leído queda en %s, y volver a correr con un tope "
            "mayor lo retoma sin pagarlo otra vez." % (e, curador.LECTURAS))
        _mostrar_costo({}, tope)
        return FALLA
    except Exception as e:
        # Solo el tipo: el mensaje puede traer el texto de la petición.
        log("ERROR: la corrida se detuvo (%s). Lo leído queda en %s, y "
            "volver a correr lo retoma." % (type(e).__name__,
                                            curador.LECTURAS))
        return FALLA
    _mostrar_curador(resumen)
    _mostrar_costo(resumen, tope)
    return BIEN


def _escribir_csv(ruta, columnas, filas):
    carpeta = os.path.dirname(os.path.abspath(ruta))
    os.makedirs(carpeta, exist_ok=True)
    with io.open(ruta, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas)
        w.writeheader()
        for fila in filas:
            w.writerow(dict((c, fila.get(c, "")) for c in columnas))


def cmd_muestra_curador(args):
    """Una muestra de las relaciones del lector, como hoja para el jurado.
    Imprime conteos, nunca una oración ni un PMID."""
    try:
        for ruta in (args.hoja, args.contexto, args.llave):
            anotar.validar_salida(ruta)
        if args.n < 1:
            raise ValueError("--n es un entero positivo.")
        if args.primer_numero < 1 or not args.prefijo_id.isalpha():
            raise ValueError("--prefijo-id son letras y --primer-numero un "
                             "entero positivo.")
        if len(args.lector) != len(args.relaciones):
            raise ValueError("Va un --lector por cada --relaciones.")
        if len(set(args.lector)) != len(args.lector):
            raise ValueError("Los --lector tienen que ser distintos.")
        lecturas = {}
        for nombre, ruta in zip(args.lector, args.relaciones):
            with io.open(ruta, encoding="utf-8", newline="") as f:
                lecturas[nombre] = list(csv.DictReader(f, delimiter="\t"))
        excluir = (curador.leer_pares_de_red(args.fuera_de)
                   if args.fuera_de else None)
        elegidas = curador.muestra(lecturas, args.n, args.semilla, excluir)
        con = bdb.conectar_lectura(args.db or rutas.ruta("grn.db"))
        try:
            items, vecinas, llave = curador.items_del_jurado(
                elegidas,
                lambda pmid: curador.leer_articulo(con, args.corrida_bronce,
                                                   pmid),
                lambda pmid, fuente, num: bdb.vecinas(
                    con, args.corrida_bronce, pmid, fuente, num),
                prefijo=args.prefijo_id, inicio=args.primer_numero)
        finally:
            con.close()
        _escribir_csv(args.hoja, rubrica.COLUMNAS_HOJA, items)
        contexto.escribir(args.contexto, [
            dict(v, huella_oracion=contexto.huella_oracion(it["oracion"]))
            for v, it in zip(vecinas, items)])
        _escribir_csv(args.llave, curador.COLUMNAS_LLAVE_MUESTRA, llave)
    except KeyError:
        # Sin el valor: sería un identificador de oración o una columna.
        log("ERROR: una relación cita una oración que no está en esa "
            "corrida del bronce, o al archivo le falta una columna.")
        return ENTRADA
    except (ValueError, OSError, bdb.ErrorBase) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    validas = sum(1 for filas in lecturas.values() for f in filas
                  if f["estado"] == "valida")
    if excluir:
        fuera = sum(1 for filas in lecturas.values() for f in filas
                    if f["estado"] == "valida" and curador.pares_de(f) & excluir)
        log("%d pares en la red de --fuera-de; %d relaciones válidas tienen "
            "un par en ella y no entran al sorteo." % (len(excluir), fuera))
    log("%d relaciones válidas en %d lecturas; en la muestra: %d (%d con más "
        "de una oración citada, %d dadas por más de un lector)."
        % (validas, len(lecturas), len(items),
           sum(1 for r in elegidas if "|" in r["oraciones"]),
           sum(1 for r in elegidas if len(r["lectores"]) > 1)))
    return BIEN


# --------------------------------------------------------- calibracion

def cmd_calibracion(args):
    try:
        anotaciones = calibracion.leer_anotaciones(args.anotacion)
        r = calibracion.comparar(anotaciones, calibracion.leer_llave())
    except (ValueError, OSError) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    log("ítems: %d; idénticos a la llave: %d; abstenciones: %d"
        % (r["n"], r["identicos"], r["abstenciones"]))
    log("acuerdo por campo (la abstención cuenta como error):")
    for campo in rubrica.CAMPOS_CERRADOS:
        p = r["por_campo"][campo]
        log("  %-13s %s" % (campo, _porcentaje(p["k"], p["n"])))
    log("por ítem:")
    for id_item in sorted(r["por_item"]):
        fila = r["por_item"][id_item]
        if fila["abstencion"]:
            estado = "abstención"
        elif fila["difiere"]:
            estado = "difiere en %s" % ", ".join(fila["difiere"])
        else:
            estado = "igual"
        log("  %s: %s" % (id_item, estado))
    return BIEN


# --------------------------------------------------------------- evals

def cmd_evals(args):
    try:
        anotar.validar_salida(args.salida)
        corrida = anotar.leer_corrida(args.salida,
                                      ruta_contexto=args.contexto)
    except (ValueError, OSError) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    if not evals.disponible():
        log("ERROR: %s" % SIN_STRANDS.replace("Strands", "Strands Evals"))
        return ENTRADA
    items = corrida["items"]
    referencia = calibracion.referencia_si_es_calibracion(items)
    log("%d ítems; referencia: %s" % (
        len(items), "la llave de la calibración" if referencia
        else "ninguna, así que los campos no aplican"))
    try:
        evals.ejecutar(args.salida, items, corrida["resultados"], referencia,
                       log=log)
    except RuntimeError as e:
        log("ERROR: %s" % e)
        return FALLA
    log("Escritos %s.json y %s.json en la carpeta de la corrida."
        % (evals.NOMBRE_EXPERIMENTO, evals.NOMBRE_INFORME))
    return BIEN


# ------------------------------------------------------------ contexto

def cmd_contexto(args):
    """Las vecinas de cada ítem, desde la llave y la base. Imprime conteos y
    la huella del archivo, nunca una oración."""
    try:
        anotar.validar_salida(args.salida)
        items = calibracion.leer_hoja(args.hoja)
        recursos = herramientas.Recursos(
            ruta_llave=args.llave, ruta_db=args.db or rutas.ruta("grn.db"),
            corrida_bronce=args.corrida_bronce)
        carpeta = os.path.dirname(os.path.abspath(args.salida))
        os.makedirs(carpeta, exist_ok=True)
        contexto.ejecutar(items, recursos, args.salida, log=log)
    except (ValueError, OSError, bdb.ErrorBase) as e:
        log("ERROR: %s" % e)
        return ENTRADA
    log("Escrito %s (huella %s)." % (os.path.basename(args.salida),
                                     procedencia.huella(args.salida)))
    return BIEN


# ---------------------------------------------------------------- main

def _kv_del_entorno():
    valor = os.environ.get(VARIABLE_KV)
    return valor if valor in agente.TIPOS_KV else None


def main(argv=None):
    consola_tolerante()
    ap = argparse.ArgumentParser(
        prog="grn_ouroboros.cli",
        description="Ouroboros v0: el juez LLM local, exploratorio y fuera "
                    "del pipeline (docs/ouroboros-v0.md).")
    sub = ap.add_subparsers(dest="sub", required=True)

    hu = sub.add_parser("humo", help="Versión, digest y cuantización, y una "
                                     "respuesta con think = false.")
    hu.add_argument("--host", default=motor.HOST,
                    help="Ollama local; por omisión %(default)s.")
    hu.set_defaults(func=cmd_humo)

    an = sub.add_parser("anotar", help="Anota una hoja de la rúbrica.")
    an.add_argument("--hoja", required=True,
                    help="La hoja sin anotar: la de la calibración o la de "
                         "una tanda.")
    an.add_argument("--salida", required=True,
                    help="Carpeta de la corrida, bajo salidas/ouroboros/; "
                         "nunca dentro de salidas/revision.")
    an.add_argument("--config", required=True,
                    choices=sorted(agente.CONFIGURACIONES),
                    help="Una de las pre-registradas.")
    an.add_argument("--semilla", type=int, default=None,
                    help="Otra semilla; por omisión la de la configuración.")
    an.add_argument("--num-ctx", dest="num_ctx", type=int, default=None,
                    help="Otro num_ctx; solo si el de la configuración no "
                         "cabe en la GPU ni con la caché KV comprimida.")
    an.add_argument("--kv-cache", dest="kv_cache", choices=agente.TIPOS_KV,
                    default=_kv_del_entorno(),
                    help="La caché KV con que arrancó Ollama (%s). No se "
                         "puede leer por la API: se declara. Por omisión la "
                         "del entorno, o f16." % VARIABLE_KV)
    an.add_argument("--herramientas", choices=herramientas.OPCIONES,
                    default="ninguna",
                    help="Por omisión, ninguna: el experto juzga solo la "
                         "oración.")
    an.add_argument("--llave", default=None,
                    help="Con todas: la llave.csv del sorteo, de la que "
                         "contexto lee solo la posición de cada ítem.")
    an.add_argument("--corrida-bronce", dest="corrida_bronce", type=int,
                    default=None,
                    help="Con todas: la corrida del bronce de la que salió "
                         "la muestra.")
    an.add_argument("--db", default=None,
                    help="Con todas: la base; por omisión <datos>/grn.db, "
                         "con datos de GRN_DATOS o ./datos.")
    an.add_argument("--prompt", default=agente.RUTA_PROMPT,
                    help="El prompt del sistema; por omisión el v0, "
                         "congelado. El del jurado es "
                         "grn_ouroboros/prompts/anotador_v1.md.")
    an.add_argument("--host", default=motor.HOST,
                    help="Ollama local; por omisión %(default)s.")
    an.add_argument("--proveedor", choices=agente.PROVEEDORES,
                    default="ollama",
                    help="Dónde corre el juez: ollama, el local del servidor "
                         "(por omisión), o bedrock, un Qwen o un gpt-oss en "
                         "Amazon Bedrock con id explícito. Nunca Claude.")
    an.add_argument("--modelo", default=None,
                    help="Con bedrock, el id del modelo; por omisión %s. "
                         "Solo se aceptan los Qwen (qwen.…, us.qwen.… o "
                         "global.qwen.…) y gpt-oss (openai.gpt-oss-120b-1:0, "
                         "openai.gpt-oss-20b-1:0, con --config razonador). "
                         "Con ollama no va: el modelo es el pre-registrado."
                         % agente.MODELO_BEDROCK)
    an.add_argument("--region", default=None,
                    help="Con bedrock, la región de AWS; por omisión %s."
                         % agente.REGION_BEDROCK)
    an.add_argument("--perfil-aws", dest="perfil_aws", default=None,
                    help="Con bedrock, el perfil de la configuración de AWS "
                         "con las credenciales; por omisión, las del "
                         "entorno.")
    an.add_argument("--paralelo", type=int, default=1,
                    help="Cuántos ítems se anotan a la vez; por omisión 1. "
                         "Con ollama, solo 1: hay una sola GPU. Las salidas "
                         "no dependen de este número.")
    an.add_argument("--razonamiento", choices=agente.NIVELES_RAZONAMIENTO,
                    default=None,
                    help="Con --config razonador (gpt-oss), el nivel de "
                         "razonamiento; por omisión %s."
                         % agente.RAZONADOR["razonamiento"])
    an.add_argument("--contexto", default=None,
                    help="El CSV de `contexto` para esta hoja: cada ítem va "
                         "con su oración anterior y la siguiente.")
    an.add_argument("--tope-usd", dest="tope_usd", type=float, default=None,
                    help="Con bedrock, lo más que puede gastar esta "
                         "invocación, en USD; al llegar se detiene, y volver "
                         "a correr lo retoma.")
    an.add_argument("--precios", default=None,
                    help="Con bedrock, ENTRADA,SALIDA en USD por millón de "
                         "tokens, para un modelo sin precio en gasto.py.")
    an.set_defaults(func=cmd_anotar)

    cx = sub.add_parser("contexto",
                        help="Las oraciones vecinas de cada ítem de una "
                             "hoja, para anotar --contexto.")
    cx.add_argument("--hoja", required=True, help="La hoja sin anotar.")
    cx.add_argument("--llave", required=True,
                    help="La llave.csv del sorteo de esa hoja: de ella se "
                         "lee solo la posición de cada ítem.")
    cx.add_argument("--corrida-bronce", dest="corrida_bronce", type=int,
                    required=True,
                    help="La corrida del bronce de la que salió la muestra "
                         "(la 4 para las tandas de corrida4_run22).")
    cx.add_argument("--db", default=None,
                    help="La base; por omisión <datos>/grn.db, con datos de "
                         "GRN_DATOS o ./datos.")
    cx.add_argument("--salida", required=True,
                    help="El CSV que se escribe, bajo salidas/ouroboros/; "
                         "nunca dentro de salidas/revision.")
    cx.set_defaults(func=cmd_contexto)

    cu = sub.add_parser("curar",
                        help="El lector por artículo (docs/agente-curador."
                             "md): lee los artículos de una corrida del "
                             "bronce y devuelve las relaciones que cada uno "
                             "afirma, con sus oraciones citadas y "
                             "comprobadas.")
    cu.add_argument("--corrida-bronce", dest="corrida_bronce", type=int,
                    required=True,
                    help="La corrida del bronce cuyos artículos se leen.")
    cu.add_argument("--salida", required=True,
                    help="La carpeta de la corrida, bajo salidas/ouroboros/: "
                         "lecturas.jsonl, relaciones.tsv y corrida.json.")
    cu.add_argument("--modelo", required=True,
                    help="El id del modelo en Bedrock: un Qwen (--config "
                         "lector) o un gpt-oss (--config lector_razonador). "
                         "Nunca Claude.")
    cu.add_argument("--config", choices=sorted(curador.CONFIGURACIONES),
                    default="lector")
    cu.add_argument("--razonamiento", choices=curador.NIVELES_RAZONAMIENTO,
                    default=None,
                    help="Con lector_razonador, el nivel; por omisión %s."
                         % curador.LECTOR_RAZONADOR["razonamiento"])
    cu.add_argument("--prompt", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "prompts",
        "curador_v0.md"), help="El prompt del lector.")
    cu.add_argument("--tope-usd", dest="tope_usd", type=float, required=True,
                    help="Lo más que puede gastar esta invocación, en USD.")
    cu.add_argument("--pmids", default=None,
                    help="Un archivo con los PMID a leer, uno por renglón; "
                         "por omisión, todos los de la corrida.")
    cu.add_argument("--limite", type=int, default=None,
                    help="Leer solo N artículos: una muestra fija que sale "
                         "del PMID y de --semilla.")
    cu.add_argument("--semilla", type=int, default=20261125)
    cu.add_argument("--db", default=None,
                    help="La base; por omisión <datos>/grn.db.")
    cu.add_argument("--region", default=None,
                    help="La región de AWS; por omisión %s."
                         % agente.REGION_BEDROCK)
    cu.add_argument("--perfil-aws", dest="perfil_aws", default=None)
    cu.add_argument("--paralelo", type=int, default=1,
                    help="Cuántos artículos a la vez. Las salidas no "
                         "dependen de este número.")
    cu.add_argument("--precios", default=None,
                    help="ENTRADA,SALIDA en USD por millón de tokens, para "
                         "un modelo sin precio en gasto.py.")
    cu.add_argument("--alias-adicionales", dest="alias_adicionales",
                    action="store_true",
                    help="Resolver también los nombres de la capa de alias "
                         "adicionales (grn_bronce/recursos/"
                         "alias_adicionales.tsv). No vuelve a llamar al "
                         "modelo.")
    cu.add_argument("--completar-citas", dest="completar_citas",
                    action="store_true",
                    help="Si a las citas de una relación les falta un nombre "
                         "y está en la oración de junto, agregarla. No "
                         "vuelve a llamar al modelo.")
    cu.set_defaults(func=cmd_curar)

    js = sub.add_parser("jurado-subagentes",
                        help="El jurado de subagentes sobre una hoja "
                             "(docs/jurado-subagentes.md).")
    js.add_argument("--hoja", required=True)
    js.add_argument("--salida", required=True)
    js.add_argument("--contexto", default=None)
    js.add_argument("--evidencia", default=None,
                    help="red_evidencias.tsv de una corrida del bronce.")
    js.add_argument("--llave-pmid", dest="llave_pmid", default=None,
                    help="CSV con id_item y pmid de la hoja.")
    js.add_argument("--alias-adicionales", dest="alias_adicionales",
                    action="store_true")
    js.add_argument("--region", default=agente.REGION_BEDROCK)
    js.add_argument("--perfil-aws", dest="perfil_aws", default=None)
    js.add_argument("--paralelo", type=int, default=4)
    js.add_argument("--tope-usd", dest="tope_usd", type=float,
                    required=True)
    js.add_argument("--version", type=int, default=1,
                    help="1: un lector; 2: dos lectores (Qwen y gpt-oss-20b).")
    js.set_defaults(func=cmd_jurado_subagentes)

    sp = sub.add_parser("separar-subagentes",
                        help="Las anotaciones de cada juez del jurado de "
                             "subagentes, para votarlas.")
    sp.add_argument("--hoja", required=True)
    sp.add_argument("--carpeta", required=True)
    sp.add_argument("--contexto", default=None)
    sp.set_defaults(func=cmd_separar_subagentes)

    mu = sub.add_parser("muestra-curador",
                        help="Una muestra al azar de las relaciones "
                             "válidas del lector, como hoja y contexto "
                             "para `anotar` (el jurado las relee).")
    mu.add_argument("--relaciones", action="append", required=True,
                    help="El relaciones.tsv de un lector; se repite.")
    mu.add_argument("--lector", action="append", required=True,
                    help="El nombre de ese lector, en el mismo orden.")
    mu.add_argument("--corrida-bronce", dest="corrida_bronce", type=int,
                    required=True)
    mu.add_argument("--n", type=int, required=True)
    mu.add_argument("--semilla", type=int, required=True)
    mu.add_argument("--hoja", required=True, help="La hoja que se escribe.")
    mu.add_argument("--contexto", required=True,
                    help="El CSV de contexto de esa hoja.")
    mu.add_argument("--llave", required=True,
                    help="De qué relación sale cada ítem; no va al modelo.")
    mu.add_argument("--db", default=None,
                    help="La base; por omisión <datos>/grn.db.")
    mu.add_argument("--prefijo-id", dest="prefijo_id", default="cur",
                    help="El prefijo de los id_item (la página portátil del "
                         "experto exige m).")
    mu.add_argument("--primer-numero", dest="primer_numero", type=int,
                    default=1, help="El número del primer id_item.")
    mu.add_argument("--fuera-de", dest="fuera_de", default=None,
                    help="Un red.tsv por par de locus: solo se sortean las "
                         "relaciones sin ningún par en esa red.")
    mu.set_defaults(func=cmd_muestra_curador)

    ca = sub.add_parser("calibracion",
                        help="El acuerdo con la llave de la calibración, por "
                             "campo y por ítem.")
    ca.add_argument("--anotacion", required=True,
                    help="anotaciones.csv de una corrida sobre la hoja de "
                         "la calibración.")
    ca.set_defaults(func=cmd_calibracion)

    ev = sub.add_parser("evals", help="Strands Evals sobre una corrida ya "
                                      "hecha.")
    ev.add_argument("--salida", required=True,
                    help="La carpeta de la corrida; ahí quedan "
                         "experimento.json e informe_evals.json.")
    ev.add_argument("--contexto", default=None,
                    help="Si la corrida se hizo con --contexto, el mismo "
                         "archivo.")
    ev.set_defaults(func=cmd_evals)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
