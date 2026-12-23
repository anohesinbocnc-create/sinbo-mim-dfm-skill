---
name: sinbo-mim-dfm
description: >-
  Design and review metal injection molding (MIM) parts for manufacturability: feedstock
  selection (17-4PH, 316L, 420, copper, tungsten, titanium), wall thickness, draft
  angles, radii, ribs and bosses, cored holes, undercuts, shrinkage (1.5–2.5 %),
  debinding and sintering, tolerance capability, surface finish and cost. Returns a
  BLOCKER / WARNING / NOTE review. Use when the user asks to design, review or quote
  a MIM part, or mentions metal injection molding, MIM sintering, debinding or
  "can I MIM this small stainless part". 适用于金属注射成形件的设计、审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill
  category: metal-injection-molding-dfm
---

# Sinbo Precision — Metal Injection Molding (MIM) DFM

Shop-floor DFM knowledge for metal injection molded parts — feedstock, debinding,
sintering, shrinkage, tolerance and cost — packaged as a reusable Agent Skill.

Goal: **a part that sinters true** — correct wall, draft, shrinkage compensation and
a sintering plan that doesn't crack or distort.

## When to use this skill

- "Can this part be MIM?" / "这个小不锈钢件能做 MIM 吗？"
- Review a STEP / drawing of a MIM part (small, complex, stainless / steel / copper / tungsten / titanium)
- Check wall, draft, radii, ribs, holes, undercuts, shrinkage and tolerance
- Choose feedstock (17-4PH, 316L, 420, copper, tungsten, titanium)
- Explain MIM cost, tolerance and when it beats CNC / die casting / PM

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | 17-4PH stainless |
| Process | MIM: injection mold + debind + sinter |
| Quantity | 10,000 pcs |
| Tolerance | ±0.1 mm typical |
| Critical features | none stated → flag holes, fits, threads |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Part size | ≤ 100 mm; weight ≤ 100 g (typical) | MM-01 |
| 2 | Wall thickness | 0.8–3.0 mm typical; uniform | MM-02 |
| 3 | Draft angle | ≥ 1° (sinter shrinkage helps release) | MM-03 |
| 4 | Radii | inside R ≥ 0.5× wall | MM-04 |
| 5 | Ribs | 0.5–0.7× wall; height ≤ 3× wall | MM-05 |
| 6 | Bosses | boss wall 0.6–0.8× wall | MM-06 |
| 7 | Cored holes | depth ≤ 3× Ø; along mold direction | MM-07 |
| 8 | Undercuts | none (mold is steel) | MM-08 |
| 9 | Shrinkage | 1.5–2.5 % — compensate in the mold | MM-09 |
| 10 | Tolerance | ±0.1 mm typical; tighter → coining / machining | MM-10 |
| 11 | Feedstock | material + binder + part weight | MM-11 |
| 12 | Secondary ops | machining, coining, plating, passivation | MM-12 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_mim_dfm.py wall     --thickness 1.5
python scripts/sinbo_mim_dfm.py draft    --depth 30
python scripts/sinbo_mim_dfm.py shrink   --dim 50 --tol 0.1
python scripts/sinbo_mim_dfm.py hole     --dia 2 --depth 5
python scripts/sinbo_mim_dfm.py size     --l 80 --w 60 --h 40 --weight 45
python scripts/sinbo_mim_dfm.py checklist
python scripts/sinbo_mim_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo MIM review — <part name>

Material: 17-4PH | Qty: 10,000 | Process: MIM | Shrink: 2.0 %
Verdict: READY / FIX BEFORE MOLD / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | MM-02 | Wall 0.4 mm below the 0.8 mm MIM minimum | Thicken to ≥ 0.8 mm |
| 2 | WARNING | MM-09 | 50 mm dim shrink 2 % → 1.0 mm; tolerance ±0.1 < shrink | Compensate in mold; state coining |
```

- **BLOCKER** — cannot sinter / mold / part too large
- **WARNING** — warp, crack, tolerance not achievable, undercut
- **NOTE** — suggestion / secondary op

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general defaults for common MIM feedstocks. Shrinkage, wall and tolerance
  depend on the feedstock, binder and sintering profile — confirm with the MIM shop.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book MM-01 … MM-14 with numbers and fixes |
| `references/materials.md` | Feedstocks (17-4PH, 316L, 420, copper, tungsten, titanium), shrink, tolerance |
| `references/rfq-checklist.md` | What to send for a MIM quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.