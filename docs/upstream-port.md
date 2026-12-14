# Upstream code port

The following working generators are ported from [homelessbrian/nuvio-data](https://github.com/homelessbrian/nuvio-data), with verbal reuse permission relayed by the Specta repository owner:

- `scripts/football.py` — football and additional sports schedules, league index, score refresh, and source-quality check.
- `scripts/wrestling.py` — wrestling and boxing schedules.
- `scripts/zuffa.py` — Zuffa Boxing card enrichment used by `wrestling.py`.

The original implementation and its data-source behavior are retained. Changes in this repository are limited to Specta-facing descriptions, HTTP identification, workflow wiring, and documentation. Generated feed paths and JSON fields remain compatible with the Specta app's current legacy parser. Nuvio's unrelated ESPN/R2 pipeline and its broad `sportsdb/` feed are not included because the app does not currently consume them.

Data and logos fetched by these scripts are still governed by their providers' terms. This record documents code permission only.
