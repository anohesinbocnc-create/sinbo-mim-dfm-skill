# Sinbo MIM DFM Skill（中文说明）

> Agent Skill · 金属注射成形（MIM）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开钢模之前，把金属
注射成形件的可制造性问题先查出来——件尺寸、壁厚、拔模、圆角、筋、柱、铸孔、倒扣、
收缩率（1.5–2.5 %）、公差、原料与后处理。

技能里包含：**12 项快速筛查**、**14 条 DFM 规则**（MM-01 … MM-14）、**原料 / 公差表**，
以及一个**零依赖 Python 计算器**：壁厚范围、拔模角、收缩余量、铸孔和件尺寸检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 尺寸 | 典型 MIM 幅面 ≤ 100 mm，重量 ≤ 100 g |
| 壁厚 | 按原料的 0.8–3.0 mm（17-4PH、316L、420、钢、铜、钨、钛） |
| 拔模 | ≥ 1°/面 |
| 圆角 / 筋 / 柱 | 内角 R ≥ 0.5× 壁厚 · 筋 0.5–0.7× 壁厚 · 柱 0.6–0.8× 壁厚 |
| 孔 | 铸孔深 ≤ 3–4× 直径；最小铸孔 ~1.5 mm |
| 倒扣 | 无——钢模需要滑块 |
| 收缩 | 1.5–2.5 %——在模具上补偿 |
| 公差 | 烧结态 ±0.05 … ±0.20 mm（按尺寸）；紧公差做冷锻 / 机加工 |
| 原料 | 17-4PH、316L、420/440C、低合金钢、铜、钨、Ti-6Al-4V |
| 后处理 | 冷锻、机加工、热处理、钝化、电镀 |

## 目录结构

```
sinbo-mim-dfm-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # MM-01 … MM-14 规则库
│   ├── materials.md                  # 原料、收缩、公差、壁厚、成本
│   └── rfq-checklist.md              # MIM 询价清单 + 成本驱动
├── scripts/
│   └── sinbo_mim_dfm.py
├── tests/
│   └── test_sinbo_mim_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_mim_dfm.py wall     --thickness 1.5
# 17-4PH 不锈钢 · 壁厚 1.5 mm → OK（范围 0.8–3）

python3 scripts/sinbo_mim_dfm.py shrink   --dim 50 --tol 0.1
# 50 mm @ 2% 收缩 → 余量 1 mm
# WARNING: ±0.1 比收缩余量 1 mm 还严——模具补偿；紧公差做冷锻

python3 scripts/sinbo_mim_dfm.py size     --l 80 --w 60 --h 40 --weight 45
# 件 80×60×40 mm → 幅面内
```

命令：`wall` · `draft` · `shrink` · `hole` · `size` · `checklist` · `list`。任何命令加
`--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个 MIM 件：17-4PH 不锈钢，壁厚 0.5 mm，Ø2×10 mm 铸孔，50 mm 尺寸公差 ±0.1，
> 件尺寸 150×60×40 mm，10000 件。"

AI 跑完计算器后按 MM 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、MIM、粉末冶金、压铸、注塑与表面处理等服务。
本技能把开模前评审常用的 MIM DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见 MIM 原料的通用经验值，壁厚、收缩和公差与原料、粘结剂和烧结曲线有关，
> 请与 MIM 厂确认。本技能是设计审查辅助工具，不是正式检验报告。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
