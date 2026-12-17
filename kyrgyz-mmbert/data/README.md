# Data

| Dataset | Used for | Size | Source | License / note |
|---|---|---|---|---|
| KyrText | continued pretraining | 680.5M words | Chubakov, LoResLM 2026: https://aclanthology.org/2026.loreslm-1.39 | released by the author; download location to confirm |
| Kyrgyz Wikipedia | tokenizer analysis | first 200 articles | Hugging Face `wikimedia/wikipedia`, config `20231101.ky` | CC BY-SA |
| KyrgyzNER | NER evaluation | 10,900 sentences, 27 entity types | https://datacollective.mozillafoundation.org/datasets/cmihefmde01vxmd07djfchz51 | CC-BY-NC-SA-4.0 |
| XNLI, BoolQ, SST-2, PAWS-X (Kyrgyz) | sentence-level evaluation | per paper | KyrText paper | same setup as baselines |
| Kyrgyz news classification | extra evaluation | see paper | https://arxiv.org/abs/2308.15952 | see paper |
| Synthetic Kyrgyz text (optional) | extra pretraining data | small batches | generated with open-weight models | permissive licenses only (e.g. Apache 2.0) |
| `sample_parallel_ky_ru_en.csv` | fair tokenizer comparison | 14 sentences | written for this project | - |

`raw/` and `processed/` are for local copies and are not committed to git.
