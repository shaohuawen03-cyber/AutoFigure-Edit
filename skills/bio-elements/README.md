# bio-elements · SCI 配色生物元素 SVG 技能

把“画生物示意图元素”沉淀为可复用的技能：**17 种生物/生物医学元素 × 6 套 SCI 期刊调色板**，
一键导出**纯矢量 SVG**，并对细胞、大脑等一系列元素做了自动化测试。技能定义见 [SKILL.md](SKILL.md)。

## 效果预览

| Nature (NPG) | Science (AAAS) | Cell Press |
| :----------: | :------------: | :--------: |
| ![npg](examples/npg/contact_sheet.png) | ![aaas](examples/aaas/contact_sheet.png) | ![cell](examples/cell/contact_sheet.png) |

> 每个 `examples/<palette>/` 下都有 17 个独立 SVG（GitHub 可直接预览）+ 拼图 + `manifest.json`（颜色清单）+ PNG 预览。

## 元素清单

| 分组 | 元素 |
| :--- | :--- |
| 细胞与细胞器 | `cell` 动物细胞、`nucleus` 细胞核、`mitochondrion` 线粒体 |
| 分子 | `dna` DNA 双螺旋、`protein` 蛋白质、`antibody` 抗体 |
| 微生物与血细胞 | `virus` 病毒、`bacterium` 细菌、`red_blood_cell` 红细胞、`platelet` 血小板、`immune_cell` 免疫细胞 |
| 神经与器官 | `neuron` 神经元、`brain` 大脑、`heart` 心脏、`liver` 肝脏、`lung` 肺、`kidney` 肾脏 |

## 快速开始

```bash
cd skills/bio-elements

# 全部元素 · Nature 配色
python build_gallery.py --palette npg --outdir out/npg

# 细胞 + 大脑等指定元素 · Science 配色
python build_gallery.py --palette aaas --elements cell,brain,neuron --outdir out/demo

# 调色板可选: npg / aaas / nejm / lancet / jama / cell
```

产物：`<out>/<element>.svg`、`contact_sheet.svg`（排版拼图）、`manifest.json`（每图用色审计）。

## 自动测试

```bash
python -m unittest test_bio_elements -v
```

覆盖：**6 调色板 × 17 元素** 全量生成，校验 SVG 良构（XML/viewBox/title/语义分组）、
纯矢量（无位图/脚本/外链）、**配色合规**（所有颜色必须属于所选 SCI 调色板或其登记的明暗派生色），
并对 `examples/` 已提交产物做回归（含 `cell`、`brain` 点名元素存在性检查）。

## 设计约定

- 240×240 画布、扁平风、主色描边 + 浅色填充、圆角端点；元素内不含文字（文字交给排版层）；
- 每个元素以 `<g id="bio-<name>">` 组织，子结构（如 `brain-sulci`、`neuron-myelin`）单独分组，
  方便在 AutoFigure-Edit 内嵌 svg-edit / Illustrator / Inkscape 中按语义直接编辑；
- 换期刊风格 = 换 `--palette` 重跑一遍，无需改图。

## 集成 AutoFigure-Edit

生成的元素 SVG 可作为主流程（仓库根目录 `autofigure2.py`）步骤 5 的图标替换素材，
或将 `<g id="bio-...">` 组直接嵌入 `optimized_template.svg`，与 AF 占位符体系共存。

## 调色板来源

NPG / AAAS / NEJM / Lancet / JAMA 数值取自 R 包 **ggsci** 的期刊配色
（Nan Xiao, *ggsci: Scientific Journal and Sci-Fi Themed Color Palettes for ggplot2*），
`cell` 为 Cell Press 期刊风格参考色板，均以十六进制形式存于
[palettes/sci_palettes.json](palettes/sci_palettes.json)。
