#!/usr/bin/env python3
"""Validate AR OS example files against local JSON Schemas."""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("Missing dependency: jsonschema. Install with: python3 -m pip install jsonschema", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[1]
STATE_SCHEMA_PATH = ROOT / "schemas" / "state.schema.json"
EVENT_SCHEMA_PATH = ROOT / "schemas" / "event.schema.json"
EXAMPLES_DIR = ROOT / "examples"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_state(schema: dict) -> list[str]:
    errors: list[str] = []
    for state_path in sorted(EXAMPLES_DIR.glob("*/state.json")):
        try:
            jsonschema.validate(load_json(state_path), schema)
            print(f"PASS state: {state_path.relative_to(ROOT)}")
        except Exception as exc:  # jsonschema and JSON parsing errors should both fail validation.
            errors.append(f"FAIL state: {state_path.relative_to(ROOT)} — {exc}")
    return errors


def validate_events(schema: dict) -> list[str]:
    errors: list[str] = []
    for events_path in sorted(EXAMPLES_DIR.glob("*/events.jsonl")):
        with events_path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    jsonschema.validate(json.loads(stripped), schema)
                    print(f"PASS event: {events_path.relative_to(ROOT)}:{line_number}")
                except Exception as exc:  # jsonschema and JSON parsing errors should both fail validation.
                    errors.append(f"FAIL event: {events_path.relative_to(ROOT)}:{line_number} — {exc}")
    return errors


def main() -> int:
    state_schema = load_json(STATE_SCHEMA_PATH)
    event_schema = load_json(EVENT_SCHEMA_PATH)

    errors = []
    errors.extend(validate_state(state_schema))
    errors.extend(validate_events(event_schema))

    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print("\nAll AR OS examples are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
