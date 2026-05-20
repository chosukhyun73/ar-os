# Operator Communication

AR OS is not only a status format for agents. It also describes the communication loop between a human operator and an AI agent organization.

The goal is simple: make human-agent work explicit, auditable, and safe.

## Roles

### Human operator

The human is the CEO/operator of the agent organization.

The operator is responsible for:

- setting goals
- choosing priorities
- approving risky or irreversible actions
- rejecting unsafe or unclear plans
- deciding tradeoffs
- reviewing final outcomes

The operator should not need to manage every low-level step.

### Agent operator layer

An AI assistant or chief-of-staff agent can act as the operator layer between the human and specialized agents.

This layer is responsible for:

- restating the goal
- identifying missing context
- creating a short execution plan
- performing safe actions
- delegating specialized work when useful
- verifying results
- reporting what changed
- escalating decisions that need human approval

## Communication loop

A healthy AR OS workflow follows this loop:

```text
Goal -> Clarify -> Plan -> Act -> Verify -> Report -> Decide next step
```

### 1. Goal

The operator gives an outcome, not just a command.

Example:

```text
Create a public AR OS repository that explains the idea and can be shared for feedback.
```

### 2. Clarify

Agents should ask questions only when ambiguity changes the action or risk.

If a safe default exists, agents should proceed and state the assumption.

### 3. Plan

Before complex work, agents should state:

- the understood goal
- key assumptions
- risks
- files or systems that may change
- verification method

### 4. Act

Agents perform the smallest safe action that moves the work forward.

Actions should be observable through events where possible.

### 5. Verify

Agents should verify results using the appropriate mechanism:

- tests
- schema validation
- build checks
- file inspection
- remote status checks
- manual acceptance checks when automation is not available

### 6. Report

Reports should be short, factual, and decision-oriented.

A good report separates:

- what changed
- how it was verified
- what remains unverified
- what needs the operator's decision

## Communication event types

AR OS events may include communication events in addition to runtime events.

Recommended event types:

- `operator_message`
- `agent_plan`
- `approval_request`
- `approval_granted`
- `approval_rejected`
- `agent_action`
- `verification_result`
- `agent_report`
- `escalation`

Example:

```json
{
  "time": "2026-05-20T10:10:00Z",
  "level": "info",
  "type": "operator_message",
  "agent": "human-operator",
  "message": "Create a public AR OS repo and prepare it for GitHub."
}
```

Example:

```json
{
  "time": "2026-05-20T10:18:00Z",
  "level": "info",
  "type": "agent_report",
  "agent": "chief-of-staff",
  "message": "The repository is connected, validated, and pushed to GitHub."
}
```

## Approval pattern

Some actions should require explicit human approval.

Examples:

- publishing a public repository
- deleting files or data
- changing credentials or permissions
- sending messages to external communities
- running commands with broad side effects
- spending money
- submitting an app for review

Approval requests should include:

- proposed action
- reason
- expected result
- risk
- rollback option, if any

Example:

```text
Approval needed:
I can push the local AR OS draft to the public GitHub repository.
Risk: the README and examples become public.
Rollback: delete the repo or force-push a corrected version.
Proceed?
```

## Escalation pattern

Agents should escalate when:

- the goal is ambiguous
- there are multiple valid product directions
- the action is irreversible
- credentials, private data, or money are involved
- safety or reputation risk is high
- verification cannot be completed

Escalation should be specific. Avoid vague questions.

Bad:

```text
What should I do?
```

Good:

```text
There are two safe options:
1. Publish the open spec now and gather feedback.
2. Wait until the macOS viewer demo is ready.
I recommend option 1 because the repo is low-risk and feedback will shape the app.
```

## Reporting pattern

A final report should look like this:

```text
Done:
- Added operator communication docs.
- Linked them from the README.
- Validated example files.

Verified:
- JSON examples pass schema validation.
- Git status is clean.

Needs decision:
- Should we share this publicly now or after the macOS viewer demo?
```

## Safety principles

- Do not fake agent status.
- Do not invent completed work.
- Do not hide uncertainty.
- Do not expose secrets in events or reports.
- Ask before irreversible, public, expensive, or permission-changing actions.
- Prefer small reversible steps.

## Why this matters

As agent systems grow, the hardest problem is not only execution. It is coordination.

AR OS treats communication as part of the operating system:

```text
roles + state + events + approvals + risks + communication
```

That is what turns a pile of agents into an organization.
