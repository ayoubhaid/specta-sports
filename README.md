# Specta Sports

Sports schedule generators and feed files for the Specta app. The initial generators are a direct port of the working Nuvio Data scripts, adapted for Specta and kept in their existing JSON format so the app's current parser can consume them.

## Feeds

| Path | Contents |
|---|---|
| `football/index.json` | Supported football and additional sports leagues, teams, and source IDs |
| `football/<league-id>.json` | Fixtures, results, and standings where available |
| `wrestling.json` | Wrestling and boxing event schedule |

These paths mirror the legacy Nuvio feed paths. The app still uses its existing feed URL until Specta has a populated feed and the integration is deliberately switched.

## Run locally

Python 3.10+ and the standard library are sufficient.

```sh
TSDB_KEY=your_key python scripts/football.py
TSDB_KEY=your_key python scripts/wrestling.py
```

For a quick score refresh, run `python scripts/football.py --scores`. To inspect source coverage without writing files, run `python scripts/football.py --check`.

The generators accept `TSDB_KEY`. Optional GitHub Actions variables are documented in each script header (`FOOTBALL_LEAGUES`, `FOOTBALL_SKIP`, `OTHER_SPORTS`, `OTHER_SKIP`, `FOOTBALL_LOGOS`, `WRESTLING_LOGOS`, and `WRESTLING_LEAGUES`). Keep credentials in Actions secrets; never commit them.

## GitHub Actions

The `Sports data` workflow supports manual full and score-only runs and scheduled refreshes. It does not publish generated provider data by default. Review [source and data-use notes](docs/sources.md) and enable the workflow's publication input only after the selected provider terms have been reviewed for public redistribution.

## Source code and data attribution

The generator code is ported from [homelessbrian/nuvio-data](https://github.com/homelessbrian/nuvio-data), with verbal reuse permission relayed by the Specta repository owner. See [the port record](docs/upstream-port.md) for source files and changes. Event and competition data come from their respective providers and remain subject to those providers' terms; code reuse permission does not grant rights to republish provider data.
