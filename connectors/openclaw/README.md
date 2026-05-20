# OpenClaw Integration

OpenClaw-style multi-agent systems can integrate with AR OS by exporting their current virtual office state and activity stream.

## Goal

Let OpenClaw users render their multi-agent workspace as an operator-facing command center.

## Recommended output path

```text
./.ar-os/state.json
./.ar-os/events.jsonl
```

## Mapping ideas

- OpenClaw office or workspace → AR OS workspace
- room → department
- character/worker agent → agent
- task board item → currentTask or approval
- conversation/activity → events
- failed tool call or blocked state → risk

## Connector contract

1. Write a valid `state.json` matching `schemas/state.schema.json`.
2. Append one JSON object per line to `events.jsonl`.
3. Keep agent IDs stable across updates.
4. Do not invent progress.
5. Mark unknown status as `unknown`.

## Example

See `examples/openclaw/`.
