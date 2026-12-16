# Moto3 — open data

Grand Prix calendars, results and session times for the Moto3 World Championship and its predecessor, the 125cc World Championship,
**1949 to the present**, in plain text and JSON. Public domain
(**CC0 1.0 Universal**): use it as you please, with no restrictions
whatsoever — including commercial use.

This repository is part of [Open Sports Data](https://github.com/open-sports-data),
an open home for sports calendars. It powers the
[Momentum](https://sportcal.github.io/) sports-calendar app, which
adds the value on top: the day and the time in your calendar, team
calendars, history and subscriptions. The data is the raw material;
the product is what is built on it.

The predecessor classes are **one competition** with the modern
class (500cc → MotoGP in 2002; 250cc → Moto2 in 2010; 125cc →
Moto3 in 2012), so all seasons live in this single repository,
with per-season round numbering.

## Contents

- `seasons/<year>.txt` — one plain-text file per season, the source
  of truth. Human-readable, one round block per Grand Prix.
- `json/<year>.json` — the same data as JSON, generated daily by a
  GitHub Action from the text files. **Do not edit the JSON by hand.**
- `results/<year>.json` — per-round classifications and championship
  standings (from Wikipedia, CC BY-SA, compiled into CC0 facts).
- `tools/txt2json.py` — the converter (Python, standard library only).
- `SOURCES.md` — where every fact comes from, per era, and the known
  gaps. `LICENSE` — the CC0 dedication.
