# Adapting mmBERT for Kyrgyz

Diploma project, Software Engineering, AUCA (2026-2027).

**Goal:** improve mmBERT (the multilingual ModernBERT encoder) on Kyrgyz by continued
pretraining on the KyrText corpus, then compare it with the published KyrText baselines
(mBERT, XLM-R, DeBERTaV3, RoBERTa) on Kyrgyz benchmarks.

Paper draft (abstract, literature review, data, method, plan, risks):
[Adapting mmBERT for Kyrgyz: mid-semester report (Google Docs)](https://docs.google.com/document/d/1QKr1JTDfpicTX_vbOIFtbUk-cuJszAjYB3hXZX7CAis/edit)

## Structure

```
Dimploma/
├── README.md                  this file
├── requirements.txt
├── data/
│   ├── README.md              datasets used, sources, licenses
│   ├── sample_parallel_ky_ru_en.csv   14 parallel sentences for the tokenizer test
│   ├── raw/                   downloaded data (not committed)
│   └── processed/             tokenized data (not committed)
├── notebooks/
│   └── 01_tokenizer_analysis.ipynb    how mmBERT splits Kyrgyz vs Russian/English
├── src/
│   └── tokenizer_stats.py     fertility / split-rate functions (same as notebook)
├── results/                   tables and charts produced by notebooks
└── paper/
    └── README.md              link to the paper draft
```

## Status (December 2026)

| Step | Status |
|---|---|
| Topic, research questions, literature review | done |
| Data and benchmark selection, compute plan | done |
| 01 Tokenizer analysis | notebook ready, results in `results/` after running |
| 02 Baseline fine-tuning of mmBERT | planned, late Dec - mid Jan |
| 03 Continued pretraining on KyrText | planned, mid Jan - mid Feb |
| 04 Synthetic data (optional) | planned, Feb |
| 05 Evaluation vs baselines | planned, Feb - Mar |
| MVP and thesis draft | due 31 March 2027 |

## How to run notebook 01

Open `notebooks/01_tokenizer_analysis.ipynb` in Google Colab or Kaggle and run all cells.
CPU is enough. Outputs: `results/tokenizer_stats.csv` and `results/fertility.png`.

## Compute plan

- Kaggle Notebooks for training (free GPU quota, background runs)
- Colab for quick tests
- Checkpoints pushed to a private Hugging Face Hub repo, so a dropped session can resume
