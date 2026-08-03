#!/usr/bin/env python3
"""组装示例：AD/健康肠道微生物组抗菌肽差异的深度学习综述图。

这是 AutoFigure-Edit 的“先画元素、再组装”的可复现示例。输出只有 SVG 原语，
每个模块均含 id，便于在 Illustrator、Inkscape 或 svg-edit 中修改。
"""
from pathlib import Path

OUT = Path(__file__).with_name("ad_gut_microbiome_amp_review.svg")
# Nature Publishing Group (ggsci pal_npg) + neutral ink.
NAVY, RED, TEAL, BLUE, ORANGE, PURPLE, MINT, INK, PALE = (
    "#3C5488", "#E64B35", "#00A087", "#4DBBD5", "#F39B7F", "#8491B4", "#91D1C2", "#25364A", "#F6F8FA"
)

matrix_grid = ''.join(f'<path d="M0 {y}H112" stroke="#C7BEDD" stroke-width="1"/>' for y in (21, 42, 63, 84, 105))
network_lines = ''.join(f'<path d="M970 {a} L1045 {b}"/>' for a in (248, 294, 340) for b in (260, 318)) + ''.join(f'<path d="M1045 {a} L1115 290"/>' for a in (260, 318))
input_nodes = ''.join(f'<circle cx="970" cy="{y}" r="13" fill="#E8E3F3" stroke="{PURPLE}" stroke-width="3"/>' for y in (248, 294, 340))
hidden_nodes = ''.join(f'<circle cx="1045" cy="{y}" r="13" fill="#E8E3F3" stroke="{PURPLE}" stroke-width="3"/>' for y in (260, 318))
bars = ''.join(f'<rect x="{1295+i*42}" y="{354-h}" width="25" height="{h}" rx="3" fill="{RED if i in (1,4) else TEAL}"/>' for i, h in enumerate((35, 79, 48, 57, 94, 42)))
barrier_cells = ''.join(f'<rect x="{x}" y="-24" width="18" height="48" rx="4" fill="#BFE5DC" stroke="{TEAL}" stroke-width="2"/>' for x in (-33, -10, 13))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1050" viewBox="0 0 1600 1050" role="img" aria-labelledby="title desc">
<title id="title">基于深度学习的阿尔茨海默病与健康人群肠道微生物组抗菌肽差异研究</title>
<desc id="desc">从临床队列采集粪便样本，分析肠道微生物组抗菌肽，经深度学习识别阿尔茨海默病相关差异，并构建肠脑轴解释框架的科研综述图。</desc>
<defs>
  <marker id="arrow-navy" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{NAVY}"/></marker>
  <marker id="arrow-teal" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{TEAL}"/></marker>
  <marker id="arrow-red" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{RED}"/></marker>
  <style>
   .title&#123;font-family:Arial,'Microsoft YaHei',sans-serif;fill:{INK}&#125; .h&#123;font-size:26px;font-weight:700&#125; .s&#123;font-size:18px;font-weight:700&#125; .t&#123;font-size:15px&#125; .small&#123;font-size:13px&#125;
   .panel&#123;fill:white;stroke:#D9E1E8;stroke-width:2&#125; .line&#123;fill:none;stroke:{NAVY};stroke-width:3;stroke-linecap:round;stroke-linejoin:round;marker-end:url(#arrow-navy)&#125;
   .label&#123;fill:white;stroke-width:2&#125; .ink&#123;stroke:{INK};stroke-linecap:round;stroke-linejoin:round&#125;
  </style>
