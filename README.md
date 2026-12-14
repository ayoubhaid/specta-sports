# Specta Sports Data

Specta-owned contracts and generation pipeline for sports schedules and event data consumed by Specta apps.

This repository is the home for the **feed format, normalization, and publishing workflow**. It is being set up to replace Specta's dependency on sports JSON hosted by `homelessbrian/nuvio-data`.

## Data ownership and sources

Owning this repository does not automatically grant rights to redistribute data from another provider. Before a source is used to publish a downloadable feed, record its terms, attribution requirements, caching limits, and redistribution rights in [docs/sources.md](docs/sources.md).

Do not commit provider API keys, private caches, images, or bulk provider payloads. Keep source-specific credentials in GitHub Actions secrets. Publish only data that is permitted for this delivery model.

The repository currently contains the v1 contract and a normalizer for reviewed, normalized event inputs. **It does not yet fetch provider data or publish a live feed.** The Android app will not be switched to this feed until an authorized source adapter generates useful, validated data.

## Feed contract

The versioned public endpoints will be:

- `public/v1/manifest.json`
- `public/v1/events.json`

The manifest identifies the schema version, generation time, event count, and source names. Events use stable IDs and normalized sport, competition, participant, time, and state fields. See [schemas/v1](schemas/v1/).

## Build a reviewed input file

Python 3.10+, standard library only:

```sh
python scripts/build_feed.py --source examples/events.input.example.json --output /tmp/specta-sports-feed
```

The example is synthetic and must not be published as sports data. The generator rejects empty feeds and duplicate event IDs, normalizes timestamps to UTC, then writes `events.json` and `manifest.json` using atomic file replacement. Real source adapters and feed-schema validation are still to be added.

## Repository layout

- `schemas/`: versioned JSON Schema contracts.
- `sources/`: reviewed, permitted source inputs or source configuration.
- `scripts/`: normalizers and feed validation/build tools.
- `public/`: generated, app-readable feed output only.
- `.github/workflows/`: validation and scheduled/manual publishing automation, to be added with the first approved source adapter.
- `docs/sources.md`: provider inventory, permitted use, attribution, and coverage.

A failed or incomplete refresh must never replace the last known-good feed.

## Rollout

1. Establish data rights for each coverage gap, starting with non-league football and wrestling/boxing currently downloaded from the Nuvio data files.
2. Add adapters for sources that may be used to publish a public feed; record coverage and update freshness.
3. Validate generated output and publish atomically with a freshness manifest.
4. Integrate Specta's app with the new endpoints, retaining local cache and stale-feed fallback.
5. Remove the old Nuvio-hosted URLs only after the replacement feeds have been verified in the app.
