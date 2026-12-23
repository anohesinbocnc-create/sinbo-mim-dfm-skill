# Example — Sinbo MIM review

**Input prompt:** "Review this MIM part: 17-4PH stainless, wall 0.5 mm, Ø2 × 10 mm cored hole,
50 mm dimension with ±0.1 mm tolerance, part size 150 × 60 × 40 mm, 10,000 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_mim_dfm.py wall --thickness 0.5
17-4PH stainless · wall 0.5 mm → TOO THIN (range 0.8–3)
WARNING: wall 0.5 mm < min 0.8 mm for ss174 — fill / sinter risk

$ python3 scripts/sinbo_mim_dfm.py hole --dia 2 --depth 10
￘2 × 10 deep → ratio 5× → TOO DEEP
WARNING: hole depth/dia = 5.0 — > 4× core pin too long; drill after sinter

$ python3 scripts/sinbo_mim_dfm.py shrink --dim 50 --tol 0.1
50 mm @ 2 % shrink → allowance 1 mm
WARNING: ±0.1 mm tighter than shrink allowance 1 mm (2 %) — compensate in mold; coining for tight dims

$ python3 scripts/sinbo_mim_dfm.py size --l 150 --w 60 --h 40
part 150×60×40 mm → exceeds envelope
WARNING: part 150×60×40 mm exceeds typical MIM envelope 100×100×100 mm
```

**Output**

## Sinbo MIM review — part

Material: 17-4PH | Qty: 10,000 | Process: MIM | Shrink: 2.0 %
Verdict: **FIX BEFORE MOLD**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | MM-01 | Part 150 mm exceeds the typical 100 × 100 × 100 mm MIM envelope | Split the part or choose CNC / die casting |
| 2 | BLOCKER | MM-02 | Wall 0.5 mm below the 0.8 mm MIM minimum | Thicken to ≥ 0.8 mm |
| 3 | WARNING | MM-07 | Ø2 × 10 mm hole (5×D) → core pin too long | Keep ≤ 4×D (8 mm) or drill after sintering |
| 4 | WARNING | MM-09 | 50 mm dim ±0.1 tighter than 2 % shrink (1.0 mm) | Compensate in the mold; specify coining |
| 5 | NOTE | MM-03 | Draft not stated | Add ≥ 1° draft per side |
| 6 | NOTE | MM-12 | Secondary ops not stated | State coining / machining / heat treat plan |

**Cost hints:** fixing #1–#2 removes the sinter-distortion and fill risk; coining the
50 mm dim is cheaper than sorting after sintering.

> General shop defaults — confirm with the MIM shop and feedstock datasheet.

> AI生成