</defs>
<rect width="1600" height="1050" fill="{PALE}"/>
<g id="header"><rect x="0" y="0" width="1600" height="92" fill="{NAVY}"/><text x="800" y="42" text-anchor="middle" class="title h" fill="white">基于深度学习的阿尔茨海默病（AD）与健康人群肠道微生物组中抗菌肽差异性研究</text><text x="800" y="70" text-anchor="middle" class="title t" fill="#EAF2F8">Cohort → microbiome &amp; AMP profiling → deep learning → interpretable gut–brain axis</text></g>
<!-- 01 cohort -->
<g id="module-cohort"><rect class="panel" x="35" y="120" width="310" height="595" rx="18"/><rect x="35" y="120" width="310" height="52" rx="18" fill="{NAVY}"/><text x="190" y="153" text-anchor="middle" class="title s" fill="white">01 · 临床队列与分组</text>
 <g id="healthy-cohort"><rect x="62" y="195" width="256" height="205" rx="14" fill="#EFF8F6" stroke="{TEAL}" stroke-width="2"/><text x="190" y="223" text-anchor="middle" class="title s">健康对照（HC）</text>
 <circle cx="112" cy="281" r="28" fill="#F4C6A8" stroke="{INK}" stroke-width="2"/><path d="M84 336 Q112 298 140 336 L140 365 L84 365Z" fill="{BLUE}"/><path d="M102 273 Q112 263 122 273" class="ink" fill="none" stroke-width="2"/><circle cx="104" cy="284" r="2"/><circle cx="120" cy="284" r="2"/>
 <path d="M181 254 C158 252 153 280 165 293 C151 311 167 330 183 323 C192 337 216 329 216 311 C232 296 218 272 202 275 C198 259 188 254 181 254Z" fill="#DDEBFA" stroke="{NAVY}" stroke-width="3"/><path d="M174 278 Q188 270 202 282 M171 300 Q188 290 208 302" fill="none" stroke="{NAVY}" stroke-width="2"/><text x="190" y="386" text-anchor="middle" class="title small">认知正常 · 年龄/性别匹配</text></g>
 <g id="ad-cohort"><rect x="62" y="430" width="256" height="255" rx="14" fill="#FDF0ED" stroke="{RED}" stroke-width="2"/><text x="190" y="458" text-anchor="middle" class="title s">阿尔茨海默病（AD）</text>
 <circle cx="112" cy="519" r="28" fill="#F4C6A8" stroke="{INK}" stroke-width="2"/><path d="M84 574 Q112 536 140 574 L140 603 L84 603Z" fill="{RED}"/><path d="M102 511 Q112 501 122 511" class="ink" fill="none" stroke-width="2"/><path d="M103 527 Q112 533 121 527" class="ink" fill="none" stroke-width="2"/>
 <path d="M181 491 C158 489 153 517 165 530 C151 548 167 567 183 560 C192 574 216 566 216 548 C232 533 218 509 202 512 C198 496 188 491 181 491Z" fill="#FBE0DA" stroke="{RED}" stroke-width="3"/><path d="M166 521 Q184 506 204 524 M168 543 Q189 530 211 548 M181 498 L195 559" fill="none" stroke="{RED}" stroke-width="2"/><text x="190" y="625" text-anchor="middle" class="title small">诊断、MMSE/CDR、药物与饮食协变量</text><text x="190" y="652" text-anchor="middle" class="title small">粪便样本 · 临床表型</text></g></g>
<!-- 02 sampling -->
<path d="M352 420 L402 420" class="line"/>
<g id="module-sampling"><rect class="panel" x="410" y="120" width="310" height="595" rx="18"/><rect x="410" y="120" width="310" height="52" rx="18" fill="{TEAL}"/><text x="565" y="153" text-anchor="middle" class="title s" fill="white">02 · 肠道生态与样本</text>
 <g id="gut-element"><path d="M550 210 C490 201 466 250 491 285 C465 319 492 353 518 340 C536 374 579 363 582 333 C614 342 640 310 618 280 C644 244 611 211 579 225 C571 208 560 207 550 210Z" fill="#E8F6F3" stroke="{TEAL}" stroke-width="6"/>
 <path d="M516 253 C552 235 595 249 584 274 C575 294 523 277 528 301 C533 324 584 295 595 315" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round"/>
 <path d="M505 276 C520 290 509 309 526 318" fill="none" stroke="{TEAL}" stroke-width="4"/></g>
 <text x="565" y="395" text-anchor="middle" class="title s">粪便宏基因组 / 宏转录组</text>
 <g id="microbiome-elements"><g transform="translate(465 425)"><rect x="0" y="0" width="52" height="27" rx="13" fill="#D8F0EC" stroke="{TEAL}" stroke-width="3"/><path d="M8 0l-8-10M44 27l8 10M38 0l6-9" stroke="{TEAL}" stroke-width="2"/></g><g transform="translate(560 438)"><circle cx="0" cy="0" r="23" fill="#FBE0DA" stroke="{RED}" stroke-width="3"/><path d="M-30-8L-44-18M28 9L43 20M0-30L0-44" stroke="{RED}" stroke-width="2"/></g><g transform="translate(643 424)"><rect x="0" y="0" width="50" height="26" rx="13" fill="#DFECF7" stroke="{BLUE}" stroke-width="3"/><path d="M10 26l-8 10M38 0l8-9" stroke="{BLUE}" stroke-width="2"/></g></g>
 <g id="amp-element"><rect x="449" y="495" width="232" height="86" rx="14" fill="#FFF4EA" stroke="{ORANGE}" stroke-width="2"/><path d="M470 538 C488 510 505 566 523 538 S558 510 576 538 S611 566 629 538 S664 510 673 536" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/><text x="565" y="610" text-anchor="middle" class="title s">抗菌肽（AMP）谱</text><text x="565" y="635" text-anchor="middle" class="title small">序列 · 丰度 · 来源菌种 · 功能注释</text></g>
 <g id="sequencing"><path d="M462 676 L668 676" stroke="{NAVY}" stroke-width="3" stroke-dasharray="6 5"/><text x="565" y="698" text-anchor="middle" class="title small">质量控制 · 去宿主 · 组装 · ORF/AMP 预测</text></g></g>
