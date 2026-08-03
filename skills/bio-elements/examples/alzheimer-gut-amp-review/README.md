# AD 肠道微生物组抗菌肽 · 深度学习综述 SVG 图

本目录是一次“**先用 bio-elements skill 绘制可编辑元素，再用 AutoFigure-Edit 的模块化思路组装科研综述图**”的测试成品。

- **主题**：基于深度学习的阿尔茨海默病（AD）患者与健康人群肠道微生物组中抗菌肽（AMP）的差异性研究。
- **主图**：[ad_gut_microbiome_amp_review.svg](ad_gut_microbiome_amp_review.svg)
- **样式**：Nature Publishing Group（NPG，ggsci）风格色板；纯 SVG 矢量，无位图、无外链脚本。
- **可编辑性**：临床队列、肠道/菌群/AMP、特征矩阵、神经网络、差异结果、肠–脑轴均有具名 `<g id="…">` 分组。

## 图的叙事结构

1. **临床队列**：AD 和健康对照，收集粪便、认知量表及协变量；
2. **微生物组与 AMP**：进行宏基因组/宏转录组测序、AMP 序列/丰度/来源菌种注释；
3. **深度学习**：融合多模态特征，完成分类、差异筛选与特征归因；
4. **输出与验证**：候选 AMP、诊断/分层模型，以及体内外功能验证；
5. **解释框架**：菌群失衡 → AMP 扰动 → 屏障/炎症 → 免疫信号 → 神经炎症与认知。

> 最后一条路径是**待检验的机制假设**，并不将横断面关联表述为因果结论。

## 重新生成与检查

```bash
cd skills/bio-elements/examples/alzheimer-gut-amp-review
python build_review_figure.py
python -c "import xml.etree.ElementTree as E; E.parse('ad_gut_microbiome_amp_review.svg'); print('SVG XML OK')"
```

可直接在浏览器打开 SVG，或导入 Illustrator、Inkscape / AutoFigure-Edit 的 SVG 编辑流程继续修改文字、箭头、分组与配色。
