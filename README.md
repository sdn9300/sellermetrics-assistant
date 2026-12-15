# SellerMetrics Assistant — e-commerce analytics instruction dataset

## Use case and audience

Small D2C and marketplace sellers, and junior analysts supporting them, often have sales, GA4 and dashboard numbers but do not know what the numbers mean or what to check next. SellerMetrics Assistant is an English instruction dataset for explaining e-commerce KPIs in plain language: meaning first, then formula where relevant, interpretation, one next data check and one caveat. It is designed not to invent benchmarks or guarantee business outcomes.

## Files

- `data/original-seed.csv` — 30 original instruction/response pairs, unchanged.
- `data/raw-adaption-expansion.csv` — the 300-row file downloaded from Adaption, unchanged.
- `data/curated-dataset.csv` — 159 rows: the 30 seed rows plus 129 expanded rows kept after curation.
- `data/curation-log.csv` — keep/review/remove decision and reason for every raw row.
- `evaluation/held-out-prompts.csv` — 10 prompts kept out of the seed.
- `evaluation/evaluation.md` — honest dataset-level evaluation.
- `evaluation/curation-summary.json` — machine-readable counts.
- `demo/README.md` — text-form demo evidence; screenshots omitted from GitHub upload.

## Seed design

The seed contains six pairs in each of five categories: customer segments and RFM; funnel and conversion; sales, revenue and pricing; returns, refunds and operations; and inventory, dashboards and data quality. Columns are `instruction`, `input` and `output`; `input` is intentionally empty because each instruction is self-contained.

## How Adaption was used

The seed was uploaded to Adaption Adaptive Data, **Expand Your Dataset**, as an Instruction dataset. Only Expand was selected; Translate and Localize were left off. Columns were mapped as `instruction` to prompt and `output` to completion, with empty `input` unmapped and context set to None. Expansion settings were Same Task 270, Same Domains 0 and Other Domains 0, for 300 rows total at a shown cost of 3 credits against a 1,000-credit balance. The first job failed without a stated reason; Retry relaunched it and it succeeded. The downloaded raw file is included unchanged.

## Curation and evaluation

The raw expansion preserved the Next check/Caveat response style but drifted beyond e-commerce into unrelated business domains, despite Other Domains being set to 0. I therefore submit the raw expansion as evidence plus a curated dataset. Of 270 generated rows, 129 were kept as clearly e-commerce/customer analytics, 116 were removed mainly for domain drift or duplication, and 25 ambiguous or possible unsupported-benchmark rows were held for manual review and excluded. No answers were rewritten. See `evaluation/evaluation.md` for the full method, held-out coverage check and limitations. No model was trained, so no model before/after score is claimed.

## Data source, AI disclosure and licence

The seed examples were created for this challenge. No personal, confidential, scraped or copyrighted text was used. AI assistance disclosure: an AI assistant (Muse) helped draft seed responses, structure, curation rules and this README under the participant's direction; Adaption generated the expansion rows; the participant reviewed the material before submission. Dataset licence: CC BY 4.0, attribution to Soumyadeep Nath.

## Demo

See `demo/README.md` for text-form evidence covering the failed first job, successful expansion, Measure page, and View preview showing drifted rows beside originals.

## Limitations

- Small seed dataset; coverage is limited to five analytics categories.
- English only.
- Educational explanations only, not financial or business advice.
- Keyword-based curation is auditable but imperfect; kept rows need human correctness review before production training.
- No AutoScientist model was trained in this submission.

## Team

Solo participant: Soumyadeep Nath.
