#!/usr/bin/env python3
"""Baut aus den Rohdaten eines Abgleichs data/programm.json (items) und das
kompakte Format für die Claude-App (meta/programm).

Aufruf:  python3 tools/build_programm.py ROHDATEN_ORDNER VON BIS "Notiz"
         (VON/BIS als MMDD, z. B. 1205 1216)

Rohdaten: eine Datei pro Kino, Dateiname = Kinoname + .tsv, z. B. "Savoy.tsv".
Zeilenformat:  Titel<TAB>MMDD HHMM FASSUNG [AUSLASTUNG%];MMDD HHMM ...
FASSUNG = DF | OmU | OV | leer. Kinder-/Schulvorstellungen vorher weglassen.
"""
import json, sys, pathlib, datetime

src, von, bis, note = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
year = datetime.date.today().year
V = ["", "DF", "OmU", "OV"]
items = []
for f in sorted(pathlib.Path(src).glob("*.tsv")):
    cinema = f.stem
    for line in f.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        title, shows = line.split("\t")
        for s in shows.split(";"):
            p = s.split()
            md, hm = p[0], p[1]
            wrap = von > bis  # Jahreswechsel, z. B. 1223 → 0105
            if not ((von <= md <= bis) if not wrap else (md >= von or md <= bis)):
                continue
            v = p[2] if len(p) > 2 and p[2] in V else ""
            x = {"title": title.strip(), "cinema": cinema, "date": f"{year + (1 if md < von else 0)}-{md[:2]}-{md[2:]}",
                 "time": f"{hm[:2]}:{hm[2:]}", "version": v}
            if len(p) > 3 and p[3].isdigit():
                x["load"] = int(p[3])
            items.append(x)

items.sort(key=lambda x: (x["date"], x["time"], x["cinema"]))
seen, uniq = set(), []
for x in items:
    k = (x["title"], x["cinema"], x["date"], x["time"])
    if k not in seen:
        seen.add(k); uniq.append(x)

T, C, r = [], [], []
for x in uniq:
    if x["title"] not in T: T.append(x["title"])
    if x["cinema"] not in C: C.append(x["cinema"])
    r.append(f'{T.index(x["title"])},{C.index(x["cinema"])},{x["date"][5:7]}{x["date"][8:]},{x["time"].replace(":","")},{V.index(x["version"])}')

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:00Z")
window = {"from": f"{year}-{von[:2]}-{von[2:]}", "to": f"{year + (1 if bis < von else 0)}-{bis[:2]}-{bis[2:]}"}
compact = {"updatedAt": now, "window": window, "year": year, "note": note, "t": T, "c": C, "v": V, "r": ";".join(r)}
pathlib.Path(src, "compact.json").write_text(json.dumps(compact, ensure_ascii=False))

repo = pathlib.Path(__file__).resolve().parent.parent
pj = repo / "data" / "programm.json"
d = json.loads(pj.read_text())
d.update(items=uniq, updatedAt=now, window=window, note=note)
pj.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(f"{len(uniq)} Vorstellungen, {len(T)} Titel, {len(C)} Kinos -> {pj} und {src}/compact.json")
