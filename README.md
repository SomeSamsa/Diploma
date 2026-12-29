# Adapting mmBERT for Kyrgyz

Diploma project, Software Engineering, AUCA (2026-2027).

**Goal:** improve mmBERT (the multilingual ModernBERT encoder) on Kyrgyz by continued
pretraining on the KyrText corpus, then compare it on Kyrgyz benchmarks with the original mmBERT,
XLM-R and commercial models (ChatGPT, Gemini, Claude).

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

## First result: tokenizer analysis

mmBERT needs 3.09 tokens per Kyrgyz word and 1.77 per Russian word on 14 parallel sentences.
XLM-R needs only 1.60 for Kyrgyz. Wikipedia texts show the same picture (3.45, 1.91 and 1.96).
Details: `notebooks/01_tokenizer_analysis.ipynb`, `results/`.

## Plan and status

| Step | Dates | Status |
|---|---|---|
| Topic, research questions, literature review | Nov - Dec 2026 | done |
| Tokenizer analysis | Dec 2026 | done |
| Data download, fixed test samples, evaluation script | 4 - 10 Jan 2027 | planned |
| Starting point: original mmBERT-base and XLM-R base on all tasks | 11 - 24 Jan | planned |
| ChatGPT, Gemini and Claude on the same examples | 25 - 31 Jan | planned |
| Trial pretraining run, choice of data size and GPU | 1 - 7 Feb | planned |
| Main pretraining on KyrText | 8 - 21 Feb | planned |
| Small synthetic data experiment | 22 - 28 Feb | planned |
| Full benchmark of all versions, error analysis | 1 - 14 Mar | planned |
| MVP and thesis draft | 31 Mar | planned |

## Benchmark

| Task | Metric | Commercial models |
|---|---|---|
| News topics (5 classes) | accuracy | yes |
| KyrgyzNER | F1 | yes |
| BoolQ | accuracy | yes |
| XNLI | accuracy | yes |
| SST-2 | accuracy | no |
| PAWS-X | accuracy | no |

News and KyrgyzNER are the main tasks: their texts were written in Kyrgyz, not translated.
Encoders are fine-tuned on each task, 3 runs each. Commercial models run through their APIs,
with no examples and with 5 examples, on the same fixed test samples.
They are used only for comparison, never to generate training data.

## How to run notebook 01

Install the packages with `pip install -r requirements.txt`, open
`notebooks/01_tokenizer_analysis.ipynb` and run all cells. CPU is enough.
Outputs: `results/tokenizer_stats.csv` and `results/fertility.png`.

## Compute plan

- Kaggle Notebooks for training (free GPU quota, background runs)
- Colab for quick tests
- Checkpoints pushed to a private Hugging Face Hub repo, so a dropped session can resume
