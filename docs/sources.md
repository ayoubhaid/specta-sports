# Source inventory and publishing controls

## Current generators

| Source | Used by | Data in generated files | Status |
|---|---|---|---|
| TheSportsDB | `scripts/football.py`, `scripts/wrestling.py` | League metadata, teams, schedules, scores, standings, and event metadata | Generator ported; review current plan terms and public redistribution rights before publishing generated files |
| Wikipedia | `scripts/zuffa.py` | Zuffa Boxing card dates, headliners, and bout summaries supplementing TheSportsDB | Used by the wrestling/boxing generator; review applicable reuse and attribution requirements before public feed publishing |

The scripts preserve source attribution in their generated metadata and output summaries. Team badges and league logos are filtered by the source scripts and should only be enabled after checking the relevant image rights.

## Publishing rule

The repository is public. Generated JSON committed here is publicly downloadable. Code reuse permission from the Nuvio repository owner covers the generator code as relayed by the Specta owner; it does not establish redistribution rights for TheSportsDB or Wikipedia content. The GitHub Actions workflow therefore defaults to generating without committing output. Enable `publish` only after recording the specific provider terms and permitted use here.

Before enabling public publishing, record the provider plan and terms URL, permitted caching and transformation, redistribution conditions, required attribution, rate limits, image rights, and the approved feed fields. Do not commit credentials, raw response caches, or artwork.
