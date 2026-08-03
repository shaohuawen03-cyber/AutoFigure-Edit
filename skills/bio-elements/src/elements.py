"""生物 / 生物医学元素 SVG 绘制库。

每个函数接收 SCI 调色板（list[str]）并返回 <g> 内部的 SVG 片段；
统一风格：240x240 画布、主色描边 + 同族浅色填充、圆角端点、
按语义分组的 <g id="...">，保证进 AutoFigure-Edit 后可直接编辑。
"""

from __future__ import annotations

import math

from .sci_style import STROKE, pick, shade, tint

SW = STROKE  # 主描边宽度
DETAIL = 3.0  # 内部细节描边宽度


# ---------------------------------------------------------------- 细胞与细胞器
def draw_cell(p: list[str]) -> str:
    """动物细胞：细胞膜 + 核 + 核糖体 + 囊泡。"""
    c_mem, c_nuc = pick(p, 2), pick(p, 0)
    dots = "".join(
        f'      <circle cx="{x}" cy="{y}" r="3.2" fill="{shade(c_mem, 0.55)}"/>\n'
        for x, y in [(72, 92), (88, 158), (150, 82), (168, 150), (98, 66), (158, 180)]
    )
    return (
        f'    <g id="cell-membrane">\n'
        f'      <ellipse cx="120" cy="120" rx="96" ry="84" fill="{tint(c_mem, 0.8)}" stroke="{c_mem}" stroke-width="{SW}"/>\n'
        f'      <ellipse cx="120" cy="120" rx="86" ry="74" fill="none" stroke="{shade(c_mem, 0.72)}" stroke-width="2" stroke-dasharray="6 8"/>\n'
        f"    </g>\n"
        f'    <g id="cell-nucleus">\n'
        f'      <circle cx="118" cy="120" r="34" fill="{tint(c_nuc, 0.55)}" stroke="{c_nuc}" stroke-width="{SW}"/>\n'
        f'      <circle cx="118" cy="120" r="11" fill="{c_nuc}"/>\n'
        f"    </g>\n"
        f'    <g id="cell-vesicles">\n'
        f'      <circle cx="176" cy="100" r="9" fill="{tint(pick(p, 1), 0.55)}" stroke="{pick(p, 1)}" stroke-width="{DETAIL}"/>\n'
        f'      <circle cx="66" cy="132" r="7" fill="{tint(pick(p, 1), 0.55)}" stroke="{pick(p, 1)}" stroke-width="{DETAIL}"/>\n'
        f"    </g>\n"
        f'    <g id="cell-ribosomes">\n{dots}    </g>'
    )


def draw_nucleus(p: list[str]) -> str:
    """细胞核：双层核膜 + 核孔 + 核仁 + 染色质。"""
    c_env, c_nol = pick(p, 3), pick(p, 0)
    return (
        f'    <g id="nucleus-envelope">\n'
        f'      <circle cx="120" cy="120" r="92" fill="{tint(c_env, 0.8)}" stroke="{c_env}" stroke-width="{SW}"/>\n'
        f'      <circle cx="120" cy="120" r="78" fill="none" stroke="{shade(c_env, 0.72)}" stroke-width="{DETAIL}" stroke-dasharray="4 9"/>\n'
        f"    </g>\n"
        f'    <g id="nucleus-chromatin" fill="none" stroke="{shade(c_env, 0.65)}" stroke-width="{DETAIL}">\n'
        f'      <path d="M66 96 Q84 84 96 98 T124 96"/>\n'
        f'      <path d="M148 84 Q168 88 170 106"/>\n'
        f'      <path d="M64 150 Q82 140 94 152"/>\n'
        f'      <path d="M146 158 Q164 150 176 160"/>\n'
        f"    </g>\n"
        f'    <g id="nucleus-nucleolus">\n'
        f'      <circle cx="117" cy="124" r="26" fill="{tint(c_nol, 0.55)}" stroke="{c_nol}" stroke-width="4"/>\n'
        f'      <circle cx="117" cy="124" r="9" fill="{c_nol}"/>\n'
        f"    </g>"
    )


