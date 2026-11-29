"""python -m grn_ouroboros.separar_subagentes HOJA CARPETA CONTEXTO|-

Atajo de `python -m grn_ouroboros.cli separar-subagentes` (el comando de la
enmienda 3 de `docs/protocolo-tanda3.md`)."""

import sys

from grn_ouroboros import cli

if __name__ == "__main__":
    hoja, carpeta, ctx = sys.argv[1:4]
    argv = ["separar-subagentes", "--hoja", hoja, "--carpeta", carpeta]
    if ctx != "-":
        argv += ["--contexto", ctx]
    sys.exit(cli.main(argv))
