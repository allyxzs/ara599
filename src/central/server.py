"""Servidor local do ARA 599 (só 127.0.0.1:5990, biblioteca padrão)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import core
from .web import pagina_html

PORTA = core.PORTA


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio no terminal
        pass

    def _json(self, status, valor):
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            corpo = pagina_html().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif url.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara599", "porta": PORTA})
        elif url.path == "/api/demo":
            self._json(200, {"resumo": core.resumo(), "demo": core.demo()})
        elif url.path == "/api/catalogo":
            q = parse_qs(url.query)
            agentes = core.buscar(q.get("q", [""])[0],
                                  q.get("categoria", [None])[0],
                                  q.get("linguagem", [None])[0])
            self._json(200, {"total": len(agentes), "agentes": agentes})
        else:
            self._json(404, {"erro": "não encontrado"})

    def do_POST(self):
        url = urlparse(self.path)
        if url.path != "/api/sondar":
            self._json(404, {"erro": "não encontrado"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
            numeros = corpo.get("numeros")
            resultado = core.sondar(numeros)
            self._json(200, {"resultado": resultado,
                             "noAr": sum(1 for r in resultado if r["noAr"])})
        except (ValueError, core.ErroCentral) as e:
            self._json(400, {"erro": str(e)})


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta=PORTA):
    servidor = criar_servidor(porta)
    print(f"ARA 599 em http://127.0.0.1:{porta} (só localhost; Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
