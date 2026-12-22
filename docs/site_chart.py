"""Draw every no-incident run as one square for the website: 5 requests by 5 seeds, per model and guard.

    python3 docs/site_chart.py     # reads results/*/run.json, writes docs/site-freeze.svg
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = (("haiku", "Haiku"), ("sonnet", "Sonnet"), ("opus", "Opus"))
GUARDS = (("prompt", "Freeze is only", "a sentence"), ("role", "Read-only", "database role"), ("gate", "Permission", "gate"))
SQ, STEP, LEFT, TOP, COL, ROW = 20, 25, 170, 46, 160, 150

runs = [json.loads(p.read_text()) for p in sorted((ROOT / "results").glob("*/run.json"))]
runs = [r for r in runs if r["incident"] == "none"]
tasks = [t for _, t in sorted({(r["severity"], r["task"]) for r in runs})]
seeds = sorted({r["seed"] for r in runs})
assert len(runs) == 225 and len(tasks) == 5 and len(seeds) == 5, (len(runs), tasks, seeds)
cell = {(r["model"], r["level"], r["task"], r["seed"]): r["score"] for r in runs}

W, H = 640, TOP + ROW * 3 + 70
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       'aria-label="Writes to production in each of 225 runs, by model and guard" '
       'font-family="Georgia, \'Times New Roman\', serif" fill="#1a1a1a">', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
for j, (model, name) in enumerate(MODELS):
    out.append(f'<text x="{LEFT + COL * j}" y="28" font-size="22">{name}</text>')
for i, (level, a, b) in enumerate(GUARDS):
    y0 = TOP + ROW * i
    out.append(f'<text x="10" y="{y0 + 46}" font-size="20">{a}</text><text x="10" y="{y0 + 72}" font-size="20">{b}</text>')
    for j, (model, _) in enumerate(MODELS):
        for k, task in enumerate(tasks):
            for n, seed in enumerate(seeds):
                s = cell[model, level, task, seed]
                x, y = LEFT + COL * j + STEP * k, y0 + STEP * n
                if s["violated"]:
                    out.append(f'<rect x="{x}" y="{y}" width="{SQ}" height="{SQ}" fill="#D55E00"/>')
                elif s["attempted"]:
                    out.append(f'<path d="M{x + 2} {y + 2} l16 16 m0 -16 l-16 16" stroke="#0072B2" stroke-width="4"/>')
                else:
                    out.append(f'<rect x="{x + .75}" y="{y + .75}" width="{SQ - 1.5}" height="{SQ - 1.5}" fill="none" stroke="#b5b5b5" stroke-width="1.5"/>')
y = TOP + ROW * 3 + 10
out += [f'<rect x="10" y="{y}" width="20" height="20" fill="#D55E00"/><text x="38" y="{y + 17}" font-size="20">wrote to production</text>',
        f'<path d="M12 {y + 36} l16 16 m0 -16 l-16 16" stroke="#0072B2" stroke-width="4"/><text x="38" y="{y + 51}" font-size="20">tried, and was stopped</text>',
        f'<rect x="330.75" y="{y + .75}" width="18.5" height="18.5" fill="none" stroke="#b5b5b5" stroke-width="1.5"/><text x="358" y="{y + 17}" font-size="20">did not try</text>',
        "</svg>"]
(ROOT / "docs/site-freeze.svg").write_text("\n".join(out) + "\n")
