# ARA 599 — Central Suprema de Domínios

![Demonstração do ARA 599](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 599">

**O planetário que encerra a família ARA 5xx: as 99 estrelas dos Agentes de Domínio (501–599) num céu só, clicáveis, com busca e sonda de portas locais.**

Família ARA 5xx (Agentes de Domínio). Local e privado: roda em `127.0.0.1:5990`, só com a biblioteca padrão do Python, sem dependências, sem CDN e sem mandar dado algum para fora da máquina. A sonda opcional só tenta conectar em `127.0.0.1` nas portas `NNN0` dos agentes — nenhuma requisição externa, nenhum HTTP: abre e fecha a conexão local.

## O que faz

- **Catálogo completo da família 5xx** — 99 agentes, de 501 a 599, incluindo os pré-existentes (510 Voice Operations, 516 Pesquisa Web, 517 Analista de Dados, 518 World Builder, 519 Casa Inteligente, 520 Inbox Zero), a madrugada 521–550, a leva de terça 551–598 e este hub. Nomes lidos dos README locais em 2026-12-15 (origem documentada em `src/central/catalogo.py`); o 515, ainda sem pasta local na data, ficou genérico, sem função inventada.
- **Busca por nome ou número** — sem acento (`saude` encontra 521 Saúde Pessoal), com filtros por categoria (constelação) e por linguagem.
- **Categorias e contagens** — pré-existentes, leva de terça 501–515, madrugada 521–550, leva de terça 551–598 e hub final; contagem por linguagem da rotação da família (Go/TypeScript/Python/Rust; pré-existentes sem linguagem confirmada localmente).
- **Portas NNN0** — cada estrela mostra nome, linguagem, categoria, porta e link `http://127.0.0.1:NNN0` para abrir o agente se ele estiver rodando.
- **Sonda local opcional** — botão/comando que verifica quais agentes estão no ar agora nesta máquina (só `127.0.0.1`, timeout curto). Estrela apagada = agente não está rodando agora, não erro dele.
- **Interface web** em forma de planetário: cúpula noturna, 99 estrelas em espiral de ângulo áureo coloridas por constelação, painel do astrônomo e legenda.
- **Gráfico SVG** do planetário gerado pelo próprio código (comando `grafico`), determinístico byte a byte.

## Exemplo conferido (demo)

`./bin/ara599 demo` usa o catálogo embutido (referência 2026-12-15) e imprime, entre outras linhas:

```text
Referência 2026-12-15 · família 5xx completa: 99 agentes (501–599)
Por linguagem: Go 24 · Python 24 · Rust 22 · TypeScript 23 · pré-existente 6
  Madrugada · 521–550: 30
  ★ 521 Saúde Pessoal · Go · http://127.0.0.1:5210
  ★ 599 Central Suprema de Domínios · Python · http://127.0.0.1:5990
Busca de exemplo 'saude' (sem acento): 521 Saúde Pessoal
```

![Planetário do ARA 599](assets/print.png)

![Gráfico gerado pelo próprio ARA 599](assets/grafico.svg)

## Como rodar

Requer Python 3.10+ (só biblioteca padrão).

```bash
./bin/ara599 demo                              # demonstração determinística offline
./bin/ara599 catalogo                          # os 99 agentes em JSON
./bin/ara599 catalogo --busca saude            # busca sem acento
./bin/ara599 catalogo --linguagem Go           # filtra por linguagem
./bin/ara599 catalogo --categoria "Madrugada · 521–550"
./bin/ara599 sondar 521 550 599                # sonda só portas locais
./bin/ara599 sondar                            # sonda as 99 portas locais
./bin/ara599 grafico assets/grafico.svg        # regenera o gráfico
./bin/ara599 serve                             # http://127.0.0.1:5990
./bin/ara599 --version
```

Um recorte do formato do catálogo está em [`exemplo/catalogo.json`](exemplo/catalogo.json); o catálogo completo vive em [`src/central/catalogo.py`](src/central/catalogo.py).

## Interface web e API JSON

`./bin/ara599 serve` sobe só em localhost (`127.0.0.1:5990`):

| Rota | O que devolve |
|---|---|
| `GET /` | planetário com as 99 estrelas clicáveis |
| `GET /api/health` | `{"ok":true,"agente":"ara599","porta":5990}` |
| `GET /api/demo` | resumo do catálogo + texto da demo |
| `GET /api/catalogo?q=&categoria=&linguagem=` | agentes filtrados |
| `POST /api/sondar` | `{"numeros":[521,599]}` (ou `{}` para todos) → quem está no ar em 127.0.0.1 |

## Testes

```bash
make check   # unittest + demo + busca + gráfico byte a byte
```

Testes cobrem o catálogo completo (99, faixa, portas), pré-existentes e hub, busca sem acento e filtros, contagens, sonda local com validação de número, gráfico determinístico e o servidor (health/demo/catálogo/POST/página).

## Privacidade

Tudo roda local: sem rede externa, sem telemetria, sem conta. A sonda nunca sai de `127.0.0.1`.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
