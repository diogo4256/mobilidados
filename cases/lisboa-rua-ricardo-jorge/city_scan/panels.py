"""One plan-view window per street, same scale, rotated so the street runs left to right.

Usage, from the repository root: uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/panels.py <raw dir> <dir with city_streets.csv and city_stations.csv> <out dir with verify.json>
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import shapely
from shapely import affinity
from shapely.geometry import LineString, box
from shapely.geometry.polygon import orient
from shapely.ops import linemerge, unary_union

from mobilidados import arcgis, geometry
from mobilidados.arcgis import to_line
from mobilidados.config import Case

raw, city, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
case = Case.load("cases/lisboa-rua-ricardo-jorge")
cfg = case.config
roles = cfg.cartography.roles()
W, H, PX = 80.0, 30.0, 4.5  # window in metres, pixels per metre
streets = pd.read_csv(city / "city_streets.csv")
b = streets[streets.buses_both_directions]
sel = b[b.free_width_median_m < 5.8].sort_values("free_width_median_m")
ver = {v["street"]: v for v in json.loads((out / "verify.json").read_text())}
polys = geometry.classed_polygons(
    json.loads((raw / "cartography.json").read_text())["features"], cfg.cartography.class_field, roles["road"] | roles["parking"]
)
polys = [(c, g if g.is_valid else g.buffer(0)) for c, g in polys]
prof = geometry.Profiler(polys)
parts = {}
for f in json.loads((raw / "axes.json").read_text())["features"]:
    n = f["attributes"][cfg.axes.name_field]
    if n in set(sel.street) and f.get("geometry"):
        parts.setdefault(n, []).append(to_line(f["geometry"]))
st = pd.read_csv(city / "city_stations.csv")
url = "https://gisbase.cm-lisboa.pt/arcgis/rest/services/MapaBase_WGS84/MapServer/53"
extra = sorted(roles["sidewalk"] | roles["plot"])
cache = out / "context"
cache.mkdir(exist_ok=True)
layer_of = {
    **dict.fromkeys(roles["road"], "road"),
    **dict.fromkeys(roles["parking"], "parking"),
    **dict.fromkeys(roles["sidewalk"], "sidewalk"),
    **dict.fromkeys(roles["plot"], "building"),
}
panels, shapes_rows = [], []
for k, r in enumerate(sel.itertuples()):
    g = st[st.street == r.street].dropna(subset=["free_width_m"])
    # centre: the middle of the longest run of consecutive stations (3 m apart) below two buses' width
    xy = g[["x", "y"]].values
    below = (g.free_width_m < 5.8).values
    brk = np.r_[True, np.hypot(*np.diff(xy, axis=0).T) > 4.5]
    best, run = (0, 0), None
    for i in range(len(g)):
        if below[i] and not brk[i] and run is not None:
            run = (run[0], i)
        elif below[i]:
            run = (i, i)
        else:
            run = None
        if run and run[1] - run[0] >= best[1] - best[0]:
            best = run
    c = g.iloc[(best[0] + best[1]) // 2]
    run_m = (best[1] - best[0] + 1) * 3
    p = shapely.Point(c.x, c.y)
    u = unary_union(parts[r.street])
    m = linemerge(u) if u.geom_type != "LineString" else u
    line = min(getattr(m, "geoms", [m]), key=lambda s_: s_.distance(p))
    loc = line.project(p)
    a = np.array(line.interpolate(max(loc - 5, 0)).coords[0])
    e = np.array(line.interpolate(min(loc + 5, line.length)).coords[0])
    tv = (e - a) / np.linalg.norm(e - a)
    if tv[0] < 0:
        tv = -tv
    nrm = (-tv[1], tv[0])
    ang = np.degrees(np.arctan2(tv[1], tv[0]))
    x, y = c.x, c.y
    win = affinity.rotate(box(x - W / 2, y - H / 2, x + W / 2, y + H / 2), ang, origin=(x, y))
    f = cache / f"{k:02d}.json"
    if not f.exists():
        bx = win.bounds
        d = arcgis.query_layer(url, bx, in_sr=3763, out_sr=3763, where="LAYER IN (" + ",".join(f"'{q}'" for q in extra) + ")")
        f.write_text(json.dumps(d))
    ctx = geometry.classed_polygons(json.loads(f.read_text())["features"], cfg.cartography.class_field, set(extra))
    allp = [(cl, gg if gg.is_valid else gg.buffer(0)) for cl, gg in ctx] + [(cl, gg) for cl, gg in polys if gg.intersects(win)]
    order = {"building": 0, "sidewalk": 1, "road": 2, "parking": 3}
    for cl, gg in sorted(allp, key=lambda t: order[layer_of[t[0]]]):
        clip = gg.intersection(win)
        if clip.is_empty:
            continue
        clip = affinity.rotate(affinity.translate(clip, -x, -y), -ang, origin=(0, 0))
        for poly in getattr(clip, "geoms", [clip]):
            if poly.geom_type != "Polygon" or poly.area < 0.05:
                continue
            poly = orient(poly.simplify(0.15), 1.0)

            def ring(cs):
                return "M" + "L".join(f"{(px + W / 2) * PX:.1f} {(H / 2 - py) * PX:.1f}" for px, py in cs[:-1]) + "Z"

            dd = ring(list(poly.exterior.coords)) + "".join(ring(list(i.coords)) for i in poly.interiors)
            shapes_rows.append({"slug": f"p{k:02d}", "layer": layer_of[cl], "d": dd})
    tr = LineString([(x - 15 * nrm[0], y - 15 * nrm[1]), (x + 15 * nrm[0], y + 15 * nrm[1])])
    road = prof.intervals(tr, x, y, nrm, roles["road"])
    free = next(((lo, hi) for lo, hi in road if lo - 0.3 <= 0 <= hi + 0.3))
    v = ver[r.street]
    panels.append(
        {
            "slug": f"p{k:02d}",
            "street": r.street,
            "width": round(free[1] - free[0], 2),
            "lo": round(free[0], 2),
            "hi": round(free[1], 2),
            "median": r.free_width_median_m,
            "both": int(r.pct_parking_both_sides),
            "one": v["parking_one_side_pct"],
            "routes": r.routes,
            "buses": int(r.buses_per_day),
            "run": run_m,
        }
    )
    print(panels[-1], flush=True)
(out / "panels.json").write_text(json.dumps({"panels": panels, "shapes": shapes_rows}, ensure_ascii=False))
print(len(shapes_rows), "shapes", sum(len(s["d"]) for s in shapes_rows), "chars")
