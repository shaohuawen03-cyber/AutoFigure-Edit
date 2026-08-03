"""SCI 期刊配色与 SVG 基础工具。

所有生物元素共用同一个风格基座：
- 画布 240x240 (viewBox="0 0 240 240")，便于在 AutoFigure-Edit 中缩放/替换；
- 扁平化矢量风格：主色描边 (shade 0.72)、浅色填充 (tint 0.45~0.6)、圆角线帽；
- 颜色只允许来自 SCI 期刊调色板及其派生明暗色，测试会强制校验这一点。
"""

from __future__ import annotations

import json
import os

CANVAS = 240
STROKE = 5.0

_PALETTES_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "palettes", "sci_palettes.json")


def load_palettes() -> dict:
    with open(_PALETTES_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def get_palette(name: str) -> list[str]:
    palettes = load_palettes()
    if name not in palettes:
        raise KeyError(f"未知调色板 '{name}'，可选: {', '.join(sorted(palettes))}")
    return list(palettes[name]["colors"])


def _parse(c: str) -> tuple[int, int, int]:
    c = c.lstrip("#")
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)


def _to_hex(r: float, g: float, b: float) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, round(r))),
        max(0, min(255, round(g))),
        max(0, min(255, round(b))),
    )


def shade(color: str, factor: float = 0.72) -> str:
    """把调色板颜色压暗（用于描边/深色层次）。factor<1 变暗。"""
    r, g, b = _parse(color)
    return _to_hex(r * factor, g * factor, b * factor)


def tint(color: str, factor: float = 0.5) -> str:
    """把调色板颜色调亮（用于浅填充底色）。factor 为掺白比例。"""
    r, g, b = _parse(color)
    return _to_hex(r + (255 - r) * factor, g + (255 - g) * factor, b + (255 - b) * factor)


# 允许在元素 SVG 里出现的派生色阶（测试按此集合校验配色合规性）
SHADE_FACTORS = (0.55, 0.65, 0.72, 0.8)
TINT_FACTORS = (0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8, 0.88)
NEUTRALS = {"#FFFFFF"}


def allowed_colors(palette: list[str]) -> set[str]:
    allowed = set(c.upper() for c in palette) | NEUTRALS
    for c in palette:
        for f in SHADE_FACTORS:
            allowed.add(shade(c, f))
        for f in TINT_FACTORS:
            allowed.add(tint(c, f))
    return allowed


def pick(palette: list[str], idx: int) -> str:
    """按语义序号取色，越界时循环，保证小调色板也可用。"""
    return palette[idx % len(palette)]


def svg_doc(body: str, title: str, element_id: str, canvas: int = CANVAS) -> str:
    """把元素内容封装成一个独立、可编辑的 SVG 文档。"""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas}" height="{canvas}" '
        f'viewBox="0 0 {canvas} {canvas}" role="img" aria-label="{title}">\n'
        f"  <title>{title}</title>\n"
        f'  <g id="{element_id}" stroke-linecap="round" stroke-linejoin="round">\n'
        f"{body}\n"
        f"  </g>\n"
        f"</svg>\n"
    )
