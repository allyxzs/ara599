import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from central import core, server  # noqa: E402
from central.web import pagina_html  # noqa: E402


class TestCatalogo(unittest.TestCase):
    def test_familia_completa_501_a_599(self):
        todos = core.agentes()
        self.assertEqual(len(todos), 99)
        self.assertEqual([a["numero"] for a in todos], list(range(501, 600)))
        for a in todos:
            self.assertEqual(a["porta"], a["numero"] * 10)
            self.assertTrue(a["nome"])
            self.assertTrue(a["url"].startswith("http://127.0.0.1:"))

    def test_preexistentes_e_hub(self):
        nomes = {a["numero"]: a["nome"] for a in core.agentes()}
        self.assertEqual(nomes[510], "Voice Operations")
        self.assertEqual(nomes[516], "Pesquisa Web")
        self.assertEqual(nomes[520], "Inbox Zero")
        self.assertEqual(nomes[521], "Saúde Pessoal")
        self.assertEqual(nomes[550], "Central de Domínios")
        self.assertEqual(nomes[597], "História & Patrimônio")
        self.assertEqual(nomes[598], "Ciência Cidadã")
        self.assertEqual(nomes[599], "Central Suprema de Domínios")

    def test_busca_sem_acento_e_filtros(self):
        self.assertEqual([a["numero"] for a in core.buscar("saude")], [521])
        self.assertEqual([a["numero"] for a in core.buscar("599")], [599])
        self.assertEqual(len(core.buscar(categoria="Madrugada · 521–550")), 30)
        self.assertEqual(len(core.buscar(linguagem="Go")), 24)
        self.assertEqual(core.buscar("inexistente-xyz"), [])

    def test_resumo_contagens(self):
        r = core.resumo()
        self.assertEqual(r["total"], 99)
        self.assertEqual(sum(r["porLinguagem"].values()), 99)
        self.assertEqual(sum(r["porCategoria"].values()), 99)
        self.assertEqual(r["porCategoria"]["Pré-existentes"], 6)
        self.assertEqual(r["porCategoria"]["Hub final"], 1)

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(core.demo(), core.demo())
        self.assertIn("99 agentes", core.demo())
        self.assertEqual(core.grafico_svg(), core.grafico_svg())
        self.assertIn("ARA 599", core.grafico_svg())

    def test_sonda_so_local_e_valida_numero(self):
        resultado = core.sondar([599], timeout=0.05)
        self.assertEqual(resultado[0]["porta"], 5990)
        self.assertIn("noAr", resultado[0])
        with self.assertRaises(core.ErroCentral):
            core.sondar([999])
        with self.assertRaises(core.ErroCentral):
            core.sondar([500])


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = server.criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_catalogo_pagina(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara599", "porta": 5990})
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["resumo"]["total"], 99)
        _, corpo = self._get("/api/catalogo?q=saude")
        dados = json.loads(corpo)
        self.assertEqual(dados["total"], 1)
        self.assertEqual(dados["agentes"][0]["numero"], 521)
        _, pagina = self._get("/")
        self.assertIn("Planetário dos Domínios", pagina)
        self.assertIn("Central Suprema", pagina_html())

    def test_post_sondar(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/sondar",
            data=json.dumps({"numeros": [599]}).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            dados = json.loads(r.read().decode("utf-8"))
        self.assertEqual(dados["resultado"][0]["numero"], 599)


if __name__ == "__main__":
    unittest.main()
