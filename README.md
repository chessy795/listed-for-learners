# Listed for Learners, Missing from Speech

Code and derived results for: Peter Pang (2026). *Listed for Learners, Missing from Speech: Graded Vocabulary and Grammar Lists against YouTube Speech in Chinese, Japanese and Korean.*

The study compares each level of a learner vocabulary or grammar list with a list of the same size ranked by spoken use on half of a YouTube subtitle corpus (YODAS), and scores both on the other half.

**Links**
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24925498
- Archived release (Zenodo): https://doi.org/10.5281/zenodo.24923389
- Author: Peter Pang, Independent Researcher, Hong Kong, ORCID [0009-0006-5503-0604](https://orcid.org/0009-0006-5503-0604)

## Contents

- `paper/` — the paper (Markdown, and PDF).
- `code/` — the scripts.
  - `zh_coverage.py`, `jako_coverage.py`: vocabulary layer (Chinese; Japanese, Korean, English).
  - `grammar_zh.py`, `grammar_ja.py`, `grammar_ko.py`: grammar layer.
  - `audit_zh_frames.py`: draws the Chinese frame sample for the precision audit.
  - `make_fig1.py`: Figure 1.
- `results/` — per-level results as JSON.
  - `*_results*.json`: vocabulary. Suffixes: `_abl` = names and interjections removed; `_spont` = filler-rich subset; `_nikl`, `_topik`, `_hsk2026` = alternative lists; `_aligned` = Chinese with particles and numerals dropped.
  - `*_grammar_results*.json`: grammar. `_excl` = audit-flagged items removed.
  - `grammar_audit*.json` and `audit_verdicts_*.json`: model-judge precision audit (Claude Haiku 5.5 and Gemini). Verdicts are ids with yes/no only.
- `figures/` — Figure 1 (PNG, PDF) and its table.
- `sources/` — where each learner list comes from and its licence.

## Not included

- Subtitle text. Get YODAS from its authors (`espnet/yodas` on Hugging Face) and place the shards under `data/yodas/data/<lang>000/text/`.
- The learner lists themselves. `sources/` gives each download location. Put the HSK 3.0 CSV at `data/syllabus/hsk30/hsk30.csv` and KRDict at `data/krdict_hf/train.parquet`; the other lists go in the folders the scripts name.
- The judged subtitle lines of the audit.

## Running

Python 3.11+, with jieba, opencc, fugashi (unidic), kiwipiepy, lemminflect, spacy, pandas and matplotlib.

```
python zh_coverage.py                 # ALIGN=1, LIST=hsk2026, SPONT=1 select variants
python jako_coverage.py ja            # ko, en; ABL=1, LIST=nikl|topik, SPONT=1
python grammar_ja.py score            # grammar_ko.py score, grammar_zh.py score; EXCL=<regex>
```

## Licence

Code: MIT. Results, figures and paper: CC BY 4.0.
