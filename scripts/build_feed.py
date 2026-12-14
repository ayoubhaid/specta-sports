#!/usr/bin/env python3
"""Validate normalized source events and atomically generate the public v1 feed."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
from typing import Any


STATES = {"scheduled", "live", "final", "postponed", "cancelled", "unknown"}


def timestamp(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field} must be an ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} is not a valid ISO-8601 timestamp: {value}") from exc
    if parsed.tzinfo is None:
        raise ValueError(f"{field} must include a timezone")
    return parsed.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def normalize_event(value: Any, index: int) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"events[{index}] must be an object")
    required = ("id", "sport", "competitionId", "title", "startTime", "state", "participants", "source")
    for field in required:
        if field not in value:
            raise ValueError(f"events[{index}] is missing {field}")
    for field in ("id", "sport", "competitionId", "title", "source"):
        if not isinstance(value[field], str) or not value[field].strip():
            raise ValueError(f"events[{index}].{field} must be a non-empty string")
    if value["state"] not in STATES:
        raise ValueError(f"events[{index}].state must be one of: {', '.join(sorted(STATES))}")
    if not isinstance(value["participants"], list):
        raise ValueError(f"events[{index}].participants must be an array")

    participants = []
    for pindex, participant in enumerate(value["participants"]):
        if not isinstance(participant, dict) or not isinstance(participant.get("name"), str) or not participant["name"].strip():
            raise ValueError(f"events[{index}].participants[{pindex}].name must be a non-empty string")
        participants.append({
            key: participant[key]
            for key in ("id", "name", "abbreviation", "score", "position")
            if key in participant
        })

    event = {
        "id": value["id"].strip(),
        "sport": value["sport"].strip(),
        "competitionId": value["competitionId"].strip(),
        "title": value["title"].strip(),
        "startTime": timestamp(value["startTime"], f"events[{index}].startTime"),
        "state": value["state"],
        "participants": participants,
        "source": value["source"].strip(),
    }
    optional = ("statusText", "sourceEventId")
    for field in optional:
        if value.get(field) is not None:
            event[field] = value[field]
    for field in ("endTime", "updatedAt"):
        if value.get(field) is not None:
            event[field] = timestamp(value[field], f"events[{index}].{field}")
    return event


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        handle.write(encoded)
        temporary = Path(handle.name)
    temporary.replace(path)


def build(source: Path, output: Path) -> None:
    raw = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(raw, list) or not raw:
        raise ValueError("source must be a non-empty JSON array; empty feeds are not publishable")
    events = [normalize_event(event, index) for index, event in enumerate(raw)]
    ids = [event["id"] for event in events]
    if len(ids) != len(set(ids)):
        raise ValueError("event ids must be unique")
    events.sort(key=lambda event: (event["startTime"], event["id"]))
    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

    write_json(output / "events.json", {
        "schemaVersion": 1,
        "generatedAt": generated_at,
        "events": events,
    })
    write_json(output / "manifest.json", {
        "schemaVersion": 1,
        "generatedAt": generated_at,
        "eventsFile": "events.json",
        "eventCount": len(events),
        "sources": sorted({event["source"] for event in events}),
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Reviewed normalized input JSON array")
    parser.add_argument("--output", type=Path, default=Path("public/v1"), help="Output directory")
    args = parser.parse_args()
    build(args.source, args.output)


if __name__ == "__main__":
    main()
