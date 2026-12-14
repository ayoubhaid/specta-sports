# Upstream code port

The following working generators are ported from [homelessbrian/nuvio-data](https://github.com/homelessbrian/nuvio-data), with verbal reuse permission relayed by the Specta repository owner:

- `scripts/football.py` — football and additional sports schedules, league index, score refresh, and source-quality check.
- `scripts/wrestling.py` — wrestling and boxing schedules.
- `scripts/zuffa.py` — Zuffa Boxing card enrichment used by `wrestling.py`.

The paid-key season logic and JSON schema are retained. Specta adds a free-key path using TheSportsDB's limited league next/previous endpoints and daily event lookups for score refreshes; this produces a rolling subset rather than a full-season archive. Generated feed paths and JSON fields remain compatible with Specta's current parser. Nuvio's unrelated ESPN/R2 pipeline and broad `sportsdb/` feed are not included because the app does not consume them.

Data and logos fetched by these scripts are still governed by their providers' terms. This record documents code permission only.
