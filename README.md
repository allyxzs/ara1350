# ARA 1350 · Dance Curator

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1350 demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1350 logo">

**A pointe-pink ballet barre for your dance archive: scored pieces hang in chronological order as a programme, with rights and preservation gaps in plain sight.**

Family ARA 13xx (Culture, Memory & Future) · Python 3.12+, standard library only, zero dependencies · local & private

## What it does

Feed it archive items — recordings, notation, photo sets — each with choreographer, year, style, region, duration, format, condition (0–100), rights (`cleared`/`pending`/`unknown`), rarity (1–5) and themes. The curator:

- scores every item 0–100 with an auditable breakdown (condition 30, rarity 30, rights 20, historical depth 20);
- assembles a programme under your target minutes and piece limit, favouring style/theme diversity and your preferred styles/themes, optionally restricted to cleared rights;
- orders the programme chronologically and adds an era context note per piece (what that period's recordings demand);
- reports archive shape by style, region and decade, a rights summary, preservation priorities (urgent/soon/stable) and explicit gaps — missing styles, uncleared rights in the programme, fragile items, an under-filled programme.

The web page hangs the programme from a ballet barre on ribbons, oldest to newest. The interface is fully trilingual — **English (default), Português, Español** — with a visible selector and the preference saved in `localStorage`.

## Demo (offline, deterministic, fictional)

```console
$ ./bin/ara1350 demo
ARA 1350 · Dance Curator — demo (fictional archive, offline)
Archive: 8 items · programme 65.0 of 75.0 target minutes · 6 pieces, chronological

Programme:
  1938 · Harbour Reel (folk, North) — 9.0 min, score 56.1/100, rights unknown, preservation urgent
  1962 · Studio Études (ballet, Capital) — 14.0 min, score 70.3/100, rights cleared, preservation stable
  1994 · Pointe & Ribbon (ballet, Capital) — 11.0 min, score 62.5/100, rights cleared, preservation stable
  2008 · Riverbed Duet (contemporary, Riverlands) — 13.0 min, score 68.9/100, rights cleared, preservation stable
  2016 · Carnival Steps (street, North) — 8.0 min, score 62.8/100, rights cleared, preservation stable
  2023 · Tide Line (contemporary, Riverlands) — 10.0 min, score 56.2/100, rights cleared, preservation stable
```

![ARA 1350 interface](assets/print.png)

![Programme scores chart](assets/grafico.svg)

## Run it

```console
./bin/ara1350 demo                              # offline demo
./bin/ara1350 curate exemplo/acervo.json        # curate your archive (--json for JSON)
./bin/ara1350 grafico assets/grafico.svg        # deterministic programme chart
./bin/ara1350 serve                             # http://127.0.0.1:13500/
make check                                      # tests + chart diff + demo + example
```

Input JSON: `{items:[{id,title,choreographer?,year,style,region?,durationMin,format?,condition,rights,rarity,themes?[]}], targetMinutes?, maxItems?, onlyClearedRights?, preferredStyles?, preferredThemes?}` — see `exemplo/acervo.json`.

## Local API

| Route | What |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1350","porta":13500}` |
| `GET /api/demo` | the demo curation as JSON |
| `POST /api/curate` | curate an archive (JSON body) |

## Tests

```console
python3 -m unittest discover -s tests -v   # or: make test
```

Selection within budget and in chronological order, cleared-rights filtering, score breakdown, validation, deterministic demo/chart, local HTTP API, and trilingual coverage: identical EN/PT/ES dictionary keys, selector + `localStorage` + English default in the served HTML, and the three READMEs linking each other.

## Privacy

Local and private by design: the server binds only to `127.0.0.1:13500`, there are no external requests, no CDN, no telemetry and no dependencies — only the Python standard library. Your archive metadata never leaves this machine.

## Honest limits

Scores are a curatorial heuristic over the metadata you type. The curator watches no video, verifies no condition, clears no rights and replaces no archivist, conservator or rights holder. Era notes are orientation, not scholarship; clear rights with the actual holders before any public screening.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