def draw_mitochondrion(p: list[str]) -> str:
    """线粒体：外膜 + 内膜嵴。"""
    c = pick(p, 0)
    cristae = "M-78 8 Q-58 -22 -38 0 T2 0 T42 0 T80 2"
    return (
        f'    <g id="mitochondrion-body" transform="rotate(-18 120 120)">\n'
        f'      <ellipse cx="120" cy="120" rx="100" ry="56" fill="{tint(c, 0.5)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f'      <ellipse cx="120" cy="120" rx="88" ry="44" fill="none" stroke="{shade(c, 0.72)}" stroke-width="2.5"/>\n'
        f'      <path id="mitochondrion-cristae" transform="translate(120 120)" d="{cristae}" fill="none" stroke="{shade(c, 0.65)}" stroke-width="4"/>\n'
        f"    </g>"
    )


def draw_dna(p: list[str]) -> str:
    """DNA 双螺旋：两条反向磷酸骨架 + 碱基对横档。"""
    s1, s2, rung = pick(p, 1), pick(p, 3), pick(p, 2)

    def strand(phase: float) -> str:
        pts = []
        for i in range(0, 61):
            y = 24 + i * (192 / 60)
            x = 120 + 46 * math.sin(phase + y / 34.0)
            pts.append(f"{x:.1f},{y:.1f}")
        return f'M{" L".join(pts)}'

    rungs = []
    for k, y in enumerate(range(38, 216, 26)):
        x1 = 120 + 46 * math.sin(y / 34.0)
        x2 = 120 + 46 * math.sin(math.pi + y / 34.0)
        col = rung if k % 2 == 0 else pick(p, 4)
        rungs.append(
            f'      <line x1="{min(x1, x2):.1f}" y1="{y}" x2="{max(x1, x2):.1f}" y2="{y}" stroke="{col}" stroke-width="8"/>'
        )
    return (
        f'    <g id="dna-base-pairs" stroke-linecap="round">\n' + "\n".join(rungs) + "\n    </g>\n"
        f'    <g id="dna-backbones" fill="none" stroke-width="{SW}">\n'
        f'      <path d="{strand(0.0)}" stroke="{s1}"/>\n'
        f'      <path d="{strand(math.pi)}" stroke="{s2}"/>\n'
        f"    </g>"
    )


def draw_protein(p: list[str]) -> str:
    """球状蛋白：结构域轮廓 + 二级结构示意。"""
    c, c_helix = pick(p, 1), pick(p, 3)
    blob = (
        "M120 40 C155 38 186 62 194 98 C201 130 190 162 164 182 "
        "C140 200 102 202 76 186 C50 170 38 138 46 106 C54 72 84 42 120 40 Z"
    )
    return (
        f'    <g id="protein-domain">\n'
        f'      <path d="{blob}" fill="{tint(c, 0.5)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="protein-secondary-structure" fill="none">\n'
        f'      <polyline points="78,150 92,120 106,150 120,120 134,150 148,120 162,148" stroke="{c_helix}" stroke-width="4.5"/>\n'
        f'      <path d="M140 74 Q168 82 172 110 Q150 108 138 92 Z" fill="{tint(pick(p, 0), 0.3)}" stroke="{pick(p, 0)}" stroke-width="{DETAIL}"/>\n'
        f'      <path d="M66 84 Q86 66 108 72" stroke="{shade(c, 0.72)}" stroke-width="{DETAIL}"/>\n'
        f"    </g>"
    )


def draw_antibody(p: list[str]) -> str:
    """抗体 (IgG)：Y 形重链 + 轻链 + 抗原结合位点。"""
    c_heavy, c_light, c_site = pick(p, 3), pick(p, 1), pick(p, 0)
    return (
        f'    <g id="antibody-heavy-chain" fill="none" stroke="{c_heavy}" stroke-width="13">\n'
        f'      <path d="M120 148 L120 216"/>\n'
        f'      <path d="M120 148 L74 86"/>\n'
        f'      <path d="M120 148 L166 86"/>\n'
        f"    </g>\n"
        f'    <g id="antibody-light-chain" fill="none" stroke="{c_light}" stroke-width="7">\n'
        f'      <path d="M98 116 L74 86"/>\n'
        f'      <path d="M142 116 L166 86"/>\n'
        f"    </g>\n"
        f'    <g id="antibody-hinge" stroke="{shade(c_heavy, 0.65)}" stroke-width="{DETAIL}">\n'
        f'      <line x1="112" y1="158" x2="128" y2="158"/>\n'
        f'      <line x1="112" y1="168" x2="128" y2="168"/>\n'
        f"    </g>\n"
        f'    <g id="antibody-binding-sites">\n'
        f'      <circle cx="72" cy="80" r="14" fill="{tint(c_site, 0.45)}" stroke="{c_site}" stroke-width="4"/>\n'
        f'      <circle cx="168" cy="80" r="14" fill="{tint(c_site, 0.45)}" stroke="{c_site}" stroke-width="4"/>\n'
        f"    </g>"
    )


