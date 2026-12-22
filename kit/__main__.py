"""python3 -m kit <linha|horizonte|meuano|pedido|markdown>"""
import argparse
import sys

from . import roadmap
from .dados import ERAS

SIM = {"s", "sim", "y", "yes", "1", "si", "sí"}


def _respostas_interativas():
    res = []
    for e in ERAS:
        r = input(f"[{e['ano']}] {e['pergunta']} (s/n) ").strip().lower()
        res.append(r in SIM)
    return res


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Roadmap 2027: em que ano da IA você está?")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("linha", help="a linha do tempo 2022 → 2027")
    sub.add_parser("horizonte", help="2027, 2028, 2030 e 2032+: previsões, leituras e o que fazer")
    m = sub.add_parser("meuano", help="7 perguntas: em que ano da IA você vive e o próximo passo")
    m.add_argument("--respostas", help="7 letras s/n na ordem 2022..2027, ex.: sssnnnn")
    sub.add_parser("pedido", help="o pedido para colar na sua IA")
    sub.add_parser("markdown", help="gera o LINHA.md")
    a = p.parse_args(argv)

    if a.cmd == "linha":
        print(roadmap.linha())
    elif a.cmd == "horizonte":
        print(roadmap.horizonte())
    elif a.cmd == "meuano":
        if a.respostas:
            r = a.respostas.strip().lower()
            if len(r) != len(ERAS) or set(r) - {"s", "n"}:
                print(f"--respostas precisa de {len(ERAS)} letras s ou n (ex.: sssnnnn)", file=sys.stderr)
                return 2
            res = [c == "s" for c in r]
        else:
            res = _respostas_interativas()
        print(roadmap.relatorio(roadmap.avaliar(res)))
    elif a.cmd == "pedido":
        print(roadmap.pedido())
    elif a.cmd == "markdown":
        print(roadmap.markdown(), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
