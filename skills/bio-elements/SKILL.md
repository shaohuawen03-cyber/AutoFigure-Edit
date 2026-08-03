---
name: bio-elements
description: >-
  生成 SCI 期刊配色的生物 / 生物医学元素 SVG 矢量插图技能。内置 Nature (NPG)、
  Science (AAAS)、NEJM、Lancet、JAMA、Cell Press 六种期刊调色板，覆盖细胞、
  细胞核、线粒体、DNA、蛋白质、抗体、病毒、细菌、红细胞、血小板、免疫细胞、
  神经元、大脑、心脏、肝脏、肺、肾脏共 17 种元素。当用户需要为论文、综述、
  基金或幻灯片绘制可编辑的生物示意图元素（而非整张机制图）时使用本技能；
  输出为纯矢量 SVG（无位图、无脚本），可直接导入 AutoFigure-Edit / svg-edit /
  Illustrator / Inkscape 继续编辑。
license: MIT（调色板数值来自 R 包 ggsci 的期刊配色，见 palettes/sci_palettes.json）
---

# bio-elements：SCI 配色生物元素 SVG 生成技能

## 何时使用

- 需要单个/一组**生物元素图标**（细胞、大脑、神经元、DNA、病毒、器官……）拼装论文示意图；
- 用户明确要求“SCI / Nature / Science 配色”的生物矢量素材；
- 需要**纯矢量、可编辑**的 SVG（禁止位图贴图、滤镜堆叠、外链资源）。

如果只是生成整幅方法学机制图，请优先使用仓库根目录的 AutoFigure-Edit 主流程
（`autofigure2.py`）；本技能专注**元素级 SVG 素材库**，可作为主流程的 icon 资源。

## 快速使用

```bash
cd skills/bio-elements

# 导出全部 17 种元素（默认 Nature/NPG 配色）
python build_gallery.py --palette npg --outdir out/npg

# 只导出指定元素，使用 Science(AAAS) 配色
python build_gallery.py --palette aaas --elements cell,brain,neuron,dna --outdir out/demo

# 运行全部自动测试（良构性 / 纯矢量 / 配色合规 / 产物回归）
python -m unittest test_bio_elements -v
```

可选 PNG 预览（需要 Node + sharp，仅用于快速查看，不影响 SVG 交付）：

```bash
node scripts/render_previews.js out/npg   # 每个 .svg 旁生成同名 .png
```

## 调色板（palettes/sci_palettes.json）

| key      | 期刊         | 风格速记                            |
| :------- | :----------- | :---------------------------------- |
| `npg`    | Nature (NPG) | 朱红 + 湖蓝 + 青绿 + 靛蓝（默认）   |
| `aaas`   | Science      | 藏蓝 + 正红 + 深绿 + 紫             |
| `nejm`   | NEJM         | 砖红 + 湖蓝 + 橙黄                  |
| `lancet` | Lancet       | 深蓝 + 红 + 翠绿                    |
| `jama`   | JAMA         | 墨青 + 赭石 + 天蓝                  |
| `cell`   | Cell Press   | 深蓝 + 青绿 + 珊瑚橙                |

**配色纪律（测试强制）：** 元素内出现的任何十六进制颜色必须属于所选调色板，
或其在 `src/sci_style.py` 中登记的派生明暗色（shade ×0.55~0.8 / tint 掺白 20%~88%）
或纯白。不许随手取色——这是“看起来像 SCI 图”的关键。

## 元素清单（src/elements.py · ELEMENTS 注册表）

细胞与细胞器：`cell` 动物细胞、`nucleus` 细胞核、`mitochondrion` 线粒体
分子：`dna` DNA 双螺旋、`protein` 蛋白质、`antibody` 抗体
微生物与血细胞：`virus` 病毒、`bacterium` 细菌、`red_blood_cell` 红细胞、
`platelet` 血小板、`immune_cell` 免疫细胞
神经与器官：`neuron` 神经元、`brain` 大脑、`heart` 心脏、`liver` 肝脏、
`lung` 肺、`kidney` 肾脏

## SVG 输出规范

- 画布固定 `240 × 240`（`viewBox="0 0 240 240"`），元素内不留 `<text>`（文字由模板层负责）；
- 扁平风格：主色实线描边（宽约 5）+ 同族浅色填充，`stroke-linecap/linejoin=round`；
- 必含 `<title>` 与元素级 `<g id="bio-<name>">`，子结构用 `<g id="<name>-<part>">` 分组
  （如 `brain-sulci`、`neuron-myelin`），保证在编辑器里可按语义选中；
- 禁止 `<image>`、`<script>`、`<foreignObject>`、外部 `href`、渐变堆叠与滤镜；
- 单文件约 2–5 KB，17 元素全套 < 100 KB，适合作为 AutoFigure-Edit 占位符替换素材。

## 与 AutoFigure-Edit 主流程的衔接

1. 主流程步骤 3 检出图标占位符（`<AF>01…`）后，可用本技能产物按序号替换
   `icon_AFxx_nobg.png`（`--placeholder_mode label`）；
2. 或在 `optimized_template.svg` 阶段，将元素 `<g id="bio-...">` 整组嵌入模板，
   用 `transform="translate(x,y) scale(s)"` 定位，填充色自然继承 SCI 调色板；
3. 需要换期刊风格时，整库重跑 `build_gallery.py --palette <key>` 即可一键换色。

## 扩展新元素（贡献者）

1. 在 `src/elements.py` 新增 `draw_<name>(p)`：只用 `pick/shade/tint` 取色，
   返回 `<g>` 片段（无需 `<svg>` 包装，`svg_doc` 会统一封装）；
2. 注册到 `ELEMENTS`（英文名 + 中文名 + 分组）；
3. `python -m unittest test_bio_elements -v` 必须全绿
   （它会自动把新元素 × 全部调色板跑一遍良构性与配色校验）。

## 目录

```
skills/bio-elements/
├── SKILL.md / README.md          # 本文件 / 使用说明
├── palettes/sci_palettes.json    # 六套 SCI 期刊调色板
├── src/sci_style.py              # 配色/明暗派生/文档封装（风格基座）
├── src/elements.py               # 17 个元素绘制函数
├── build_gallery.py              # 批量导出 CLI（svg + contact_sheet + manifest）
├── scripts/render_previews.js    # 可选 PNG 预览渲染（Node + sharp）
├── test_bio_elements.py          # 自动测试
└── examples/{npg,aaas,cell}/     # 三套示例产物（17 svg + 拼图 + manifest + png 预览）
```
