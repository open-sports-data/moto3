#!/usr/bin/env python3
"""Convert the plain-text season files (seasons/<year>.txt) to JSON
(json/<year>.json). Used by the daily GitHub Action and by
Momentum's sync. Only the standard library is used. Adapted from
open-sports-data/formula2's converter for the MotoGP family
(MotoGP / Moto2 / Moto3 repos share this tool; the competition is
passed with --competition).

Text format (see README.md):
  Round <n> | <Grand Prix> | <Circuit> | <City> | Country: <ISO>
            | Official: <official event name> | Class: <class label>
  YYYY-MM-DD HH:MM UTC | <Session display> [| Winner: <rider> | Team: <team>]
  YYYY-MM-DD TBD | <Session display> [| Winner: ... | Team: ...]

JSON per season:
  {"competition": "MotoGP", "season": <year>, "license": "CC0-1.0",
   "rounds": [{"round": n, "grand_prix": ..., "circuit": ...,
     "location": ..., "country": "ES", "official_name": ...,
     "class_label": "500cc",
     "sessions": [{"session": "FP1", "display": "Free Practice 1",
       "date": "YYYY-MM-DD", "time": "HH:MM"|null}, ...],
     "result": {"winner": ..., "team": ...}|null,
     "sprint_result": {"winner": ..., "team": ...}|null}]}

Usage: python3 tools/txt2json.py --competition MotoGP
       [--seasons-dir seasons] [--out-dir json]
"""
import argparse
import json
import os
import re
import sys

DISPLAY_TO_KIND = {
    "Free Practice 1": "FP1", "Free Practice 2": "FP2",
    "Free Practice 3": "FP3", "Free Practice 4": "FP4",
    "Free Practice": "FP", "Practice 1": "P1", "Practice 2": "P2",
    "Practice 3": "P3",
    "Qualifying": "Q", "Qualifying 1": "Q1", "Qualifying 2": "Q2",
    "Sprint Qualifying": "SQ", "Sprint": "SPRINT",
    "Warm Up": "WUP", "Race": "RACE",
    # "Practice" is class-dependent (PR in the motogp repo, P in
    # moto2/moto3); resolved in parse_season via the competition.
}


def parse_season(path, year, competition):
    display_to_kind = dict(DISPLAY_TO_KIND)
    display_to_kind["Practice"] = "PR" if competition == "MotoGP" \
        else "P"
    rounds = []
    cur = None
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("Round "):
                parts = [p.strip() for p in line.split("|")]
                n = int(parts[0].split()[1])
                gp, circuit = parts[1], parts[2]
                location, country, official, class_label = "", "", gp, ""
                for p in parts[3:]:
                    if p.startswith("Country:"):
                        country = p[len("Country:"):].strip()
                    elif p.startswith("Official:"):
                        official = p[len("Official:"):].strip()
                    elif p.startswith("Class:"):
                        class_label = p[len("Class:"):].strip()
                    elif not location:
                        location = p
                cur = {"round": n, "grand_prix": gp,
                       "circuit": circuit, "location": location,
                       "country": country, "official_name": official,
                       "class_label": class_label, "sessions": [],
                       "result": None, "sprint_result": None}
                rounds.append(cur)
                continue
            m = re.match(r"^(\d{4}-\d{2}-\d{2}) "
                         r"(?:(\d{2}:\d{2}) UTC|TBD) \| (.+)$", line)
            if not m:
                raise ValueError(f"{path}: cannot parse line: {line!r}")
            sdate, time, rest = m.group(1), m.group(2), m.group(3)
            fields = [f.strip() for f in rest.split("|")]
            display = fields[0]
            kind = display_to_kind.get(display)
            if kind is None:
                raise ValueError(f"{path}: unknown session {display!r}")
            session = {"session": kind, "display": display,
                       "date": sdate, "time": time}
            if "Approx" in fields:
                session["approx"] = True
            cur["sessions"].append(session)
            if len(fields) > 1:
                wm = re.match(r"Winner:\s*(.+)$", fields[1])
                tm = (re.match(r"Team:\s*(.*)$", fields[2])
                      if len(fields) > 2 else None)
                if wm:
                    res = {"winner": wm.group(1).strip(),
                           "team": tm.group(1).strip() if tm else ""}
                    session["result"] = res
                    if kind == "RACE":
                        cur["result"] = res
                    elif kind == "SPRINT":
                        cur["sprint_result"] = res
    for r in rounds:
        kinds = [s["session"] for s in r["sessions"]]
        if kinds.count("RACE") != 1:
            raise ValueError(f"{path}: round {r['round']} has "
                             f"{kinds.count('RACE')} race lines")
        if not r["sessions"]:
            raise ValueError(f"{path}: round {r['round']} has no sessions")
    return {"competition": competition, "season": year,
            "license": "CC0-1.0", "rounds": rounds}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--competition", required=True,
                    choices=["MotoGP", "Moto2", "Moto3"])
    ap.add_argument("--seasons-dir", default="seasons")
    ap.add_argument("--out-dir", default="json")
    args = ap.parse_args()
    base = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.dirname(base)  # tools/ -> repository root
    sdir = (args.seasons_dir if os.path.isabs(args.seasons_dir)
            else os.path.join(repo, args.seasons_dir))
    odir = (args.out_dir if os.path.isabs(args.out_dir)
            else os.path.join(repo, args.out_dir))
    os.makedirs(odir, exist_ok=True)
    total_rounds = total_sessions = 0
    for name in sorted(os.listdir(sdir)):
        if not name.endswith(".txt"):
            continue
        year = int(name[:-4])
        data = parse_season(os.path.join(sdir, name), year,
                            args.competition)
        out = os.path.join(odir, f"{year}.json")
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        total_rounds += len(data["rounds"])
        total_sessions += sum(len(r["sessions"]) for r in data["rounds"])
        print(f"{year}: {len(data['rounds'])} rounds -> {out}")
    print(f"OK: {total_rounds} rounds, {total_sessions} sessions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
