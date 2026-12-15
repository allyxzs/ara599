"""Núcleo do ARA 599 — Central Suprema de Domínios.

Hub final da família ARA 5xx: catálogo completo 501–599, busca por nome,
categorias, portas NNN0 e sonda SOMENTE de portas locais 127.0.0.1
(opcional, sem rede externa). Só biblioteca padrão.
"""
import math
import socket
import unicodedata
from collections import Counter

from .catalogo import CATALOGO

VERSAO = "1.0.0"
PORTA = 5990
DATA_DEMO = "2026-12-15"
RESSALVA = ("O catálogo é uma fotografia local dos nomes em 2026-12-15; "
            "a sonda só tenta conectar em 127.0.0.1 nas portas NNN0 e não "
            "faz nenhuma requisição externa. Estrela apagada = agente não "
            "está rodando agora nesta máquina, não erro do agente.")


class ErroCentral(Exception):
    pass


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                   if unicodedata.category(c) != "Mn")


def agentes():
    """Lista de dicts do catálogo, com porta NNN0 e URL local."""
    return [{"numero": n, "nome": nome, "linguagem": lang, "categoria": cat,
             "porta": n * 10, "url": f"http://127.0.0.1:{n * 10}"}
            for n, nome, lang, cat in CATALOGO]


def buscar(termo="", categoria=None, linguagem=None):
    """Busca por nome/número (sem acento), filtrando categoria/linguagem."""
    q = _sem_acento(termo.strip())
    resultado = []
    for a in agentes():
        if categoria and a["categoria"] != categoria:
            continue
        if linguagem and a["linguagem"] != linguagem:
            continue
        if q and q not in _sem_acento(a["nome"]) and q != str(a["numero"]):
            continue
        resultado.append(a)
    return resultado


def resumo():
    todos = agentes()
    return {
        "total": len(todos),
        "faixa": "501–599",
        "porLinguagem": dict(sorted(Counter(a["linguagem"] for a in todos).items())),
        "porCategoria": dict(sorted(Counter(a["categoria"] for a in todos).items())),
        "primeiro": todos[0],
        "ultimo": todos[-1],
        "ressalva": RESSALVA,
    }


def sondar(numeros=None, timeout=0.25):
    """Tenta conectar só em 127.0.0.1:NNN0. Sem rede externa, sem HTTP:
    apenas abre e fecha a conexão TCP local."""
    if numeros is None:
        numeros = [a["numero"] for a in agentes()]
    validos = {a["numero"] for a in agentes()}
    resultado = []
    for n in numeros:
        if n not in validos:
            raise ErroCentral(f"número fora da família 5xx: {n}")
        porta = n * 10
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        try:
            aberto = s.connect_ex(("127.0.0.1", porta)) == 0
        finally:
            s.close()
        resultado.append({"numero": n, "porta": porta, "noAr": aberto})
    return resultado


def demo():
    r = resumo()
    linhas = [
        "ARA 599 — Central Suprema de Domínios (demo local, catálogo embutido)",
        f"Referência {DATA_DEMO} · família 5xx completa: {r['total']} agentes ({r['faixa']})",
        "Por linguagem: " + " · ".join(f"{k} {v}" for k, v in r["porLinguagem"].items()),
        "Por categoria:",
    ]
    for cat, n in r["porCategoria"].items():
        linhas.append(f"  {cat}: {n}")
    linhas.append("Constelações (amostra determinística):")
    for n in (501, 510, 521, 550, 551, 597, 598, 599):
        a = buscar(str(n))[0]
        linhas.append(f"  ★ {a['numero']} {a['nome']} · {a['linguagem']} · {a['url']}")
    linhas.append("Busca de exemplo 'saude' (sem acento): " +
                  ", ".join(f"{a['numero']} {a['nome']}" for a in buscar("saude")))
    linhas.append("Ressalva: " + RESSALVA)
    return "\n".join(linhas) + "\n"


def posicao_estrela(indice, total=99):
    """Espiral de ângulo áureo determinística para o planetário."""
    angulo = indice * 2.399963229728653  # ângulo áureo em radianos
    raio = 18 + 40 * math.sqrt((indice + 0.5) / total)
    return (50 + raio * math.cos(angulo) * 1.55, 50 + raio * math.sin(angulo))


CORES_CATEGORIA = {
    "Pré-existentes": "#e8c872",
    "Madrugada · 521–550": "#9fc3d8",
    "Leva de terça · 501–515": "#a8d8a8",
    "Leva de terça · 551–598": "#d8a8c8",
    "Hub final": "#ffffff",
}


def grafico_svg():
    """Planetário SVG determinístico: 99 estrelas + contagem por linguagem."""
    r = resumo()
    todos = agentes()
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="820" height="460" '
        'viewBox="0 0 820 460" role="img" aria-label="Planetário da família '
        'ARA 5xx gerado pelo ARA 599">',
        '<rect width="820" height="460" fill="#10182e"/>',
        '<text x="40" y="46" font-family="Georgia,serif" font-size="25" '
        'fill="#f3ead8">ARA 599 — Central Suprema de Domínios</text>',
        '<text x="40" y="70" font-family="Georgia,serif" font-size="14" '
        f'fill="#a9b6d8">Planetário da família 5xx · {r["total"]} agentes, '
        'cada estrela um domínio (501–599)</text>',
    ]
    for i, a in enumerate(todos):
        x_pct, y_pct = posicao_estrela(i, len(todos))
        x = 60 + x_pct / 100 * 560
        y = 86 + y_pct / 100 * 320
        cor = CORES_CATEGORIA.get(a["categoria"], "#ffffff")
        raio = 5.5 if a["numero"] == 599 else 3.2
        partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{raio}" fill="{cor}">'
                      f'<title>{a["numero"]} {a["nome"]}</title></circle>')
        if a["numero"] in (501, 521, 550, 599):
            partes.append(f'<text x="{x + 8:.1f}" y="{y + 4:.1f}" '
                          'font-family="Georgia,serif" font-size="12" '
                          f'fill="#f3ead8">{a["numero"]}</text>')
    y = 120
    partes.append('<text x="650" y="104" font-family="Georgia,serif" '
                  'font-size="15" fill="#f3ead8">Por linguagem</text>')
    for lang, n in r["porLinguagem"].items():
        largura = n * 4
        partes.append(f'<text x="650" y="{y + 13}" font-family="Georgia,serif" '
                      f'font-size="12" fill="#a9b6d8">{lang}</text>')
        partes.append(f'<rect x="650" y="{y + 18}" width="{largura}" height="9" '
                      'rx="3" fill="#e8c872"/>')
        partes.append(f'<text x="{656 + largura}" y="{y + 27}" '
                      'font-family="Georgia,serif" font-size="12" '
                      f'fill="#f3ead8">{n}</text>')
        y += 44
    partes.append('<text x="40" y="442" font-family="Georgia,serif" '
                  'font-size="12" fill="#7c8ab0">Catálogo embutido local; '
                  'sonda só em 127.0.0.1. Gráfico gerado pelo próprio '
                  'ARA 599 (comando grafico).</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
