# Source inventory and publishing controls

## Current generators

| Source | Used by | Data in generated files | Status |
|---|---|---|---|
| TheSportsDB | `scripts/football.py`, `scripts/wrestling.py` | League metadata, teams, schedules, scores, standings, and event metadata | Uses the public free key by default; coverage is restricted by free endpoint limits |
| Wikipedia | `scripts/zuffa.py` | Zuffa Boxing card dates, headliners, and bout summaries supplementing TheSportsDB | Used by the wrestling/boxing generator; review applicable reuse and attribution requirements before public feed publishing |

The scripts preserve source attribution in their generated metadata and output summaries. Team badges and league logos are filtered by the source scripts and should only be enabled after checking the relevant image rights.

## Publishing rule

The repository and generated JSON are public. Code reuse permission from the Nuvio repository owner covers generator code as relayed by the Specta owner; it does not establish rights to TheSportsDB or Wikipedia content. TheSportsDB's current terms say its free API is for development and testing and require a paid plan for an app published in an app store. Confirm your intended app distribution and feed delivery comply with the [current terms](https://api.thesportsdb.com/docs_terms_of_use.php). The workflow uses key `123` by default and needs no secret to run.

The free key provides a narrow rolling event window for football; full seasons, standings, and premium live scores require a paid key. Do not commit credentials, raw response caches, or artwork. Team and competition logos remain omitted unless explicitly cleared.
