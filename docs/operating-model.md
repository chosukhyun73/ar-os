# Operating Model

Agent Resource OS treats AI agents as an operating organization, not as isolated chat windows or background scripts.

## The operator

The human user is the CEO / operator.

The operator should always be able to answer five questions:

1. Who is working?
2. What are they working on?
3. What is blocked?
4. What needs my approval?
5. What risk should I notice now?

## Departments

A department is a role-based room or function.

Recommended default departments:

- Strategy / Planning
- Development / Implementation
- Research / Analysis
- QA / Verification
- Operations / Documentation
- Restricted / Pending / Do-not-assign

Systems can rename these, but role-based grouping should remain the default because it is easiest for humans to understand.

## Agents

An agent is a worker, process, role, or tool-capable AI unit.

An agent should have:

- stable `id`
- display `name`
- `role`
- `status`
- optional `project`
- optional `currentTask`
- optional `lastActivity`
- `riskLevel`
- `approvalRequired`

## Status values

Recommended status values:

- `active` — currently working
- `waiting` — idle or waiting for input
- `blocked` — cannot proceed
- `risk` — active but requires attention
- `inactive` — available but not in use
- `unknown` — connector cannot determine status

Unknown is better than fake precision.

## Approvals

An approval is any decision the human operator must make before work continues safely.

Approvals are first-class because autonomous systems often fail not by crashing, but by continuing without the right human decision.

Approval fields should explain:

- what decision is needed
- why it is needed
- what the recommended action is
- what happens if ignored

## Risks and Andon

A risk is an issue that deserves operator attention.

Examples:

- agent blocked too long
- verification failed
- permission required
- file access failed
- scope changed
- approval queue growing
- agent attempted work outside role

Andon means the system should visibly stop or call attention to a problem instead of hiding it in logs.

## Events

Events are append-only operational facts.

They answer: what happened recently?

Events should be factual and compact:

```json
{"time":"2026-05-20T10:00:00Z","level":"info","agent":"QA","message":"Smoke test passed."}
```

Do not use events as marketing copy or hallucinated activity.

## DeskRPG interface

A DeskRPG UI is an optional visual metaphor:

- departments become rooms
- agents sit at desks
- status appears as badges
- approvals appear in the CEO panel
- risks appear as Andon alerts
- events appear as an activity feed

The visual style is optional. The operating model is the important part.
