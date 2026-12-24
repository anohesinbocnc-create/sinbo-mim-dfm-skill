# Sinbo MIM DFM Skill

> Agent Skill · metal injection molding (MIM) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing metal injection molded parts
before cutting a mold: part size, wall thickness, draft, radii, ribs, bosses, cored
holes, undercuts, shrinkage (1.5–2.5 %), tolerance, feedstock and secondary operations.

It gives the agent a **12-point quick screen**, a **14-rule DFM rule book** (MM-01 …
MM-14), **feedstock / tolerance tables**, and a **zero-dependency calculator** for
wall range, draft, shrinkage allowance, cored holes and part-size checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Size | typical MIM envelope ≤ 100 mm, weight ≤ 100 g |
| Wall | 0.8–3.0 mm by feedstock (17-4PH, 316L, 420, steel, copper, tungsten, titanium) |
| Draft | ≥ 1° per side |
| Radii / ribs / bosses | inside R ≥ 0.5× wall · rib 0.5–0.7× wall · boss 0.6–0.8× wall |
| Holes | cored hole depth ≤ 3–4× Ø; min cored hole ~1.5 mm |
| Undercuts | none — steel mold needs sliders |
| Shrinkage | 1.5–2.5 % — compensate in the mold |
| Tolerance | ±0.05 … ±0.20 mm as-sintered by size; coining / machining for tight |
| Feedstock | 17-4PH, 316L, 420/440C, low-alloy steel, copper, tungsten, Ti-6Al-4V |
| Secondary | coining, machining, heat treat, passivation, plating |

## What's in the box

```
sinbo-mim-dfm-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # MM-01 … MM-14 rule book
│   ├── materials.md                 # feedstocks, shrink, tolerance, wall, cost
│   └── rfq-checklist.md             # what to send for a MIM quote; cost drivers
├── scripts/
│   └── sinbo_mim_dfm.py              # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_mim_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_mim_dfm.py wall     --thickness 1.5
# 17-4PH stainless · wall 1.5 mm → OK (range 0.8–3)

python3 scripts/sinbo_mim_dfm.py shrink   --dim 50 --tol 0.1
# 50 mm @ 2 % shrink → allowance 1 mm
# WARNING: ±0.1 mm tighter than shrink allowance 1 mm (2 %) — compensate in mold; coining for tight dims

python3 scripts/sinbo_mim_dfm.py hole     --dia 2 --depth 5
# ￘2 × 5 deep → ratio 2.5× → CAUTION

python3 scripts/sinbo_mim_dfm.py size     --l 80 --w 60 --h 40 --weight 45
# part 80×60×40 mm → fits envelope
```

Commands: `wall` · `draft` · `shrink` · `hole` · `size` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this MIM part: 17-4PH stainless, wall 0.5 mm, Ø2 × 10 mm cored hole, 50 mm
> dimension with ±0.1 mm tolerance, part size 150 × 60 × 40 mm, 10,000 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing MM rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, MIM, powder
metallurgy, die casting, injection molding and finishing. This skill packages the
everyday MIM DFM checks used before cutting a mold.

> **Note:** values are general defaults for common MIM feedstocks. Shrinkage, wall and
> tolerance depend on the feedstock, binder and sintering profile — confirm with the
> MIM shop. This is a design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ﾷ
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
