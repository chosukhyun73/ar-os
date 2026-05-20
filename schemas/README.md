# AR OS Schemas

This directory contains the JSON Schemas for Agent Resource OS.

## Files

- `state.schema.json` — validates a current workspace snapshot.
- `event.schema.json` — validates one line from `events.jsonl`.

## Validate examples

Using Python:

```bash
python3 scripts/validate_examples.py
```

The first public draft uses schema version `0.1.0`.
