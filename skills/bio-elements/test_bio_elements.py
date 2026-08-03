#!/usr/bin/env python3
"""生物元素 SVG 自动测试。

对每个 SCI 调色板 × 每个生物元素执行：
1. 生成 -> XML 良构、<svg> 根节点、含 xmlns/viewBox/width/height；
2. 可编辑性 -> 含 <title> 与语义分组 <g id="bio-...">；
3. 纯矢量   -> 禁止 <image>/<script>/外部 URL；
4. 配色合规 -> 文件内所有十六进制颜色必须属于该 SCI 调色板
   （含 sci_style.allowed_colors 定义的派生明暗色与白色）。

另对 examples/ 下已提交产物做一致性回归（存在时）。

运行:
    cd skills/bio-elements
    python -m unittest test_bio_elements -v
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from build_gallery import build_contact_sheet, build_element, collect_colors
from src.elements import ELEMENTS
from src.sci_style import CANVAS, allowed_colors, get_palette, load_palettes

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, "examples")

REQUIRED_ELEMENTS = {"cell", "brain"}  # 用户点名必须覆盖的元素
FORBIDDEN_RE = re.compile(
    r"<image|<script|<foreignObject|(?:xlink:)?href\s*=\s*[\"']https?://|url\(",
    re.IGNORECASE,
)  # xmlns 命名空间声明是合法且必需的，不在禁止之列


class TestGeneration(unittest.TestCase):
    """所有调色板 × 所有元素的全量生成测试。"""

    @classmethod
    def setUpClass(cls):
        cls.palettes = load_palettes()
        cls.generated = {}  # (palette, element) -> svg
        for pname in cls.palettes:
            p = get_palette(pname)
            for name in ELEMENTS:
                cls.generated[(pname, name)] = build_element(name, p)

    def test_required_elements_exist(self):
        missing = REQUIRED_ELEMENTS - set(ELEMENTS)
        self.assertFalse(missing, f"缺少必要元素: {missing}")

    def test_element_count(self):
        self.assertGreaterEqual(len(ELEMENTS), 15, "元素库应至少覆盖 15 种生物元素")

    def test_svg_wellformed(self):
        for (pname, name), svg in self.generated.items():
            with self.subTest(palette=pname, element=name):
                root = ET.fromstring(svg)  # 不合法会直接抛异常
                self.assertEqual(root.tag, f"{{http://www.w3.org/2000/svg}}svg")
                self.assertEqual(root.get("viewBox"), f"0 0 {CANVAS} {CANVAS}")
                self.assertEqual(root.get("width"), str(CANVAS))
                self.assertEqual(root.get("height"), str(CANVAS))

    def test_editable_structure(self):
        for (pname, name), svg in self.generated.items():
            with self.subTest(palette=pname, element=name):
                self.assertIn("<title>", svg, "缺少 <title>，不利于编辑器中检索")
                self.assertIn(f'id="bio-{name}"', svg, "缺少元素级 <g id> 分组")
                self.assertNotIn("<text", svg, "元素内部不应包含文字节点（文字由模板层负责）")

    def test_pure_vector(self):
        for (pname, name), svg in self.generated.items():
            with self.subTest(palette=pname, element=name):
                self.assertIsNone(FORBIDDEN_RE.search(svg), "包含栅格/脚本/外部引用，不是纯矢量 SVG")

    def test_palette_compliance(self):
        for pname in self.palettes:
            allowed = allowed_colors(get_palette(pname))
            for name in ELEMENTS:
                svg = self.generated[(pname, name)]
                with self.subTest(palette=pname, element=name):
                    used = collect_colors(svg)
                    bad = [c for c in used if c not in allowed]
                    self.assertFalse(bad, f"使用了调色板之外的颜色: {bad}")
                    self.assertTrue(used, "SVG 中没有任何颜色？")
                    # 每个元素至少命中调色板中的一个主色
                    base = {c.upper() for c in get_palette(pname)}
                    self.assertTrue(set(used) & base, "没有任何一个调色板主色，配色偏离 SCI 风格")

    def test_contact_sheet_wellformed(self):
        p = get_palette("npg")
        svgs = {name: build_element(name, p) for name in ELEMENTS}
        sheet = build_contact_sheet(svgs, "npg")
        root = ET.fromstring(sheet)
        self.assertEqual(root.tag, f"{{http://www.w3.org/2000/svg}}svg")


@unittest.skipUnless(os.path.isdir(EXAMPLES), "examples/ 尚未生成，跳过产物回归")
class TestCommittedExamples(unittest.TestCase):
    """对 examples/ 下提交产物做回归：与 manifest 记录一致且配色合规。"""

    def test_examples_match_manifest(self):
        for pname in sorted(os.listdir(EXAMPLES)):
            pdir = os.path.join(EXAMPLES, pname)
            manifest_path = os.path.join(pdir, "manifest.json")
            if not os.path.isfile(manifest_path):
                continue
            with self.subTest(palette=pname):
                with open(manifest_path, encoding="utf-8") as fh:
                    manifest = json.load(fh)
                self.assertEqual(manifest["palette"], pname)
                allowed = allowed_colors(get_palette(pname))
                for fname, info in manifest["files"].items():
                    fpath = os.path.join(pdir, fname)
                    self.assertTrue(os.path.isfile(fpath), f"manifest 记录的文件不存在: {fname}")
                    with open(fpath, encoding="utf-8") as fh:
                        svg = fh.read()
                    ET.fromstring(svg)
                    self.assertEqual(collect_colors(svg), info["colors"], f"{fname} 颜色与 manifest 不一致")
                    bad = [c for c in info["colors"] if c not in allowed]
                    self.assertFalse(bad, f"{fname} 含非调色板颜色: {bad}")
                    self.assertIsNone(FORBIDDEN_RE.search(svg))
                # 点名元素必须出现在产物中
                for req in REQUIRED_ELEMENTS:
                    self.assertIn(f"{req}.svg", manifest["files"], f"产物缺少点名元素 {req}")
                with open(os.path.join(pdir, "contact_sheet.svg"), encoding="utf-8") as fh:
                    ET.fromstring(fh.read())


class TestPaletteLibrary(unittest.TestCase):
    def test_palettes_cover_major_journals(self):
        palettes = load_palettes()
        for key in ("npg", "aaas", "nejm", "lancet", "jama"):
            self.assertIn(key, palettes, f"缺少期刊调色板 {key}")
        for key, meta in palettes.items():
            self.assertGreaterEqual(len(meta["colors"]), 7, f"{key} 颜色数量不足")
            for c in meta["colors"]:
                self.assertRegex(c, r"^#[0-9A-Fa-f]{6}$", f"{key} 含非法颜色 {c}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
