# ARA 1350 · Curador de Dança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demonstração do ARA 1350](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo do ARA 1350">

**Uma barra de balé rosa-sapatilha para o seu acervo de dança: as peças pontuadas pendem em ordem cronológica como um programa, com lacunas de direitos e preservação à vista.**

Família ARA 13xx (Cultura, Memória & Futuro) · Python 3.12+, só biblioteca padrão, zero dependências · local e privado

## O que faz

Alimente com itens do acervo — gravações, notações, conjuntos de fotos — cada um com coreógrafo, ano, estilo, região, duração, formato, condição (0–100), direitos (`cleared`/`pending`/`unknown`), raridade (1–5) e temas. O curador:

- pontua cada item de 0 a 100 com a conta aberta (condição 30, raridade 30, direitos 20, profundidade histórica 20);
- monta um programa dentro dos minutos alvo e do limite de peças, favorecendo diversidade de estilo/tema e suas preferências, com opção de só direitos liberados;
- ordena o programa cronologicamente e acrescenta uma nota de contexto de época por peça;
- relata o acervo por estilo, região e década, resumo de direitos, prioridades de preservação (urgente/logo/estável) e lacunas explícitas — estilos ausentes, direitos não liberados no programa, itens frágeis, programa curto demais.

A página pendura o programa numa barra de balé, por fitas, do mais antigo ao mais novo. A interface é trilíngue completa — **inglês (padrão), português, espanhol** — com seletor visível e preferência salva em `localStorage`.

## Demonstração (offline, determinística, fictícia)

```console
$ ./bin/ara1350 demo
Acervo: 8 itens · programa de 65,0 de 75,0 minutos alvo · 6 peças, cronológico
  1938 · Harbour Reel (folk) — 9 min, nota 56,1/100, direitos unknown, preservação urgente
  1962 · Studio Études (ballet) — 14 min, nota 70,3/100, direitos cleared
  1994 · Pointe & Ribbon (ballet) — 11 min, nota 62,5/100
  2008 · Riverbed Duet (contemporary) — 13 min, nota 68,9/100
  2016 · Carnival Steps (street) — 8 min, nota 62,8/100
  2023 · Tide Line (contemporary) — 10 min, nota 56,2/100
```

![Interface do ARA 1350](assets/print.png)

![Gráfico de notas do programa](assets/grafico.svg)

## Como rodar

```console
./bin/ara1350 demo                              # demonstração offline
./bin/ara1350 curate exemplo/acervo.json        # cure seu acervo (--json para JSON)
./bin/ara1350 grafico assets/grafico.svg        # gráfico determinístico do programa
./bin/ara1350 serve                             # http://127.0.0.1:13500/
make check                                      # testes + diff do gráfico + demo + exemplo
```

JSON de entrada: `{items:[{id,title,choreographer?,year,style,region?,durationMin,format?,condition,rights,rarity,themes?[]}], targetMinutes?, maxItems?, onlyClearedRights?, preferredStyles?, preferredThemes?}` — veja `exemplo/acervo.json`.

## API local

| Rota | O quê |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1350","porta":13500}` |
| `GET /api/demo` | a curadoria da demonstração em JSON |
| `POST /api/curate` | faz a curadoria de um acervo (corpo JSON) |

## Testes

```console
python3 -m unittest discover -s tests -v   # ou: make test
```

Seleção dentro do orçamento e em ordem cronológica, filtro de direitos liberados, conta da nota, validação, demo/gráfico determinísticos, API HTTP local e cobertura trilíngue: chaves idênticas EN/PT/ES, seletor + `localStorage` + inglês padrão no HTML servido e os três READMEs se linkando.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:13500`, sem requisições externas, sem CDN, sem telemetria e sem dependências — só a biblioteca padrão do Python. Os metadados do acervo não saem desta máquina.

## Limites honestos

As notas são uma heurística de curadoria sobre os metadados que você digita. O curador não assiste a vídeos, não verifica condição, não libera direitos e não substitui arquivista, conservador nem detentor de direitos. As notas de época são orientação, não pesquisa acadêmica; libere os direitos com os detentores reais antes de qualquer exibição pública.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
