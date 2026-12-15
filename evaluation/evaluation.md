# Evaluation — dataset-level, not model scores

No model was trained for this submission, so no model before/after score is claimed. Evaluation compares the original seed, the raw Adaption expansion and the curated dataset.

## Counts

- Original seed: 30 instruction/response pairs.
- Raw Adaption expansion: 300 rows (30 original + 270 similar).
- Curated dataset: 159 rows (30 seed + 129 kept expanded rows).
- Removed during curation: 116 rows, mainly domain drift and duplicates.
- Held for manual review and excluded from curated data: 25 rows, including ambiguous relevance and possible unsupported benchmarks/targets.
- Every raw and curated completion contains both “Next check” and “Caveat”, so surface style was preserved.

## Main finding: style preserved, domain drifted

Adaption was set to Same Task 270, Same Domains 0 and Other Domains 0. Despite that, many generated rows moved from small-seller e-commerce analytics into unrelated business areas such as insurance, healthcare invoicing, aviation, real estate, sponsorship, enterprise SaaS and agricultural supply chains. Some answers also introduced unsupported benchmark ranges, for example returning customers comprising 60–80% of total sales and an ideal repeat-purchase-rate range. Those rows were excluded from the curated dataset.

The curation log records a keep/review/remove decision and reason for every one of the 300 raw rows. Ambiguous rows were excluded rather than silently kept. No answers were rewritten during curation.

## Held-out prompt coverage

The 10 held-out prompts were kept out of the seed. A simple token-overlap check against prompt wording found closer curated neighbours for at-risk RFM customers, new versus repeat customer reporting, and free-shipping/AOV testing. Coverage did not clearly improve for ad-versus-organic conversion diagnosis, checkout-versus-product-page diagnosis, revenue concentration, courier-caused returns, retained revenue after refunds, reorder prioritisation with limited cash, or missing customer IDs. This is a coverage check only; it does not prove that a trained model would answer those prompts correctly.

## Limitations

- Keyword-based curation is auditable but imperfect; kept rows still need human correctness review before production training.
- The curated set remains English-only and educational, not financial or business advice.
- No AutoScientist model was trained, and no benchmark claim is made.
