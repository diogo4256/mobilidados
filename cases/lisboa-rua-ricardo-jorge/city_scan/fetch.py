"""Fetch the whole-Lisbon inputs for the city scan, with the repository's own ArcGIS client.

Usage, from the repository root: uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/fetch.py <raw dir>
The raw files are not committed (see README.md for their sha256).
"""

import json
import sys
import time
import urllib.request
from pathlib import Path

from mobilidados import arcgis

out = Path(sys.argv[1])
ENV = (-9.235, 38.690, -9.085, 38.800)
W = "LAYER IN ('10010306_RuaAvenidaRotundaPracaLargoPasseio','10010307_Arruamentos','10100104_ParqueEstacionamentoArea')"
jobs = [
    ("axes", "https://gisbase.cm-lisboa.pt/arcgis/rest/services/MapaBase_WGS84/MapServer/79", "1=1"),
    ("cartography", "https://gisbase.cm-lisboa.pt/arcgis/rest/services/MapaBase_WGS84/MapServer/53", W),
]
for name, url, where in jobs:
    p = out / f"{name}.json"
    if p.exists():
        continue
    t0 = time.time()
    d = arcgis.query_layer(url, ENV, in_sr=4326, out_sr=3763, where=where)
    d["retrieved_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    d["envelope"] = ENV
    d["where"] = where
    d["url"] = url
    p.write_text(json.dumps(d, ensure_ascii=False))
    print(name, len(d["features"]), round(time.time() - t0), "s", flush=True)
g = out / "carris_gtfs.zip"
if not g.exists():
    urllib.request.urlretrieve("https://files.mobilitydatabase.org/mdb-2929/mdb-2929-202610200105/mdb-2929-202610200105.zip", g)
    print("gtfs", g.stat().st_size, flush=True)
