#!/usr/bin/env python3
"""Télécharge les radars fixes d'OpenStreetMap, un fichier par pays, dans radars/.

Lancé par le workflow GitHub « Mise à jour des radars » (bouton de la page,
bouton « Run workflow » sur GitHub, ou chaque lundi). Seule la bibliothèque
standard de Python est utilisée.

L'Allemagne et la Suisse sont exclues : les alertes radars y sont interdites
au volant, la page ne doit donc jamais en contenir.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

COUNTRIES = ["FR", "BE", "LU", "ES", "IT", "PT", "AD", "MC"]
SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
]
OUT = Path(__file__).resolve().parent.parent / "radars"


def query(cc: str) -> list:
    q = (
        "[out:json][timeout:180];"
        f'area["ISO3166-1"="{cc}"]["admin_level"="2"]->.a;'
        'node["highway"="speed_camera"](area.a);'
        "out body;"
    )
    body = urllib.parse.urlencode({"data": q}).encode()
    last_error = None
    for attempt in range(2):
        for url in SERVERS:
            try:
                req = urllib.request.Request(url, data=body, headers={"User-Agent": "radars-update/1.0"})
                with urllib.request.urlopen(req, timeout=200) as res:
                    data = json.load(res)
                return data.get("elements", [])
            except Exception as e:  # serveur occupé, coupure réseau...
                last_error = e
                print(f"  {cc} : échec sur {url} ({e}), nouvel essai…", flush=True)
                time.sleep(10)
    raise RuntimeError(f"{cc} : impossible de joindre Overpass ({last_error})")


def maxspeed(tags: dict) -> int:
    raw = str(tags.get("maxspeed", ""))
    try:
        n = int(raw.split()[0])
    except (ValueError, IndexError):
        return 0
    return round(n * 1.609) if "mph" in raw else n


def main() -> int:
    OUT.mkdir(exist_ok=True)
    index_path = OUT / "index.json"
    index = json.loads(index_path.read_text()) if index_path.exists() else {"countries": {}}
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    ok = 0
    for cc in COUNTRIES:
        print(f"{cc} : téléchargement…", flush=True)
        try:
            nodes = query(cc)
        except RuntimeError as e:
            print(f"  {e} : on garde l'ancien fichier.")
            continue
        cams = sorted(
            [round(n["lat"], 5), round(n["lon"], 5), maxspeed(n.get("tags", {})), n["id"]]
            for n in nodes
            if n.get("type") == "node" and "lat" in n
        )
        if not cams:
            print(f"  {cc} : aucun radar reçu, on garde l'ancien fichier.")
            continue
        doc = {"country": cc, "updated": today, "source": "© contributeurs OpenStreetMap, ODbL",
               "fields": ["lat", "lng", "maxspeed", "osm_id"], "cameras": cams}
        (OUT / f"{cc}.json").write_text(json.dumps(doc, separators=(",", ":")))
        index["countries"][cc] = {"count": len(cams), "updated": today}
        print(f"  {cc} : {len(cams)} radars.", flush=True)
        ok += 1
        time.sleep(10)  # rester poli avec le serveur Overpass
    index["updated"] = today
    for cc in ("DE", "CH"):  # jamais de données pour ces deux pays
        index["countries"].pop(cc, None)
        (OUT / f"{cc}.json").unlink(missing_ok=True)
    index_path.write_text(json.dumps(index, indent=1, sort_keys=True))
    print(f"Terminé : {ok}/{len(COUNTRIES)} pays mis à jour.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
