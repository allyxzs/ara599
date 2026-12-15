"""CLI do ARA 599 — Central Suprema de Domínios."""
import argparse
import json
import sys

from . import core, server


def _imprimir(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="ara599",
        description="ARA 599 Central Suprema de Domínios — planetário da "
                    "família ARA 5xx (501–599), 100% local.")
    p.add_argument("--version", action="version",
                   version=f"ara599 {core.VERSAO}")
    sub = p.add_subparsers(dest="comando")

    sub.add_parser("demo", help="demonstração determinística offline")
    g = sub.add_parser("grafico", help="gera o SVG do planetário")
    g.add_argument("arquivo", nargs="?", default="assets/grafico.svg")
    s = sub.add_parser("serve", help="sobe a interface web local")
    s.add_argument("--porta", type=int, default=server.PORTA)

    c = sub.add_parser("catalogo", help="lista/busca agentes da família 5xx")
    c.add_argument("--busca", default="", help="nome (sem acento) ou número")
    c.add_argument("--categoria", default=None)
    c.add_argument("--linguagem", default=None)

    so = sub.add_parser("sondar",
                        help="sonda portas locais 127.0.0.1:NNN0 (sem rede externa)")
    so.add_argument("numeros", nargs="*", type=int,
                    help="números 501–599 (padrão: todos)")

    args = p.parse_args(argv)
    try:
        if args.comando in (None, "demo"):
            print(core.demo(), end="")
        elif args.comando == "grafico":
            with open(args.arquivo, "w", encoding="utf-8") as arq:
                arq.write(core.grafico_svg())
            print(f"gráfico gravado em {args.arquivo}")
        elif args.comando == "serve":
            server.servir(args.porta)
        elif args.comando == "catalogo":
            agentes = core.buscar(args.busca, args.categoria, args.linguagem)
            _imprimir({"total": len(agentes), "agentes": agentes})
        elif args.comando == "sondar":
            resultado = core.sondar(args.numeros or None)
            _imprimir({"resultado": resultado,
                       "noAr": sum(1 for r in resultado if r["noAr"])})
    except (core.ErroCentral, OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