<path d="M728 420 L778 420" class="line"/>
<!-- 03 learning -->
<g id="module-deep-learning"><rect class="panel" x="786" y="120" width="380" height="595" rx="18"/><rect x="786" y="120" width="380" height="52" rx="18" fill="{PURPLE}"/><text x="976" y="153" text-anchor="middle" class="title s" fill="white">03 · 深度学习整合分析</text>
 <text x="976" y="210" text-anchor="middle" class="title s">多模态特征矩阵</text><g id="feature-matrix" transform="translate(830 230)"><rect width="112" height="126" fill="#F4F1FA" stroke="{PURPLE}" stroke-width="2"/>{matrix_grid}<path d="M0 21H112M0 42H112M0 63H112M0 84H112M0 105H112M28 0V126M56 0V126M84 0V126" stroke="#C7BEDD"/><rect x="29" y="22" width="26" height="19" fill="{RED}"/><rect x="57" y="64" width="26" height="19" fill="{TEAL}"/><rect x="85" y="85" width="26" height="19" fill="{ORANGE}"/></g><text x="886" y="382" text-anchor="middle" class="title small">AMP abundance</text>
 <g id="neural-network" fill="none" stroke="#B8B3C9" stroke-width="2">{network_lines}</g><g id="neural-nodes">{input_nodes}{hidden_nodes}<circle cx="1115" cy="290" r="16" fill="{PURPLE}"/></g><text x="1045" y="382" text-anchor="middle" class="title small">CNN / Transformer / GNN</text>
 <g id="learning-objectives"><rect x="820" y="430" width="312" height="212" rx="14" fill="#F7F5FB" stroke="#D7D0E7" stroke-width="2"/><text x="846" y="465" class="title t">• AD vs HC 分类与交叉验证</text><text x="846" y="505" class="title t">• AMP 差异丰度 / 风险评分</text><text x="846" y="545" class="title t">• 特征归因（SHAP / attention）</text><text x="846" y="585" class="title t">• 控制混杂并进行外部验证</text><path d="M846 610 H1100" stroke="#D7D0E7"/><text x="976" y="630" text-anchor="middle" class="title small">可解释、可复现、避免数据泄漏</text></g></g>
