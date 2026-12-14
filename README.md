# Specta Sports

Sports schedule generators and feed files for the Specta app. The initial generators are a direct port of the working Nuvio Data scripts, adapted for Specta and kept in their existing JSON format so the app's current parser can consume them.

## Feeds

| Path | Contents |
|---|---|
| `football/index.json` | Supported football and additional sports leagues, teams, and source IDs |
| `football/<league-id>.json` | Fixtures, results, and standings where available |
| `wrestling.json` | Wrestling and boxing event schedule |

These paths preserve the format the Specta app already understands. The app code now points to this repository; installed versions continue using their bundled URL until an updated app build is installed.

## Run locally

Python 3.10+ and the standard library are sufficient.

```sh
TSDB_KEY=your_key python scripts/football.py
TSDB_KEY=your_key python scripts/wrestling.py
```

For a quick score refresh, run `python scripts/football.py --scores`. To inspect source coverage without writing files, run `python scripts/football.py --check`.

The generators default to TheSportsDB's free key (`123`). A paid key can be stored in the `TSDB_KEY` Actions secret to unlock full season feeds. Optional Actions variables are documented in each script header (`FOOTBALL_LEAGUES`, `FOOTBALL_SKIP`, `OTHER_SPORTS`, `OTHER_SKIP`, `FOOTBALL_LOGOS`, `WRESTLING_LOGOS`, and `WRESTLING_LEAGUES`). Never commit credentials.

## GitHub Actions

The `Sports data` workflow automatically refreshes scores every 15 minutes and rebuilds the rolling feed daily. Manual full and score-only runs are also available. Successful runs commit generated JSON here for the app to read. With the free key, football uses the limited next/previous event endpoints; full seasons, tables, and premium live scores are unavailable. Wrestling uses the free tier's day-by-day event lookup. See [source and data-use notes](docs/sources.md).

## Source code and data attribution

The generator code is ported from [homelessbrian/nuvio-data](https://github.com/homelessbrian/nuvio-data), with verbal reuse permission relayed by the Specta repository owner. See [the port record](docs/upstream-port.md) for source files and changes. Event and competition data come from their respective providers and remain subject to those providers' terms; code reuse permission does not grant rights to republish provider data.
