"""Case by case: for each of the 14 streets, routes by direction and their offset from the axis, parking on each side.

Usage, from the repository root: uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/verify.py <raw dir> <dir with city_streets.csv and city_stations.csv> <out dir>
"""

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import shapely
from shapely.geometry import LineString
from shapely.ops import linemerge, unary_union

from mobilidados import area_scan, geometry
from mobilidados.arcgis import to_line
from mobilidados.config import Case
from mobilidados.geometry import MIN_STRIP_M
from mobilidados.gtfs import Feed

raw, city, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
case = Case.load("cases/lisboa-rua-ricardo-jorge")
cfg = case.config
roles = cfg.cartography.roles()
streets = pd.read_csv(city / "city_streets.csv")
b = streets[streets.buses_both_directions]
names = b[b.free_width_median_m < 5.8].sort_values("free_width_median_m").street.tolist()
polys = geometry.classed_polygons(
    json.loads((raw / "cartography.json").read_text())["features"], cfg.cartography.class_field, roles["road"] | roles["parking"]
)
polys = [(c, g if g.is_valid else g.buffer(0)) for c, g in polys]
prof = geometry.Profiler(polys)
parts = {}
for f in json.loads((raw / "axes.json").read_text())["features"]:
    n = f["attributes"][cfg.axes.name_field]
    if n in names and f.get("geometry"):
        parts.setdefault(n, []).append(to_line(f["geometry"]))
feed = Feed(raw / "carris_gtfs.zip")
shapes, n_trips, route_of = area_scan.bus_shapes(feed, cfg.transit.service_date, case.crs, (-1e7, -1e7, 1e7, 1e7))
shapes = {k: v for k, v in shapes.items() if not route_of[k].endswith("E")}
st = pd.read_csv(city / "city_stations.csv")
st = st[st.street.isin(names)]
res = []
for name in names:
    g = st[st.street == name]
    u = unary_union(parts[name])
    m = linemerge(u) if u.geom_type != "LineString" else u
    segs = list(getattr(m, "geoms", [m]))
    pts = shapely.points(g[["x", "y"]].values)
    dirinfo = {}  # route -> {sign: [offsets]}
    left_any = right_any = 0
    one_side = 0
    for p in pts:
        line = min(segs, key=lambda s_: s_.distance(p))
        loc = line.project(p)
        a = np.array(line.interpolate(max(loc - 1, 0)).coords[0])
        c = np.array(line.interpolate(min(loc + 1, line.length)).coords[0])
        tv = (c - a) / np.linalg.norm(c - a)
        nrm = (-tv[1], tv[0])
        for sid, ln in shapes.items():
            d = ln.distance(p)
            if d > 10:
                continue
            l2 = ln.project(p)
            u = np.array(ln.interpolate(l2 + 1).coords[0]) - np.array(ln.interpolate(l2 - 1).coords[0])
            u = u / max(np.linalg.norm(u), 1e-9)
            cc = float(u @ tv)
            if abs(cc) < math.cos(math.radians(30)):
                continue
            q = np.array(ln.interpolate(l2).coords[0])
            off = float((q - np.array(p.coords[0])) @ np.array(nrm))
            dirinfo.setdefault(route_of[sid], {}).setdefault(int(np.sign(cc)), []).append(off)
        x, y = p.coords[0]
        tr = LineString([(x - 15 * nrm[0], y - 15 * nrm[1]), (x + 15 * nrm[0], y + 15 * nrm[1])])
        road = prof.intervals(tr, x, y, nrm, roles["road"])
        park = [(lo, hi) for lo, hi in prof.intervals(tr, x, y, nrm, roles["parking"]) if hi - lo > MIN_STRIP_M]
        free = next(((lo, hi) for lo, hi in road if lo - 0.3 <= 0 <= hi + 0.3), None)
        if free:
            L = any(abs(lo - free[1]) <= 0.3 for lo, _ in park)
            R = any(abs(hi - free[0]) <= 0.3 for _, hi in park)
            left_any += L
            right_any += R
            one_side += L != R
    routes = {rt: {s: (len(v), round(float(np.median(v)), 1)) for s, v in dd.items()} for rt, dd in sorted(dirinfo.items())}
    res.append(
        {
            "street": name,
            "stations": len(g),
            "routes": routes,
            "parking_left_pct": round(100 * left_any / len(g)),
            "parking_right_pct": round(100 * right_any / len(g)),
            "parking_one_side_pct": round(100 * one_side / len(g)),
        }
    )
    print(json.dumps(res[-1], ensure_ascii=False), flush=True)
(out / "verify.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