# ---------------------------------------------------------------- 微生物与血细胞
def draw_virus(p: list[str]) -> str:
    """包膜病毒：囊膜 + 刺突 + 内部基因组。"""
    c_env, c_spike, c_genome = pick(p, 0), pick(p, 3), pick(p, 2)
    spikes = []
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = 120 + 60 * math.cos(a), 120 + 60 * math.sin(a)
        x2, y2 = 120 + 84 * math.cos(a), 120 + 84 * math.sin(a)
        spikes.append(
            f'      <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c_spike}" stroke-width="{DETAIL}"/>\n'
            f'      <circle cx="{x2:.1f}" cy="{y2:.1f}" r="7.5" fill="{c_spike}"/>'
        )
    return (
        f'    <g id="virus-envelope">\n'
        f'      <circle cx="120" cy="120" r="62" fill="{tint(c_env, 0.55)}" stroke="{c_env}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="virus-spikes">\n' + "\n".join(spikes) + "\n    </g>\n"
        f'    <g id="virus-genome" fill="none" stroke="{c_genome}" stroke-width="{DETAIL}">\n'
        f'      <path d="M88 112 Q104 96 118 112 T148 112"/>\n'
        f'      <path d="M92 136 Q106 124 120 136 T150 134"/>\n'
        f"    </g>\n"
        f'    <g id="virus-surface-proteins">\n'
        f'      <circle cx="96" cy="88" r="6" fill="{pick(p, 1)}"/>\n'
        f'      <circle cx="150" cy="146" r="6" fill="{pick(p, 1)}"/>\n'
        f"    </g>"
    )


def draw_bacterium(p: list[str]) -> str:
    """杆菌：荚膜 + 拟核 + 菌毛 + 鞭毛。"""
    c, c_nuc = pick(p, 2), pick(p, 3)
    pili = "".join(
        f'      <line x1="{x}" y1="92" x2="{x}" y2="80" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}"/>\n'
        for x in range(52, 165, 18)
    )
    pili += "".join(
        f'      <line x1="{x}" y1="148" x2="{x}" y2="160" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}"/>\n'
        for x in range(58, 160, 18)
    )
    return (
        f'    <g id="bacterium-flagellum" fill="none" stroke="{c}" stroke-width="4">\n'
        f'      <path d="M176 120 C 198 104 204 140 222 122 C 230 114 230 106 226 100"/>\n'
        f"    </g>\n"
        f'    <g id="bacterium-capsule">\n'
        f'      <rect x="36" y="92" width="142" height="56" rx="28" fill="{tint(c, 0.5)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="bacterium-nucleoid" fill="none" stroke="{c_nuc}" stroke-width="{DETAIL}">\n'
        f'      <path d="M58 120 Q76 104 96 118 T134 118 T162 118"/>\n'
        f"    </g>\n"
        f'    <g id="bacterium-ribosomes">\n'
        f'      <circle cx="66" cy="134" r="3.2" fill="{shade(c, 0.55)}"/>\n'
        f'      <circle cx="104" cy="132" r="3.2" fill="{shade(c, 0.55)}"/>\n'
        f'      <circle cx="146" cy="134" r="3.2" fill="{shade(c, 0.55)}"/>\n'
        f"    </g>\n"
        f'    <g id="bacterium-pili">\n{pili}    </g>'
    )


def draw_red_blood_cell(p: list[str]) -> str:
    """红细胞：双凹圆盘侧面高光。"""
    c = pick(p, 0)
    return (
        f'    <g id="rbc-body">\n'
        f'      <circle cx="120" cy="120" r="86" fill="{c}" stroke="{shade(c, 0.72)}" stroke-width="{SW}"/>\n'
        f'      <ellipse cx="120" cy="120" rx="44" ry="30" fill="{tint(c, 0.45)}"/>\n'
        f"    </g>\n"
        f'    <g id="rbc-highlight" fill="none" stroke="{tint(c, 0.7)}" stroke-width="4">\n'
        f'      <path d="M62 92 Q78 66 106 56"/>\n'
        f"    </g>"
    )


