# Automated defect identification for cell phones using language context, linguistic and smoke-word models

Research demonstration by Muhammad Zeeshan Younas, accompanying the 2023 article coauthored with Muhammad Shahid Iqbal Malik and Dmitry I. Ignatov in *Expert Systems with Applications*.

[![Publication](https://img.shields.io/badge/Paper-Expert%20Systems%20with%20Applications-176b87)](https://doi.org/10.1016/j.eswa.2023.120236) ![Python](https://img.shields.io/badge/Python-Model%20training-3776AB) ![JavaScript](https://img.shields.io/badge/JavaScript-Browser%20inference-e4b923) ![Data](https://img.shields.io/badge/Data-Synthetic-087F8C)

## Proposed methodology

The original research identifies performance defects in Apple iPhone and Samsung product reviews using smoke-word n-grams, domain-specific lexicons, part-of-speech tags, discrete emotions, Word2vec and BERT. The primary task is binary classification: performance defect or no defect. The interactive prototype implements the lexical portion using two trained logistic regression models and synthetic examples, with domain-phrase matching to illustrate component evidence. It is not a replication of the complete published framework.

<p align="center">
  <a href="https://mzeeshan7474.github.io/smartphone-defect-discovery-nlp/">
    <img src="assets/simulation-preview.svg" alt="Visual preview of the interactive smartphone defect discovery dashboard" width="100%">
  </a>
</p>
<p align="center">
  <a href="https://mzeeshan7474.github.io/smartphone-defect-discovery-nlp/">
    <img src="https://img.shields.io/badge/%E2%96%B6%20Open%20the%20full%20interactive%20HTML%20simulation-087F8C?style=for-the-badge" alt="Open the full interactive HTML simulation">
  </a>
</p>

*Rendered dashboard preview using actual example predictions. Click to launch the full application after GitHub Pages is enabled.*

## Interactive features

- Analyze custom smartphone reviews or select examples.
- Compare signed lexical n-gram and smoke-only logistic regression predictions.
- Inspect learned smoke-word evidence, component indications and NLP processing steps.
- Replay a synthetic customer feedback stream and export its decisions as CSV.
- Explore selected published results, kept separate from prototype predictions.

The application runs entirely in the browser without an API key. Open `index.html` locally, or enable GitHub Pages using the main branch and root directory.

## Published research findings

The paper collected 52,000 reviews and retained approximately 30,000 after cleaning. The initial annotated training sample comprised 2,000 reviews (1,503 performance-defect and 497 no-defect reviews). The following reported results are **not** measurements of the synthetic prototype.

| Feature configuration | Training-set accuracy (LR) | Validation-set accuracy (LR) |
|---|---:|---:|
| Smoke words | 82.55% | 75.52% |
| POS | 81.90% | 74.50% |
| BERT | 89.55% | 82.37% |
| Word2vec | 89.10% | 83.83% |
| Combined proposed | 90.50% | 85.50% |

Source: Tables 13 and 14 of the published article. The separate smoke-word ranking experiment (Table 8) reported 92.5%, 94.5%, and 95% accuracy for unigram, bigram, and trigram dictionaries respectively, on selected top- and bottom-ranked reviews. These are distinct evaluation protocols.

## Rebuild the demonstration models

```bash
python -m pip install -r requirements.txt
python build.py
python assemble.py
```

`build.py` constructs synthetic review templates and trains two logistic regression models. `assemble.py` embeds their coefficients and feature metadata into the standalone HTML page. The supplied `index.html` is already built. The prototype uses signed phi association as a simplified smoke-word score, not the exact original CC normalization. Neither model has a verified independent generalization benchmark. BERT, Word2vec, POS, emotion and sentiment models are not implemented in this release. Component labels are illustrative phrase matches, not trained subtype predictions.

## Repository contents

| File | Purpose |
|---|---|
| `index.html` | Self-contained interactive simulator |
| `template.html` | Dashboard template and browser inference logic |
| `build.py` | Synthetic data generation and model training |
| `model.json` | Exported coefficients and feature metadata |
| `assemble.py` | HTML assembly |
| `published_results.csv` | Selected published results |
| `assets/simulation-preview.svg` | Dashboard preview graphic |
| `CITATION.cff` | Article citation metadata |

## Project contributor

**Muhammad Zeeshan Younas** — Project owner. The original publication has three authors, all credited in the citation below.

## Cite this article

If you use this research or find the interactive simulation useful in your work, please cite the paper as follows:

Younas, M.Z., Malik, M.S.I. and Ignatov, D.I., 2023. Automated defect identification for cell phones using language context, linguistic and smoke-word models. *Expert Systems with Applications*, *227*, p.120236.

[https://doi.org/10.1016/j.eswa.2023.120236](https://doi.org/10.1016/j.eswa.2023.120236)
