# Specta Sports Data

Specta-owned contracts and generation pipeline for sports schedules and event data consumed by Specta apps.

This repository is the home for the **feed format, normalization, validation, and publishing workflow**. It is being set up to replace Specta's dependency on sports JSON hosted by `homelessbrian/nuvio-data`.

## Data ownership and sources

Owning this repository does not automatically grant rights to redistribute data from another provider. Before a source is used to publish a downloadable feed, record its terms, attribution requirements, caching limits, and redistribution rights in [docs/sources.md](docs/sources.md).

Do not commit provider API keys, private caches, images, or bulk provider payloads. Keep source-specific credentials in GitHub Actions secrets. Publish only data that is permitted for this delivery model.

The initial feed contract and publishing pipeline are being established first. The Android app will not be switched to this feed until it contains validated, useful data and its source permissions are clear.

## Planned feed

The stable, versioned public endpoint will be:

- `public/v1/manifest.json`
- `public/v1/events.json`

The manifest identifies the schema version, generation time, data coverage, and published files. Events use stable Specta IDs and normalized sport, competition, participant, time, and state fields. See [schemas](schemas/).

## Repository layout

- `schemas/`: versioned JSON Schema contracts.
- `sources/`: reviewed, permitted source inputs or source configuration.
- `scripts/`: normalizers and feed validation/build tools.
- `public/`: generated, app-readable feed output only.
- `.github/workflows/`: validation and scheduled/manual publishing automation.
- `docs/sources.md`: provider inventory, permitted use, attribution, and coverage.

## Development

The generator and validation commands will be documented here as they are added. Changes to schemas or source adapters must be validated before publishing. A failed or incomplete refresh must never replace the last known-good feed.

## Rollout

1. Establish the schema and data-source rights for each coverage gap.
2. Add a generator for sources that may be published through this feed.
3. Validate generated output and publish atomically with a freshness manifest.
4. Integrate Specta's app with the new endpoints, retaining local cache and stale-feed fallback.
5. Remove the old Nuvio-hosted URLs after the new feeds have been verified in the app.
