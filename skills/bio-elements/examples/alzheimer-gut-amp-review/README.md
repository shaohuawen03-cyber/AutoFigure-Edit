# AD gut microbiome antimicrobial peptides · assembled SVG review figure

This is a reproducible composition test for the workflow: **draw biological elements first, then assemble them without modifying their original SVG paths**.

- Main figure: [ad_gut_microbiome_amp_review.svg](ad_gut_microbiome_amp_review.svg)
- Preview: `ad_gut_microbiome_amp_review.png`
- Reproducible assembly: `build_review_figure.py`
- Palette: Nature Publishing Group (NPG / ggsci)

## Assembly contract

The composition script imports the element registry from `skills/bio-elements/src/elements.py`. Each biological asset is inserted verbatim from its registered `draw_*` function and receives **only** an outer `translate(...) scale(...)` transform.

No path `d`, fill, stroke, internal subgroup, or other original element property is rewritten by the composition step. In the final SVG, find `data-source-element="bio-..."` on each `assembled-*` group to trace each placed asset back to its source element.

The current figure contains 11 placed biological assets, including `brain`, `cell`, `bacterium`, `protein`, `dna`, and `immune_cell`. Layout-only graphics such as cards, arrows, the feature matrix, bar chart, and barrier schematic remain separate composition-layer groups.

## Narrative

1. Clinical AD and healthy-control cohort;
2. Stool metagenome/metatranscriptome and AMP candidate profiling;
3. Deep-learning feature integration and validation;
4. Differential AMP output / risk score;
5. A clearly labelled, testable gut–brain axis hypothesis.

The proposed mechanism is an association-driven hypothesis, not a causal assertion. It requires longitudinal sampling, functional assays, and independent validation.

## Build and validate

```bash
cd skills/bio-elements/examples/alzheimer-gut-amp-review
python build_review_figure.py
python -c "import xml.etree.ElementTree as E; E.parse('ad_gut_microbiome_amp_review.svg'); print('SVG XML OK')"
```

The result is a pure-vector SVG with editable semantic groups. It can be opened in a browser, Illustrator, Inkscape, svg-edit, or passed into an AutoFigure-Edit SVG editing workflow.
