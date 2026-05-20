# Hermes Integration

Hermes Agent can integrate with AR OS by exporting operational state into the AR OS file protocol.

## Goal

Let a Hermes user see their agent operation in AR Studio or any AR OS viewer.

## Recommended output path

Global:

```text
~/.ar-os/state.json
~/.ar-os/events.jsonl
```

Project-local:

```text
./.ar-os/state.json
./.ar-os/events.jsonl
```

## Minimal connector behavior

A Hermes connector should:

1. Read available Hermes session/job/project status.
2. Map each active or relevant unit to an AR OS agent.
3. Write the current snapshot to `state.json`.
4. Append significant facts to `events.jsonl`.
5. Represent missing data as `unknown`.

## Mapping ideas

- Hermes user/operator → CEO / Human Operator
- subagent/delegate task → agent
- cron job → operations agent or scheduled worker
- tool failure → risk event
- approval needed → approval item
- long-running blocked task → Andon risk

## Safety

Do not expose secrets in AR OS files.

Avoid writing:

- API keys
- tokens
- private message bodies unless explicitly intended
- full file contents
- credentials

Prefer summaries and references.

## Example

See `examples/hermes/`.
