#!/usr/bin/env python3
"""Régénère assets/lignes.json : les gares reliées par un train direct.

    python3 maj-lignes.py

Sources : horaires SNCF (GTFS, TER, TGV et Intercités) et trains suivis aujourd'hui
(Train Nomade), seule source ici pour les Transilien. À lancer plutôt en fin de journée.
"""
import csv, io, json, re, tempfile, urllib.request, zipfile
from collections import defaultdict
from itertools import combinations
from pathlib import Path

GTFS = "https://eu.ftp.opendatasoft.com/sncf/plandata/Export_OpenData_SNCF_GTFS_NewTripId.zip"
DIRECT = "https://api.trainnomade.fr/sncf.json"
ASSETS = Path(__file__).resolve().parent / "assets"
RAIL = {"0", "2"}  # tram-train et train ; les autocars (3) ne sont pas suivis par la page


def ouvrir(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "maj-lignes"}), timeout=120)


def dessertes_gtfs():
    with tempfile.TemporaryFile() as f:
        with ouvrir(GTFS) as r:
            while bloc := r.read(1 << 20):
                f.write(bloc)
        with zipfile.ZipFile(f) as z:
            lire = lambda nom: csv.DictReader(io.TextIOWrapper(z.open(nom), "utf-8-sig"))
            routes = {r["route_id"] for r in lire("routes.txt") if r["route_type"] in RAIL}
            trains = {t["trip_id"] for t in lire("trips.txt") if t["route_id"] in routes}
            arrets = defaultdict(list)
            for a in lire("stop_times.txt"):
                code = re.search(r"\d{8}$", a["stop_id"])
                # des cars TER sont aussi rattachés à des lignes de train : « StopPoint:OCECar TER-… »
                if code and a["trip_id"] in trains and ":OCECar " not in a["stop_id"]:
                    arrets[a["trip_id"]].append((int(a["stop_sequence"]), code[0]))
    return {tuple(code for _, code in sorted(v)) for v in arrets.values()}


def dessertes_direct():
    with ouvrir(DIRECT) as r:
        return {tuple(str(a["s"]) for a in t["ar"]) for t in json.load(r)["trains"].values()}


noms = json.loads((ASSETS / "gares.json").read_text("utf-8"))
gtfs, direct = dessertes_gtfs(), dessertes_direct()
if len(gtfs) < 1000 or not direct:
    raise SystemExit("Données incomplètes : assets/lignes.json n'a pas été modifié.")

# Une desserte n'est gardée que si elle relie au moins deux gares qui ne l'étaient pas encore.
reliees, lignes = set(), []
for d in sorted(gtfs | direct, key=lambda d: (-len(d), d)):
    d = list(dict.fromkeys(c for c in d if c in noms))
    paires = set(combinations(sorted(d), 2))
    if not paires <= reliees:
        reliees |= paires
        lignes.append(d)

gares = sorted({c for d in lignes for c in d})
rang = {c: i for i, c in enumerate(gares)}
texte = json.dumps({"gares": gares, "lignes": [[rang[c] for c in d] for d in lignes]}, separators=(",", ":"))
(ASSETS / "lignes.json").write_text(texte + "\n", "utf-8")
print(f"assets/lignes.json : {len(gares)} gares, {len(lignes)} dessertes, {len(reliees)} liaisons, {len(texte) // 1000} ko")
