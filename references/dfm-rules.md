# Sinbo Precision — Metal Injection Molding (MIM) DFM Rule Book

Rule IDs `MM-01` … `MM-14`. Shop defaults for metal injection molding (feedstock
injection → debind → sinter). Confirm with the MIM shop: feedstock, binder and
sintering profile change wall, shrink and tolerance.

**Severity scale:** `BLOCKER` = cannot sinter / mold / too large ·
`WARNING` = warp, crack, tolerance not achievable · `NOTE` = suggestion.

---

### MM-01 — Part size and weight

- Typical MIM part: **≤ 100 mm** envelope, **≤ 100 g** (many shops: 20–50 g typical).
- Larger parts are possible but distortion and tooling cost rise sharply.
- **Fix:** split large parts; or choose die casting / CNC / PM instead.

### MM-02 — Wall thickness

| Feedstock | Typical wall (mm) | Range |
|---|---|---|
| Stainless (17-4PH, 316L) | 1.5 | 0.8–3.0 |
| Low-alloy steel | 1.5 | 0.8–3.0 |
| Copper | 1.5 | 0.8–3.0 |
| Tungsten / heavy alloys | 1.5 | 1.0–3.0 |
| Titanium | 1.5 | 1.0–3.0 |

- Walls below ~0.8 mm may not fill or distort; thick walls sinter slowly and warp.
- Keep wall variation ≤ 25 %.
- **Fix:** thicken to datasheet range; ribs instead of thick sections.

### MM-03 — Draft angle

- ≥ **1°** per side (sinter shrinkage helps release, but the steel mold still needs draft).
- Deep draws: more draft.
- **Fix:** add 1–2° draft.

### MM-04 — Radii

- Inside corner radius **≥ 0.5× wall** (stress + fill + sinter).
- Sharp corners crack during debind / sinter.
- **Fix:** fillet everything.

### MM-05 — Ribs

- Rib thickness **0.5–0.7× wall**; height ≤ 3× wall; spacing ≥ 2× rib thickness.
- Ribs stiffen without thickening the wall.
- **Fix:** reduce rib thickness.

### MM-06 — Bosses

- Boss wall **0.6–0.8× wall**; base fillet; draft.
- Tall bosses distort during sinter.
- **Fix:** hollow / shorten bosses.

### MM-07 — Cored holes

- Holes formed by core pins — along the mold direction.
- Depth **≤ 3× Ø**; deeper → drill after sintering.
- Min cored hole Ø ~ 1.5 mm.
- **Fix:** keep hole depth ≤ 3×Ø or drill after.

### MM-08 — Undercuts

- The mold is **steel** — undercuts need sliders (cost).
- Avoid with redesign or accept the slider cost.
- **Fix:** move feature to the parting line or machine after.

### MM-09 — Shrinkage

- MIM shrinkage is **1.5–2.5 %** (varies by feedstock and sinter profile).
- A 50 mm dimension at 2 % → 1.0 mm shrink → compensate in the mold.
- Shrinkage is anisotropic (more along the pressing direction) → the shop
  compensates with a shrink factor; design nominal.
- **Fix:** state critical dims; let the shop compensate; coining for tight dims.

### MM-10 — Tolerance

| Dimension | Typical as-sintered |
|---|---|
| ≤ 25 mm | ±0.05 mm |
| 25–50 mm | ±0.10 mm |
| 50–100 mm | ±0.15 mm |
| > 100 mm | ±0.20 mm |

- Tighter tolerances → **coining** (repressing after sinter) or **post-machining**.
- **Fix:** state which features need coining / machining; don't over-tolerance.

### MM-11 — Feedstock selection

| Material | Typical use | Notes |
|---|---|---|
| 17-4PH stainless | high strength, corrosion | most common MIM stainless |
| 316L stainless | corrosion, medical | lower strength than 17-4PH |
| 420 / 440C stainless | wear, hardness | heat treatable |
| Low-alloy steel (e.g. FN-08, 4600) | strength, magnetic | cheaper than stainless |
| Copper / Cu alloys | electrical, thermal | heavy, conductive |
| Tungsten / W-Cu | weight, radiation shielding | very heavy |
| Titanium (Ti-6Al-4V) | aerospace, medical | expensive, reactive |

**Pick by function:** strength / corrosion / wear / electrical / weight / medical.

### MM-12 — Secondary operations

- **Coining**: re-press after sinter for tight tolerances / flatness.
- **Machining**: bores, threads, fits (after sinter).
- **Heat treatment**: H900 for 17-4PH etc.
- **Plating / passivation**: surface finish.
- **Fix:** specify which features need secondary ops (cost).

### MM-13 — Surface finish

- As-sintered: matte, Ra ~3–6 µm (green machining marks may show).
- Better finish: coining, machining, polishing.
- Plating needs a smooth base; passivation for stainless.
- **Fix:** state cosmetic vs functional faces.

### MM-14 — Cost notes

MIM cost = **mold** + **feedstock** + **debind/sinter** + **secondary**:

1. Mold (steel, high NRE).
2. Feedstock: powder + binder (per part weight).
3. Debinding + sintering: furnace time (wall thickness dominates).
4. Secondary: coining, machining, heat treat, plating.
5. Quantity: mold amortised; pays off ~1,000–5,000 pcs.

**When MIM wins:** small complex metal parts at 1,000–1,000,000 pcs; shapes too
complex for PM, too costly to CNC at volume.
**When it loses:** large parts, simple near-net shapes (PM cheaper), very tight
tolerance without coining, low volume (CNC cheaper).

> AI生成