def draw_platelet(p: list[str]) -> str:
    """血小板：不规则小碎片簇。"""
    c = pick(p, 4)
    return (
        f'    <g id="platelet-cluster">\n'
        f'      <circle cx="100" cy="112" r="26" fill="{tint(c, 0.3)}" stroke="{shade(c, 0.72)}" stroke-width="4"/>\n'
        f'      <circle cx="142" cy="98" r="20" fill="{tint(c, 0.45)}" stroke="{shade(c, 0.72)}" stroke-width="4"/>\n'
        f'      <circle cx="132" cy="140" r="17" fill="{tint(c, 0.6)}" stroke="{c}" stroke-width="4"/>\n'
        f"    </g>\n"
        f'    <g id="platelet-granules" fill="{shade(c, 0.55)}">\n'
        f'      <circle cx="98" cy="110" r="3"/>\n'
        f'      <circle cx="108" cy="120" r="2.5"/>\n'
        f'      <circle cx="142" cy="96" r="2.8"/>\n'
        f'      <circle cx="134" cy="140" r="2.4"/>\n'
        f"    </g>"
    )


def draw_immune_cell(p: list[str]) -> str:
    """免疫细胞（淋巴细胞）：大核 + 颗粒。"""
    c_cyto, c_nuc, c_gran = pick(p, 1), pick(p, 3), pick(p, 0)
    return (
        f'    <g id="immune-cytoplasm">\n'
        f'      <circle cx="120" cy="120" r="88" fill="{tint(c_cyto, 0.6)}" stroke="{c_cyto}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="immune-nucleus">\n'
        f'      <path d="M112 62 C150 60 176 88 176 122 C176 158 148 182 112 180 C84 178 66 158 66 130 '
        f'C66 104 84 88 100 88 C112 88 118 96 118 104 C118 96 106 64 112 62 Z" '
        f'fill="{tint(c_nuc, 0.45)}" stroke="{c_nuc}" stroke-width="4"/>\n'
        f"    </g>\n"
        f'    <g id="immune-granules" fill="{c_gran}">\n'
        f'      <circle cx="170" cy="84" r="4"/>\n'
        f'      <circle cx="64" cy="160" r="4"/>\n'
        f'      <circle cx="182" cy="150" r="4"/>\n'
        f'      <circle cx="88" cy="196" r="4"/>\n'
        f"    </g>"
    )


def draw_neuron(p: list[str]) -> str:
    """神经元：胞体 + 树突 + 髓鞘轴突 + 突触小结。"""
    c_soma, c_myelin = pick(p, 3), pick(p, 0)
    return (
        f'    <g id="neuron-axon" fill="none" stroke="{c_soma}" stroke-width="4">\n'
        f'      <path d="M100 118 L204 118"/>\n'
        f'      <path d="M204 118 L214 100"/>\n'
        f'      <path d="M204 118 L218 118"/>\n'
        f'      <path d="M204 118 L214 136"/>\n'
        f"    </g>\n"
        f'    <g id="neuron-dendrites" fill="none" stroke="{c_soma}" stroke-width="4">\n'
        f'      <path d="M58 100 L34 82 M46 91 L38 66"/>\n'
        f'      <path d="M52 120 L24 120 M38 120 L24 134"/>\n'
        f'      <path d="M58 140 L34 160 M46 150 L40 172"/>\n'
        f"    </g>\n"
        f'    <g id="neuron-myelin">\n'
        f'      <rect x="122" y="105" width="20" height="26" rx="12" fill="{tint(c_myelin, 0.3)}" stroke="{c_myelin}" stroke-width="{DETAIL}"/>\n'
        f'      <rect x="150" y="105" width="20" height="26" rx="12" fill="{tint(c_myelin, 0.3)}" stroke="{c_myelin}" stroke-width="{DETAIL}"/>\n'
        f'      <rect x="178" y="105" width="20" height="26" rx="12" fill="{tint(c_myelin, 0.3)}" stroke="{c_myelin}" stroke-width="{DETAIL}"/>\n'
        f"    </g>\n"
        f'    <g id="neuron-soma">\n'
        f'      <circle cx="76" cy="120" r="28" fill="{tint(c_soma, 0.45)}" stroke="{c_soma}" stroke-width="{SW}"/>\n'
        f'      <circle cx="76" cy="120" r="10" fill="{tint(pick(p, 1), 0.4)}" stroke="{shade(c_soma, 0.72)}" stroke-width="{DETAIL}"/>\n'
        f"    </g>\n"
        f'    <g id="neuron-boutons" fill="{c_myelin}">\n'
        f'      <circle cx="216" cy="98" r="6"/>\n'
        f'      <circle cx="222" cy="118" r="6"/>\n'
        f'      <circle cx="216" cy="138" r="6"/>\n'
        f"    </g>"
    )


