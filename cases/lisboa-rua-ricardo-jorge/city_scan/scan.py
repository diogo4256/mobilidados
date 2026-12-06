"""Run the repository's area scan over the whole of Lisbon, with the case's own parameters, buses only.

Usage, from the repository root: uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/scan.py <raw dir> <out dir>
"""

import json
import sys
import time
from pathlib import Path

import numpy as np
import shapely
from shapely.ops import linemerge, unary_union

from mobilidados import area_scan, geometry
from mobilidados.arcgis import to_line
from mobilidados.config import Case
from mobilidados.gtfs import Feed

raw, out = Path(sys.argv[1]), Path(sys.argv[2])
case = Case.load("cases/lisboa-rua-ricardo-jorge")
cfg = case.config
a, t = cfg.area_scan, cfg.transit
roles = cfg.cartography.roles()
carto = json.loads((raw / "cartography.json").read_text())
polys = geometry.classed_polygons(carto["features"], cfg.cartography.class_field, roles["road"] | roles["parking"])
bad = sum(1 for _, g in polys if not g.is_valid)
polys = [(c, g if g.is_valid else g.buffer(0)) for c, g in polys]
print("invalid polygons repaired:", bad, flush=True)
parts = {}
for f in json.loads((raw / "axes.json").read_text())["features"]:
    if f.get("geometry"):
        parts.setdefault(f["attributes"][cfg.axes.name_field], []).append(to_line(f["geometry"]))
axes = [(k, v[0] if len(v) == 1 else linemerge(unary_union(v))) for k, v in sorted(parts.items())]
feed = Feed(raw / "carris_gtfs.zip")
b = shapely.bounds(np.array([g for _, g in polys]))
bbox = (b[:, 0].min(), b[:, 1].min(), b[:, 2].max(), b[:, 3].max())
t0 = time.time()
shapes, n_trips, route_of = area_scan.bus_shapes(feed, t.service_date, case.crs, bbox)
# buses only: routes ending in E are trams, funiculars and the Santa Justa lift
shapes = {k: v for k, v in shapes.items() if not route_of[k].endswith("E")}
print("polys", len(polys), "axes", len(axes), "shapes", len(shapes), "service day", t.service_date, flush=True)
st = area_scan.scan(axes, geometry.Profiler(polys), roles, shapes, n_trips, route_of, step=a.step_m)
st.to_csv(out / "city_stations.csv", index=False)
ranked = area_scan.rank_streets(st, a.step_m, a.threshold_m, a.reference_m, None, None)
ranked.to_csv(out / "city_streets.csv", index=False)
print("stations", len(st), "streets", len(ranked), round(time.time() - t0), "s", flush=True)
