# Agent Resource OS

**Agent Resource OS (AR OS)** is an open operating model and file-based protocol for running AI agents like an organization.

You already have agents. Now you need an office for them.

AR OS gives your agents roles, rooms, approvals, risks, and an activity trail so you can see what is happening, what is blocked, and what needs your decision.

> AR means **Agent Resources** here — not Augmented Reality.

## Why this exists

Modern AI agent tools are getting better at execution:

- Hermes Agent
- OpenClaw
- Claude Code
- Codex
- CrewAI / AutoGen-style workflows
- local AI automation scripts

But execution creates an operations problem:

- Which agent is working right now?
- What project or task is each agent responsible for?
- What is blocked?
- What needs human approval?
- Which risks are emerging?
- What happened recently?
- How do I run agents like a team instead of a pile of logs?

AR OS is the missing operations layer.

It is **not another agent framework**. It is a simple way to describe, export, visualize, and operate the agents you already use.

## Core idea

AR OS is not just agent status. It also models the communication loop between humans and agents: goals, clarifications, plans, approvals, escalations, reports, and audit trails.

AR OS also treats wiki, memory, and RAG indexes as operational resources that agents depend on.

See:

- [`docs/operator-communication.md`](docs/operator-communication.md) for the operator communication model
- [`docs/knowledge-and-rag.md`](docs/knowledge-and-rag.md) for wiki, memory, and retrieval resources

AR OS models an AI agent system as an organization:

```text
CEO / Human Operator
│
├─ Strategy / Planning
├─ Development / Implementation
├─ Research / Analysis
├─ QA / Verification
├─ Operations / Documentation
└─ Restricted / Pending / Do-not-assign
```

Each agent has:

- a role
- a department or room
- a current status
- a current project/task
- recent activity
- risk level
- approval requirements
- optional evaluation/trust metadata

The operator sees:

- active agents
- blocked agents
- approval queue
- risks / Andon alerts
- activity log
- decision candidates

## What is included in this repo

```text
schemas/               JSON Schemas for AR OS files
examples/              Minimal, Hermes-style, and OpenClaw-style examples
docs/                  Operating model, communication, knowledge, and concepts
connectors/            Connector notes for agent systems
```

Current focus:

- `state.json` — current snapshot of the agent organization
- `events.jsonl` — append-only activity stream
- approvals — human decisions required
- risks — operational issues and Andon alerts

## File-based protocol

The first version is intentionally simple.

An agent runtime, script, or connector writes files like:

```text
~/.ar-os/state.json
~/.ar-os/events.jsonl
```

or project-local files like:

```text
./.ar-os/state.json
./.ar-os/events.jsonl
```

A viewer such as **AR Studio for macOS** can watch those files and render the agent organization as a command center.

## Minimal example

`state.json`:

```json
{
  "schemaVersion": "0.1.0",
  "workspace": {
    "id": "local-agent-office",
    "name": "Local Agent Office"
  },
  "summary": {
    "active": 2,
    "waiting": 1,
    "blocked": 1,
    "risk": 1,
    "approval": 1
  },
  "departments": [
    {
      "id": "strategy",
      "name": "Strategy / Planning",
      "agents": [
        {
          "id": "chief-strategist",
          "name": "Chief Strategist",
          "role": "Plans work and decides next steps",
          "status": "active",
          "project": "AR Studio",
          "currentTask": "Define the usable MVP",
          "riskLevel": "low",
          "approvalRequired": false
        }
      ]
    }
  ],
  "approvals": [],
  "risks": []
}
```

`events.jsonl`:

```jsonl
{"time":"2026-05-20T10:00:00Z","level":"info","agent":"Chief Strategist","message":"Defined the usable MVP scope."}
{"time":"2026-05-20T10:03:00Z","level":"warning","agent":"Ops","message":"One approval is waiting for the operator."}
```

See `examples/minimal/` for complete files.

## AR Studio

**AR Studio** is the planned paid macOS command center for AR OS.

It is intended for Mac users running serious local AI agent workflows:

- menu bar app
- floating widget
- DeskRPG-style agent office
- approval inbox
- risk / Andon panel
- activity log
- local file watcher
- Hermes / OpenClaw connectors

The open AR OS spec stays useful even without AR Studio. AR Studio is the polished way to operate it daily.

## Integrations

Planned connector targets:

- Hermes Agent
- OpenClaw
- Claude Code / Codex workflows
- custom local automation scripts

The connector contract is simple:

1. Export a current `state.json`.
2. Append events to `events.jsonl`.
3. Keep IDs stable where possible.
4. Never fake status. If unknown, say unknown.

## Design principles

- **Operator-first:** show what the human needs to decide.
- **File-first:** simple local files before servers or cloud.
- **Runtime-neutral:** works with any agent framework.
- **Auditable:** events should explain what happened.
- **Safe by default:** approvals and risks are first-class.
- **Not magic:** if data is missing, represent it as unknown instead of inventing it.

## Status

Early public draft.

This repo is for validating the idea, the vocabulary, and the file protocol with people who already use AI agents.

## License

MIT