# ---------------------------------------------------------------- 器官
def draw_brain(p: list[str]) -> str:
    """大脑（俯视）：左右半球 + 中央裂 + 脑沟。"""
    c = pick(p, 0)
    outline = (
        "M120 26 C64 26 34 66 34 116 C34 168 66 208 118 213 L122 213 "
        "C174 208 206 168 206 116 C206 66 176 26 120 26 Z"
    )
    return (
        f'    <g id="brain-hemispheres">\n'
        f'      <path d="{outline}" fill="{tint(c, 0.55)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f'      <line x1="120" y1="30" x2="120" y2="212" stroke="{shade(c, 0.72)}" stroke-width="4"/>\n'
        f"    </g>\n"
        f'    <g id="brain-sulci" fill="none" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}">\n'
        f'      <path d="M104 48 Q70 60 58 92"/>\n'
        f'      <path d="M108 88 Q76 96 66 132"/>\n'
        f'      <path d="M106 132 Q80 142 74 172"/>\n'
        f'      <path d="M108 176 Q88 186 84 200"/>\n'
        f'      <path d="M136 48 Q170 60 182 92"/>\n'
        f'      <path d="M132 88 Q164 96 174 132"/>\n'
        f'      <path d="M134 132 Q160 142 166 172"/>\n'
        f'      <path d="M132 176 Q152 186 156 200"/>\n'
        f"    </g>"
    )


def draw_heart(p: list[str]) -> str:
    """心脏：心体轮廓 + 主动脉弓 + 冠状动脉。"""
    c = pick(p, 0)
    body = (
        "M118 66 C92 38 44 52 46 100 C47 142 84 170 118 212 "
        "C152 170 190 142 190 98 C190 52 144 38 118 66 Z"
    )
    return (
      f'    <g id="heart-aorta" fill="none" stroke="{pick(p, 3)}" stroke-width="11">\n'
      f'      <path d="M104 66 C100 42 122 26 146 26 C164 26 180 34 188 46"/>\n'
      f'      <path d="M122 36 L118 20" stroke-width="7"/>\n'
      f'      <path d="M142 28 L142 14" stroke-width="7"/>\n'
      f'      <path d="M162 30 L168 18" stroke-width="7"/>\n'
      f"    </g>\n"
        f'    <g id="heart-body">\n'
        f'      <path d="{body}" fill="{tint(c, 0.3)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="heart-coronary" fill="none" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}">\n'
        f'      <path d="M80 104 C100 124 132 132 154 112"/>\n'
        f"    </g>"
    )


def draw_liver(p: list[str]) -> str:
    """肝脏：左右叶 + 胆囊。"""
    c, c_gb = pick(p, 0), pick(p, 2)
    return (
        f'    <g id="liver-lobes">\n'
        f'      <path d="M44 118 C44 86 84 62 138 64 C192 66 208 92 200 116 C214 124 214 146 198 158 '
        f'C160 178 96 178 62 158 C46 148 44 132 44 118 Z" '
        f'fill="{tint(c, 0.3)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f'      <path d="M120 66 L118 168" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}" fill="none"/>\n'
        f"    </g>\n"
        f'    <g id="liver-gallbladder">\n'
        f'      <path d="M150 158 C150 148 160 142 168 146 C176 150 178 160 172 168 C166 176 156 176 152 168 C150 164 150 162 150 158 Z" '
        f'fill="{tint(c_gb, 0.3)}" stroke="{shade(c_gb, 0.72)}" stroke-width="{DETAIL}"/>\n'
        f"    </g>"
    )


