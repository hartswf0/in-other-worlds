# Leonidas 300 · four swarm prompts, side by side

This folder holds three generations of the Leonidas 300 conductor prompt for Up Back, and **Spartan 300**, a general form of it for any work. Spartan 300 was drawn from a research pass on the actual Thermopylae force. Everything here can be read, played and compared.

**Open [`index.html`](index.html)** (no build step; it works from disk or from GitHub Pages). On that page you can:

- play any prompt from start to finish, or play one facet (for example, *Return pass*) in all four prompts back to back
- read the thirteen facets side by side, with a word diff between any two prompts
- see where each of the 100 cards came from, and how its video and test changed across the generations
- compare the same work order (observer, builder or critic) as each kit writes it

**If you can run only one, paste [`LEONIDAS.md`](LEONIDAS.md).** It is a single prompt of about 5,000 tokens. It keeps one front line of three workers on the first playable minute. The 100 cards wait as a reserve roster, and a card is opened, one 60-second window at a time, only when the game breaks unexpectedly or opens a new possibility. The default budget is 3 live workers and 8 calls, against 300 orders in each kit. Rebuild it with `python3 tools/single.py`.

**For mechanisms and product engineering, paste [`LEONIDAS-FORGE.md`](LEONIDAS-FORGE.md).** It keeps the same small front line. It adds a ladder of truth (assumed → proved over the model in AnTT → checked on the file in Rattle → simulated → built), a theorem table with a falsifier for every theorem, and reserve cards that point to sources. Its loaded mission is a buildable LEGO gumball machine proved with [Rattle](https://github.com/anthropics/rattle). To aim it at another mechanism, rewrite only its mission block.

Start with [COMPARISON.md](COMPARISON.md) for the written comparison and the recommendation for the next run.

## Layout

| Path | What it is |
|---|---|
| `prompts/v1-up-back/` | **Leonidas-Dispatch.zip**, as delivered: *Who gets the last wheel?* `dispatch.py` validates receipts. |
| `prompts/v2-second-impact/` | **Leonidas-Swarm.zip**, as delivered: *Second Impact*, with A/B source pairs, the pilot gate and `pilot.yaml`. |
| `prompts/v3-create-to-demolish/` | The pasted **Create to Demolish** directive (`directive.md`) and its 100-card register (`register.md`), both verbatim, plus `cards.json` and `jobs.jsonl` parsed from them. |
| `prompts/universal/SPARTAN-300.md` | The general swarm prompt. Fill its `{{SLOTS}}` by hand or with `muster.py`. |
| `research/thermopylae.md` | The research brief: force, units, site, path, dismissal, ledger and myths, cited to Herodotus book and chapter. |
| `compare/` | `metrics.md`, `card-matrix.csv`, and `data.json`/`data.js` (the page reads these). |
| `audio/` | One MP3 per prompt facet, plus `<gen>-full.mp3` for each whole prompt. All read offline by the same Piper voice. |
| `examples/` | Spartan 300 filled for Up Back (100 cards), and for a checkout flow that must charge exactly once on a bad network (6 cards). |
| `tools/` | `build.py` (derive everything), `speak.py` (voice it), `muster.py` (run any swarm), `mdblocks.py`. |
| `tests/` | `python3 -m unittest discover -s tests` |

## Use Spartan 300 for something new

1. Copy `examples/checkout.brief.json` and fill in the slots: objective, target, done-when, the pointing question, the first move, the first trial, the interface, the contract, the bypass the path guard blocks, four scenarios and the deliverables.
2. Write your cards as a JSON list. Each card needs `id`, `company`, `title` and `url`, and can add `by`, `cue`, `sample`, `question` and `test`. A card can be a video, a paper, a bug report or a page.
3. Run:

```bash
python3 tools/muster.py prompt my.brief.json my.cards.json > my.prompt.md
```

```bash
python3 tools/muster.py orders my.brief.json my.cards.json > my.orders.jsonl
```

```bash
python3 tools/muster.py next my.brief.json my.cards.json --receipts receipts --wave 4
```

```bash
python3 tools/muster.py check my.brief.json my.cards.json --receipts receipts
```

```bash
python3 tools/muster.py ledger my.brief.json my.cards.json --receipts receipts > ledger.csv
```

`muster.py` prints and checks files only. It never calls a model, the network or a paid API. Give each order's `prompt` to a separate worker. Save each worker's return as `receipts/L-###.json`, with all values as strings.

## Rebuild

```bash
python3 tools/build.py
```

```bash
python3 tools/speak.py --piper path/to/piper --voice en_US-ryan-high.onnx
```

`speak.py`'s docstring has the Piper install and voice download. Clips whose text has not changed are skipped.

## Honesty notes

- No source video was watched to make this repo. A card's samples, questions and tests are leads and design proposals, as each kit says.
- The kits' own tools run unchanged. `prompts/v1-up-back/dispatch.py check` reports 300 orders and 100 ready, and `prompts/v2-second-impact/dispatch.py --ready --jsonl` emits the 10 pilot observers.
- The research brief marks the claims it could not verify. Read it before you quote it.
