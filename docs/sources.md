# Sports data sources and publishing review

Track each source Specta uses. A source is **not publishable** until its intended use has been reviewed for this repository's public, downloadable feed.

## Review record

| Source / provider | Intended use | Cache limits | Public redistribution allowed? | Images / marks | Attribution | Status |
|---|---|---|---|---|---|---|
| ESPN public endpoints | Candidate for event schedules and scores already consumed by the app | Confirm applicable terms before feed publishing | Not reviewed for this feed | Exclude provider images by default | To be recorded | Not approved |
| sporting-events.org | Candidate fixture dates for competitions without ESPN coverage | Confirm source terms | Not reviewed for this feed | Exclude | To be recorded | Not approved |
| TheSportsDB | Candidate only if its current plan and terms permit Specta's app and public feed delivery | Subject to provider plan | Not approved for public bulk feed | Image rights are separate | To be recorded | Not approved |
| TheSportsDB-derived Nuvio files | Existing legacy dependency; not a first-party source | Do not treat repository ownership as data ownership | Do not copy into this feed without rights review | Do not copy | Preserve provenance | Migration pending |

## Approval checklist

Before enabling a provider adapter or publishing its data, record:

- Canonical API or dataset URL and the specific endpoints used.
- Provider terms and plan that cover the intended app use.
- Whether caching, transformation, redistribution, and public downloads are permitted.
- Rate limits, update frequency, and retention rules.
- Required source attribution and separate image/logo rights.
- Which fields Specta actually consumes.
- Failure behavior and last-known-good retention.

Do not publish credentials, private cache files, raw responses, or artwork. If a provider allows display in Specta but not public redistribution, the data needs a protected delivery design or must remain out of this public feed.