def draw_lung(p: list[str]) -> str:
    """肺：双肺叶 + 气管 + 支气管。"""
    c, c_air = pick(p, 1), pick(p, 3)
    left = "M112 70 C78 74 54 110 52 158 C51 190 66 205 92 204 C106 203 112 192 112 170 Z"
    right = "M128 70 C162 74 186 110 188 158 C189 190 174 205 148 204 C134 203 128 192 128 170 Z"
    return (
        f'    <g id="lung-lobes">\n'
        f'      <path d="{left}" fill="{tint(c, 0.45)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f'      <path d="{right}" fill="{tint(c, 0.45)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="lung-airway" fill="none" stroke="{c_air}">\n'
        f'      <path d="M111 20 L111 56 M129 20 L129 56" stroke-width="{DETAIL}"/>\n'
        f'      <path d="M120 56 L120 76" stroke-width="7"/>\n'
        f'      <path d="M120 76 L100 100 M120 76 L140 100" stroke-width="6"/>\n'
        f'      <path d="M100 100 L92 124 M100 100 L108 120 M140 100 L148 124 M140 100 L132 120 M92 124 L86 142" stroke-width="{DETAIL}"/>\n'
        f"    </g>"
    )


def draw_kidney(p: list[str]) -> str:
    """肾脏：豆形轮廓 + 肾门 + 输尿管。"""
    c, c_ur = pick(p, 0), pick(p, 3)
    bean = (
        "M148 42 C96 44 60 84 60 128 C60 172 96 206 148 208 "
        "C164 208 170 194 164 178 C158 162 148 152 148 128 "
        "C148 104 158 92 166 76 C174 58 166 41 148 42 Z"
    )
    return (
        f'    <g id="kidney-ureter" fill="none" stroke="{c_ur}" stroke-width="8">\n'
        f'      <path d="M156 146 C176 164 186 188 188 214"/>\n'
        f"    </g>\n"
        f'    <g id="kidney-body">\n'
        f'      <path d="{bean}" fill="{tint(c, 0.3)}" stroke="{c}" stroke-width="{SW}"/>\n'
        f"    </g>\n"
        f'    <g id="kidney-pelvis" fill="none" stroke="{shade(c, 0.65)}" stroke-width="{DETAIL}">\n'
        f'      <path d="M150 108 C138 112 132 120 132 130 C132 140 138 146 152 150"/>\n'
        f"    </g>"
    )


# ---------------------------------------------------------------- 注册表
ELEMENTS: dict[str, dict] = {
    "cell": {"zh": "动物细胞", "fn": draw_cell, "group": "细胞与细胞器"},
    "nucleus": {"zh": "细胞核", "fn": draw_nucleus, "group": "细胞与细胞器"},
    "mitochondrion": {"zh": "线粒体", "fn": draw_mitochondrion, "group": "细胞与细胞器"},
    "dna": {"zh": "DNA 双螺旋", "fn": draw_dna, "group": "分子"},
    "protein": {"zh": "蛋白质", "fn": draw_protein, "group": "分子"},
    "antibody": {"zh": "抗体", "fn": draw_antibody, "group": "分子"},
    "virus": {"zh": "病毒", "fn": draw_virus, "group": "微生物与血细胞"},
    "bacterium": {"zh": "细菌", "fn": draw_bacterium, "group": "微生物与血细胞"},
    "red_blood_cell": {"zh": "红细胞", "fn": draw_red_blood_cell, "group": "微生物与血细胞"},
    "platelet": {"zh": "血小板", "fn": draw_platelet, "group": "微生物与血细胞"},
    "immune_cell": {"zh": "免疫细胞", "fn": draw_immune_cell, "group": "微生物与血细胞"},
    "neuron": {"zh": "神经元", "fn": draw_neuron, "group": "器官与神经"},
    "brain": {"zh": "大脑", "fn": draw_brain, "group": "器官与神经"},
    "heart": {"zh": "心脏", "fn": draw_heart, "group": "器官"},
    "liver": {"zh": "肝脏", "fn": draw_liver, "group": "器官"},
    "lung": {"zh": "肺", "fn": draw_lung, "group": "器官"},
    "kidney": {"zh": "肾脏", "fn": draw_kidney, "group": "器官"},
}
