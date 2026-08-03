#!/usr/bin/env python3
"""批量导出生物元素 SVG（SCI 配色）。

用法:
    python build_gallery.py --palette npg --outdir examples/npg
    python build_gallery.py --palette aaas --elements cell,brain,neuron --outdir /tmp/demo

输出:
    <outdir>/<element>.svg      每个元素一个独立 SVG 文件
    <outdir>/contact_sheet.svg  全部元素的预览拼图（含中文/英文名标注）
    <outdir>/manifest.json      每文件用到的颜色清单与调色板信息
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.elements import ELEMENTS
from src.sci_style import CANVAS, get_palette, load_palettes, svg_doc

HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}")


def collect_colors(svg: str) -> list[str]:
    return sorted({m.upper() for m in HEX_RE.findall(svg)})


def build_element(name: str, palette: list[str]) -> str:
    meta = ELEMENTS[name]
    body = meta["fn"](palette)
    title = f"{meta['zh']} ({name}) - bio-elements skill"
    return svg_doc(body, title=title, element_id=f"bio-{name}")


def build_contact_sheet(svgs: dict[str, str], palette_name: str) -> str:
    names = list(svgs)
    cols = 6
    cell = CANVAS + 40
    rows = (len(names) + cols - 1) // cols
    width = cols * cell + 40
    height = rows * cell + 90
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        "  <title>bio-elements contact sheet</title>",
        f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>',
        f'  <text x="{width / 2}" y="34" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
        f'font-size="22" font-weight="bold" fill="#333333">bio-elements / palette: {palette_name}</text>',
    ]
    for i, name in enumerate(names):
        r, c = divmod(i, cols)
        x, y = 20 + c * cell, 60 + r * cell
        inner = svgs[name]
        inner = inner[inner.index("\n") :]  # 去掉外层 <svg> 标签行
        inner = inner.rsplit("</svg>", 1)[0]
        parts.append(f'  <g transform="translate({x},{y})">')
        parts.append(f'    <svg width="{CANVAS}" height="{CANVAS}" viewBox="0 0 {CANVAS} {CANVAS}">{inner}</svg>')
        zh = ELEMENTS[name]["zh"]
        parts.append(
            f'    <text x="{CANVAS / 2}" y="{CANVAS + 18}" text-anchor="middle" '
            f'font-family="Helvetica, Arial, sans-serif" font-size="15" fill="#333333">{name}</text>'
        )
        parts.append(
            f'    <text x="{CANVAS / 2}" y="{CANVAS + 34}" text-anchor="middle" '
            f'font-family="Helvetica, Arial, sans-serif" font-size="13" fill="#333333">{zh}</text>'
        )
        parts.append("  </g>")
    parts.append("</svg>\n")
    return "\n".join(parts)


def main() -> int:
    palettes = load_palettes()
    ap = argparse.ArgumentParser(description="导出生物元素 SVG（SCI 期刊配色）")
    ap.add_argument("--palette", default="npg", choices=sorted(palettes), help="SCI 调色板（默认 npg = Nature）")
    ap.add_argument("--outdir", required=True, help="输出目录")
    ap.add_argument("--elements", default="all", help="逗号分隔的元素名，默认 all")
    args = ap.parse_args()

    palette = get_palette(args.palette)
    names = list(ELEMENTS) if args.elements == "all" else [n.strip() for n in args.elements.split(",") if n.strip()]
    unknown = [n for n in names if n not in ELEMENTS]
    if unknown:
        ap.error(f"未知元素: {', '.join(unknown)}；可选: {', '.join(ELEMENTS)}")

    os.makedirs(args.outdir, exist_ok=True)
    svgs: dict[str, str] = {}
    manifest = {
        "skill": "bio-elements",
        "palette": args.palette,
        "palette_label": palettes[args.palette]["label"],
        "palette_colors": [c.upper() for c in palette],
        "canvas": CANVAS,
        "files": {},
    }
    for name in names:
        svg = build_element(name, palette)
        path = os.path.join(args.outdir, f"{name}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        svgs[name] = svg
        manifest["files"][f"{name}.svg"] = {"element": name, "zh": ELEMENTS[name]["zh"], "colors": collect_colors(svg)}
        print(f"  ✓ {name}.svg ({ELEMENTS[name]['zh']})")

    sheet = build_contact_sheet(svgs, args.palette)
    with open(os.path.join(args.outdir, "contact_sheet.svg"), "w", encoding="utf-8") as fh:
        fh.write(sheet)
    with open(os.path.join(args.outdir, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)

    print(f"\n完成：{len(svgs)} 个元素 + contact_sheet.svg + manifest.json -> {args.outdir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
