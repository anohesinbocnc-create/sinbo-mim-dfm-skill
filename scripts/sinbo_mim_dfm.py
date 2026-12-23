#!/usr/bin/env python3
"""
sinbo_mim_dfm.py — quick metal injection molding (MIM) DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_mim_dfm.py wall     --thickness 1.5
    python sinbo_mim_dfm.py draft    --depth 30
    python sinbo_mim_dfm.py shrink  --dim 50 --tol 0.1
    python sinbo_mim_dfm.py hole     --dia 2 --depth 5
    python sinbo_mim_dfm.py size     --l 80 --w 60 --h 40 --weight 45
    python sinbo_mim_dfm.py checklist
    python sinbo_mim_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# Wall range by feedstock (mm)
WALL = {
    "ss174": {"name": "17-4PH stainless", "typ": 1.5, "range": (0.8, 3.0)},
    "ss316": {"name": "316L stainless", "typ": 1.5, "range": (0.8, 3.0)},
    "ss420": {"name": "420 / 440C stainless", "typ": 1.5, "range": (0.8, 3.0)},
    "steel": {"name": "Low-alloy steel (4600/FN-08)", "typ": 1.5, "range": (0.8, 3.0)},
    "cu": {"name": "Copper alloy", "typ": 1.5, "range": (0.8, 3.0)},
    "w": {"name": "Tungsten / W-Cu", "typ": 1.5, "range": (1.0, 3.0)},
    "ti": {"name": "Ti-6Al-4V", "typ": 1.5, "range": (1.0, 3.0)},
}

ALIASES = {
    "ss174": "ss174", "17-4ph": "ss174", "17-4": "ss174", "174ph": "ss174",
    "ss316": "ss316", "316l": "ss316", "316": "ss316",
    "ss420": "ss420", "420": "ss420", "440c": "ss420", "440": "ss420",
    "steel": "steel", "4600": "steel", "fn-08": "steel", "low-alloy": "steel",
    "cu": "cu", "copper": "cu",
    "w": "w", "tungsten": "w", "w-cu": "w",
    "ti": "ti", "titanium": "ti", "ti64": "ti", "ti-6al-4v": "ti",
}

# dimension upper bound -> as-sintered tolerance ± mm
TOL_TABLE = [(25, 0.05), (50, 0.10), (100, 0.15), (float("inf"), 0.20)]

# typical MIM envelope (mm) and weight limit (g)
ENVELOPE = (100, 100, 100)
WEIGHT_LIMIT = 100.0

CHECKLIST = [
    ("MM-01", "Part size", "≤ 100 mm envelope; ≤ 100 g"),
    ("MM-02", "Wall thickness", "0.8–3.0 mm; uniform"),
    ("MM-03", "Draft angle", "≥ 1° per side"),
    ("MM-04", "Radii", "inside R ≥ 0.5× wall"),
    ("MM-05", "Ribs", "0.5–0.7× wall; height ≤ 3× wall"),
    ("MM-06", "Bosses", "boss wall 0.6–0.8× wall"),
    ("MM-07", "Cored holes", "depth ≤ 3× Ø; along mold direction"),
    ("MM-08", "Undercuts", "none — steel mold needs sliders"),
    ("MM-09", "Shrinkage", "1.5–2.5 % — compensate in mold"),
    ("MM-10", "Tolerance", "±0.1 mm typical; coining / machining for tight"),
    ("MM-11", "Feedstock", "17-4PH / 316L / 420 / copper / tungsten / titanium"),
    ("MM-12", "Secondary ops", "coining, machining, heat treat, plating"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _mat(m):
    key = (m or "ss174").strip().lower().replace(" ", "")
    if key not in ALIASES:
        raise SystemExit(f"unknown feedstock '{m}' (ss174, ss316, ss420, steel, cu, w, ti)")
    return ALIASES[key]


def wall(thickness, material="ss174"):
    mat = _mat(material)
    d = WALL[mat]
    lo, hi = d["range"]
    if thickness < lo:
        verdict = "too thin"
        warnings = [f"wall {thickness:g} mm < min {lo:g} mm for {mat} — fill / sinter risk"]
    elif thickness > hi:
        verdict = "too thick"
        warnings = [f"wall {thickness:g} mm > max {hi:g} mm for {mat} — slow sinter / warp"]
    else:
        verdict, warnings = "ok", []
    return {"material": mat, "name": d["name"], "thickness_mm": _r(thickness),
            "range_mm": [lo, hi], "typical_mm": d["typ"], "verdict": verdict,
            "warnings": warnings}


def draft(depth):
    if depth <= 0:
        raise SystemExit("depth must be > 0")
    return {"depth_mm": _r(depth, 1), "recommended_draft_deg": 1.0, "warnings": []}


def shrink(dim, tol=None, shrink_pct=2.0):
    if dim <= 0:
        raise SystemExit("dim must be > 0")
    s = float(shrink_pct) / 100.0
    allowance = dim * s
    out = {"dim_mm": _r(dim), "shrink_pct": _r(shrink_pct, 1),
           "shrink_allowance_mm": _r(allowance), "warnings": []}
    if tol is not None and tol < allowance:
        out["warnings"].append(
            f"±{tol:g} mm tighter than shrink allowance {allowance:g} mm "
            f"({shrink_pct:g} %) — compensate in mold; coining for tight dims")
    return out


def hole(dia, depth):
    if dia <= 0 or depth <= 0:
        raise SystemExit("dia and depth must be > 0")
    ratio = depth / dia
    if ratio > 4.0:
        verdict = "too deep"
        warnings = [f"hole depth/dia = {ratio:.1f} — > 4× core pin too long; drill after sinter"]
    elif ratio > 2.0:
        verdict = "caution"
        warnings = [f"hole depth/dia = {ratio:.1f} — above 2×D, core pin wear risk"]
    else:
        verdict, warnings = "ok", []
    if dia < 1.5:
        verdict = "too small" if verdict == "ok" else verdict
        warnings.append("￘ < 1.5 mm below min cored hole — may not form")
    return {"dia_mm": _r(dia), "depth_mm": _r(depth), "ratio": _r(ratio, 1),
            "verdict": verdict, "warnings": warnings}


def size(l, w, h, weight=None):
    if l <= 0 or w <= 0 or h <= 0:
        raise SystemExit("l, w, h must be > 0")
    el, ew, eh = ENVELOPE
    warnings = []
    if l > el or w > ew or h > eh:
        warnings.append(f"part {l:g}×{w:g}×{h:g} mm exceeds typical MIM envelope {el:g}×{ew:g}×{eh:g} mm")
    if weight is not None and weight > WEIGHT_LIMIT:
        warnings.append(f"weight {weight:g} g > typical {WEIGHT_LIMIT:g} g limit")
    return {"part_lwh_mm": [_r(l, 1), _r(w, 1), _r(h, 1)],
            "envelope_mm": list(ENVELOPE), "weight_g": _r(weight) if weight else None,
            "fits": not warnings, "warnings": warnings}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_mim_dfm.py",
                                description="Sinbo Precision — MIM DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("wall", "wall thickness vs feedstock range")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--material", default="ss174")

    s = add("draft", "recommended draft angle")
    s.add_argument("--depth", type=float, required=True)

    s = add("shrink", "shrinkage allowance for a dimension")
    s.add_argument("--dim", type=float, required=True)
    s.add_argument("--tol", type=float, default=None)
    s.add_argument("--shrink-pct", type=float, default=2.0, help="shrink %, e.g. 2.0")

    s = add("hole", "cored hole depth/dia")
    s.add_argument("--dia", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)

    s = add("size", "part size vs MIM envelope")
    s.add_argument("--l", type=float, required=True)
    s.add_argument("--w", type=float, required=True)
    s.add_argument("--h", type=float, required=True)
    s.add_argument("--weight", type=float, default=None)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    if args.cmd == "wall":
        r = wall(args.thickness, args.material)
        txt = f"{r['name']} · wall {r['thickness_mm']:g} mm → {r['verdict'].upper()} (range {r['range_mm'][0]:g}–{r['range_mm'][1]:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "draft":
        r = draft(args.depth)
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(f"depth {r['depth_mm']:g} mm → draft ≥ {r['recommended_draft_deg']:g}° per side")
        return 0

    if args.cmd == "shrink":
        r = shrink(args.dim, args.tol, args.shrink_pct)
        txt = f"{r['dim_mm']:g} mm @ {r['shrink_pct']:g} % shrink → allowance {r['shrink_allowance_mm']:g} mm"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "hole":
        r = hole(args.dia, args.depth)
        txt = f"￘{r['dia_mm']:g} × {r['depth_mm']:g} deep → ratio {r['ratio']:g}× → {r['verdict'].upper()}"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "size":
        r = size(args.l, args.w, args.h, args.weight)
        txt = f"part {r['part_lwh_mm'][0]:g}×{r['part_lwh_mm'][1]:g}×{r['part_lwh_mm'][2]:g} mm → "
        txt += "fits envelope" if r["fits"] else "exceeds envelope"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<24} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo MIM quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"wall": WALL, "envelope_mm": list(ENVELOPE),
                          "weight_limit_g": WEIGHT_LIMIT, "tol_table": TOL_TABLE[:-1]}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())