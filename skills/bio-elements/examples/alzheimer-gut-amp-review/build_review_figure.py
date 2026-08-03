#!/usr/bin/env python3
"""AD gut-microbiome review figure assembled from *unchanged* bio-elements.

Assembly rule: every biological icon is emitted directly by its registered
bio-elements draw function.  The composition layer only adds a translation
and uniform scale around that SVG fragment; it never edits an element path,
fill, stroke, or its internal semantic groups.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SKILL_ROOT = HERE.parents[1]
sys.path.insert(0, str(SKILL_ROOT))
from src.elements import ELEMENTS
from src.sci_style import get_palette

OUT = HERE / "ad_gut_microbiome_amp_review.svg"
P = get_palette("npg")
# Explicit semantic assignment from the unchanged NPG palette.
RED, BLUE, TEAL, NAVY, ORANGE, PURPLE, MINT = P[:7]
INK, BG, BORDER = "#25364A", "#F7F9FC", "#D8E0EA"


def icon(name: str, x: float, y: float, size: float, instance: str) -> str:
    """Insert the registered SVG element verbatim, with positioning only."""
    body = ELEMENTS[name]["fn"](P)
    scale = size / 240
    return (
        f'<g id="assembled-{instance}" data-source-element="bio-{name}" '
        f'transform="translate({x} {y}) scale({scale:.6f})">\n{body}\n</g>'
    )

# The following are unmodified elements from skills/bio-elements/src/elements.py.
cohort_brain = icon("brain", 98, 212, 142, "cohort-brain")
cohort_cell = icon("cell", 244, 235, 94, "cohort-cell")
bacteria_a = icon("bacterium", 468, 190, 100, "bacterium-a")
bacteria_b = icon("bacterium", 574, 255, 82, "bacterium-b")
bacteria_c = icon("bacterium", 652, 184, 92, "bacterium-c")
amp_protein = icon("protein", 536, 366, 150, "amp-protein")
dna = icon("dna", 750, 190, 110, "sequence-dna")
immune = icon("immune_cell", 1050, 187, 150, "immune-cell")
neuron = icon("neuron", 1020, 590, 160, "neuron")
brain_final = icon("brain", 1230, 585, 165, "brain-outcome")
mechanism_bacterium = icon("bacterium", 155, 600, 120, "mechanism-bacterium")
mechanism_protein = icon("protein", 420, 594, 140, "mechanism-protein")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="900" viewBox="0 0 1500 900" role="img" aria-labelledby="title description">
<title id="title">Deep learning analysis of antimicrobial peptide signatures in the Alzheimer’s disease gut microbiome</title>
<desc id="description">A review figure assembled from unmodified biological SVG elements: clinical cohort, microbiome and antimicrobial peptides, machine learning, and a testable gut-brain axis.</desc>
<defs>
 <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{NAVY}"/></marker>
 <style>.txt&#123;font-family:Arial,Helvetica,sans-serif&#125; .h1&#123;font-size:29px;font-weight:700&#125; .h2&#123;font-size:19px;font-weight:700&#125; .body&#123;font-size:15px&#125; .small&#123;font-size:13px&#125; .panel&#123;fill:#FFF;stroke:{BORDER};stroke-width:2&#125; .flow&#123;fill:none;stroke:{NAVY};stroke-width:3.5;stroke-linecap:round;marker-end:url(#arrow)&#125;</style>
</defs>
<rect width="1500" height="900" fill="{BG}"/>
<!-- Header -->
<g id="header"><rect x="0" y="0" width="1500" height="94" fill="{NAVY}"/><text x="750" y="41" text-anchor="middle" class="txt h1" fill="white">Deep learning reveals antimicrobial peptide signatures in the AD gut microbiome</text><text x="750" y="69" text-anchor="middle" class="txt body" fill="#EAF2F8">Clinical cohort  →  microbiome &amp; AMP profiling  →  interpretable learning  →  testable gut–brain biology</text></g>
<!-- Main pipeline: composition cards only; source elements remain verbatim within assembled-* groups. -->
<g id="clinical-cohort-card"><rect class="panel" x="35" y="125" width="330" height="420" rx="20"/><rect x="35" y="125" width="330" height="48" rx="20" fill="{NAVY}"/><text x="200" y="156" text-anchor="middle" class="txt h2" fill="white">01  Clinical cohort</text>
 <text x="70" y="202" class="txt h2">AD and matched healthy controls</text>{cohort_brain}{cohort_cell}
 <g id="cohort-legend"><rect x="66" y="402" width="268" height="105" rx="12" fill="#F4F7FB" stroke="#D8E0EA"/><circle cx="88" cy="432" r="7" fill="{TEAL}"/><text x="104" y="437" class="txt body">Healthy control (HC)</text><circle cx="88" cy="464" r="7" fill="{RED}"/><text x="104" y="469" class="txt body">Alzheimer’s disease (AD)</text><text x="88" y="494" class="txt small">Stool sample · cognitive score · diet/medication</text></g></g>
<path d="M375 335H415" class="flow"/>
<g id="microbiome-card"><rect class="panel" x="425" y="125" width="405" height="420" rx="20"/><rect x="425" y="125" width="405" height="48" rx="20" fill="{TEAL}"/><text x="628" y="156" text-anchor="middle" class="txt h2" fill="white">02  Gut microbiome and AMP profile</text>
 <text x="455" y="207" class="txt h2">Stool metagenome / metatranscriptome</text>{bacteria_a}{bacteria_b}{bacteria_c}
 <path d="M463 332H791" stroke="#B9E2DA" stroke-width="2" stroke-dasharray="5 6"/>
 <text x="465" y="360" class="txt h2">Candidate antimicrobial peptides</text>{amp_protein}
 <text x="465" y="517" class="txt small">Sequence · abundance · microbial origin · functional annotation</text></g>
<path d="M840 335H880" class="flow"/>
<g id="learning-card"><rect class="panel" x="890" y="125" width="330" height="420" rx="20"/><rect x="890" y="125" width="330" height="48" rx="20" fill="{PURPLE}"/><text x="1055" y="156" text-anchor="middle" class="txt h2" fill="white">03  Deep-learning integration</text>
 <text x="920" y="207" class="txt h2">Multimodal input features</text>{dna}
 <g id="feature-matrix" transform="translate(930 350)"><rect width="112" height="104" rx="5" fill="#F4F1FA" stroke="{PURPLE}" stroke-width="2"/><path d="M0 26H112M0 52H112M0 78H112M28 0V104M56 0V104M84 0V104" stroke="#C8C1DB"/><rect x="29" y="27" width="26" height="24" fill="{RED}"/><rect x="57" y="53" width="26" height="24" fill="{TEAL}"/><rect x="85" y="1" width="26" height="24" fill="{ORANGE}"/></g>
 <g id="neural-network" fill="none" stroke="#AFA6C8" stroke-width="2"><path d="M1060 370L1115 350M1060 370L1115 405M1060 425L1115 350M1060 425L1115 405M1128 350L1180 388M1128 405L1180 388"/></g><g fill="#EEEAF6" stroke="{PURPLE}" stroke-width="3"><circle cx="1060" cy="370" r="12"/><circle cx="1060" cy="425" r="12"/><circle cx="1115" cy="350" r="12"/><circle cx="1115" cy="405" r="12"/></g><circle cx="1180" cy="388" r="14" fill="{PURPLE}"/>
 <text x="1055" y="487" text-anchor="middle" class="txt small">Classification · feature attribution · external validation</text></g>
<path d="M1230 335H1270" class="flow"/>
<g id="discovery-card"><rect class="panel" x="1280" y="125" width="185" height="420" rx="20"/><rect x="1280" y="125" width="185" height="48" rx="20" fill="{RED}"/><text x="1372" y="156" text-anchor="middle" class="txt h2" fill="white">04  Output</text>
 <text x="1305" y="210" class="txt h2">AMP signature</text><path d="M1310 345H1438M1310 245V345" stroke="{INK}" stroke-width="2"/><rect x="1324" y="306" width="16" height="39" fill="{TEAL}"/><rect x="1352" y="270" width="16" height="75" fill="{RED}"/><rect x="1380" y="289" width="16" height="56" fill="{TEAL}"/><rect x="1408" y="253" width="16" height="92" fill="{RED}"/>
 <text x="1372" y="375" text-anchor="middle" class="txt small">AD vs HC differential abundance</text><rect x="1301" y="405" width="143" height="92" rx="12" fill="#FDF0ED" stroke="{RED}" stroke-width="2"/><text x="1372" y="438" text-anchor="middle" class="txt body">Risk score</text><text x="1372" y="464" text-anchor="middle" class="txt small">AUC · calibration</text></g>
<!-- Mechanistic assembly: five original bio-elements placed as separate unchanged assets. -->
<g id="mechanism-strip"><rect class="panel" x="35" y="585" width="1430" height="265" rx="20"/><text x="68" y="624" class="txt h2">A testable gut–brain axis hypothesis</text><text x="68" y="648" class="txt small">Association signals should be tested by longitudinal sampling, functional assays, and independent validation.</text>
 {mechanism_bacterium}<text x="215" y="776" text-anchor="middle" class="txt body">Microbial dysbiosis</text><path d="M285 692H390" class="flow"/>
 {mechanism_protein}<text x="490" y="776" text-anchor="middle" class="txt body">AMP perturbation</text><path d="M570 692H680" class="flow"/>
 <g id="barrier-symbol" transform="translate(705 645)"><rect width="105" height="85" rx="12" fill="#E6F6F2" stroke="{TEAL}" stroke-width="3"/><path d="M24 12V73M52 12V73M80 12V73" stroke="{TEAL}" stroke-width="12" stroke-linecap="round"/><path d="M8 7L97 78" stroke="{RED}" stroke-width="5"/></g><text x="757" y="776" text-anchor="middle" class="txt body">Barrier disruption</text><path d="M825 692H930" class="flow"/>
 <g transform="translate(-20 400)">{immune}</g><text x="1105" y="776" text-anchor="middle" class="txt body">Immune activation</text><path d="M1190 692H1220" class="flow"/>
 {brain_final}<text x="1312" y="776" text-anchor="middle" class="txt body">Neuroinflammation</text>
</g>
<text x="40" y="882" class="txt small" fill="#637083">Pure SVG · biological elements inserted unchanged from bio-elements skill · NPG scientific palette</text><text x="1460" y="882" text-anchor="end" class="txt small" fill="#637083">AutoFigure-Edit assembly test</text>
</svg>'''
OUT.write_text(svg, encoding="utf-8")
print(OUT)