<path d="M1174 420 L1224 420" class="line"/>
<!-- 04 outputs -->
<g id="module-results"><rect class="panel" x="1232" y="120" width="333" height="595" rx="18"/><rect x="1232" y="120" width="333" height="52" rx="18" fill="{RED}"/><text x="1398" y="153" text-anchor="middle" class="title s" fill="white">04 · 差异发现与验证</text>
 <g id="differential-amp"><text x="1398" y="211" text-anchor="middle" class="title s">差异抗菌肽候选物</text><line x1="1280" y1="354" x2="1532" y2="354" stroke="{INK}" stroke-width="2"/><line x1="1280" y1="244" x2="1280" y2="354" stroke="{INK}" stroke-width="2"/>{bars}<text x="1398" y="379" text-anchor="middle" class="title small">AD 相对 HC 的 AMP 丰度变化</text></g>
 <g id="biomarker"><rect x="1260" y="415" width="275" height="94" rx="14" fill="#FDF0ED" stroke="{RED}" stroke-width="2"/><path d="M1286 470 L1320 438 L1352 476 L1384 430" fill="none" stroke="{RED}" stroke-width="5" marker-end="url(#arrow-red)"/><text x="1430" y="452" text-anchor="middle" class="title t">诊断/分层标志物</text><text x="1430" y="480" text-anchor="middle" class="title small">AUC · 校准度 · 外部队列</text></g>
 <g id="functional-validation"><rect x="1260" y="538" width="275" height="135" rx="14" fill="#EFF8F6" stroke="{TEAL}" stroke-width="2"/><text x="1398" y="570" text-anchor="middle" class="title s">功能验证</text><text x="1398" y="600" text-anchor="middle" class="title small">AMP 抑菌活性 · 炎症反应</text><text x="1398" y="626" text-anchor="middle" class="title small">类器官 / 动物模型 / 靶向定量</text><path d="M1295 647 H1500" stroke="{TEAL}" stroke-width="3" marker-end="url(#arrow-teal)"/></g></g>
<!-- mechanism strip -->
<g id="gut-brain-axis"><rect class="panel" x="35" y="755" width="1530" height="250" rx="18"/><text x="65" y="794" class="title s">可检验的肠–脑轴解释框架</text><text x="65" y="820" class="title small">关联发现需经纵向队列、机制实验与独立人群复现验证；图示为研究假设而非因果结论。</text>
 <g transform="translate(190 858)" id="microbial-dysbiosis"><circle cx="0" cy="0" r="45" fill="#FBE0DA" stroke="{RED}" stroke-width="3"/><circle cx="-17" cy="-8" r="12" fill="{RED}"/><circle cx="18" cy="12" r="12" fill="{ORANGE}"/><text y="74" text-anchor="middle" class="title t">菌群失衡</text></g><path d="M250 858 H410" class="line"/>
 <g transform="translate(475 858)" id="amp-perturbation"><path d="M-48 0 C-35-30-20 30-5 0 S25-30 40 0" fill="none" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/><circle cx="-48" cy="0" r="8" fill="{ORANGE}"/><circle cx="40" cy="0" r="8" fill="{ORANGE}"/><text y="74" text-anchor="middle" class="title t">AMP 扰动</text></g><path d="M535 858 H695" class="line"/>
 <g transform="translate(760 858)" id="barrier"><rect x="-42" y="-33" width="84" height="66" rx="8" fill="#E8F6F3" stroke="{TEAL}" stroke-width="3"/>{barrier_cells}<path d="M-54 -42 L54 42" stroke="{RED}" stroke-width="5"/><text y="74" text-anchor="middle" class="title t">肠屏障 / 炎症</text></g><path d="M820 858 H980" class="line"/>
 <g transform="translate(1045 858)" id="immune-element"><circle r="43" fill="#E1EEF8" stroke="{BLUE}" stroke-width="3"/><path d="M-25 0 Q0-25 25 0 Q0 25-25 0Z" fill="none" stroke="{BLUE}" stroke-width="3"/><circle r="9" fill="{BLUE}"/><text y="74" text-anchor="middle" class="title t">免疫信号</text></g><path d="M1105 858 H1265" class="line"/>
 <g transform="translate(1330 858)" id="brain-element"><path d="M-8-45 C-42-48-55-14-40 8 C-54 31-29 52-6 39 C8 55 42 43 38 18 C59 3 43-30 22-26 C15-45 2-48-8-45Z" fill="#DDEBFA" stroke="{NAVY}" stroke-width="4"/><path d="M-27-13 Q-4-28 18-10 M-31 12 Q-5-1 27 15" fill="none" stroke="{NAVY}" stroke-width="2"/><text y="74" text-anchor="middle" class="title t">神经炎症 / 认知</text></g>
</g>
<g id="footer"><text x="40" y="1033" class="title small" fill="#627080">SVG-only · editable semantic groups · NPG/ggsci-inspired scientific palette · assembled with bio-elements skill</text><text x="1560" y="1033" text-anchor="end" class="title small" fill="#627080">AutoFigure-Edit composition test · v1.0</text></g>
</svg>'''
OUT.write_text(svg, encoding="utf-8")
print(OUT)
