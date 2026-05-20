# Knowledge, Wiki, and RAG

AR OS treats knowledge as an operational resource.

Agents do not only need tasks and tools. They also need a shared understanding of projects, decisions, constraints, user preferences, runbooks, and source documents.

In an agent organization, knowledge is part of the operating system.

```text
agents + tasks + approvals + risks + events + communication + knowledge
```

## Why knowledge belongs in AR OS

As agent workflows grow, failures often come from bad knowledge rather than bad execution:

- the agent used an outdated document
- a decision was made but not recorded
- a RAG index is stale
- retrieved context had no citation
- a private note was exposed to the wrong agent
- two agents used different versions of the same plan
- a runbook exists, but the agent did not know where to find it

AR OS should make these issues visible.

## Knowledge resources

AR OS can describe several kinds of knowledge resources.

### Agent Wiki

A human-readable workspace for durable knowledge.

Examples:

- project notes
- product decisions
- architecture notes
- operating principles
- runbooks
- playbooks
- meeting summaries
- research notes
- onboarding documents
- glossary entries

The wiki is the source humans can inspect and edit.

### Memory

Durable facts or preferences that should influence future agent behavior.

Examples:

- user preferences
- stable project conventions
- environment notes
- team operating rules

Memory should be compact, intentional, and reviewed. It should not become a dumping ground for temporary task state.

### RAG index

A machine-readable retrieval layer built from wiki pages, documents, code, issues, transcripts, or other sources.

The RAG index helps agents retrieve relevant context while working.

AR OS does not require a specific vector database or embedding model. It only needs a way to represent the operational state of retrieval resources.

### Source documents

Original materials that feed the wiki or RAG index.

Examples:

- markdown files
- PDFs
- code repositories
- issue trackers
- chat exports
- meeting transcripts
- web pages

## Knowledge state

A workspace may expose knowledge status in `state.json`.

Example:

```json
{
  "knowledge": {
    "wiki": {
      "status": "active",
      "documents": 42,
      "lastUpdated": "2026-05-20T10:30:00Z"
    },
    "rag": {
      "status": "ready",
      "indexes": 3,
      "lastIndexed": "2026-05-20T10:25:00Z",
      "staleSources": 1
    }
  }
}
```

Recommended status values:

- `active`
- `ready`
- `indexing`
- `stale`
- `missing`
- `restricted`
- `unknown`

## Knowledge events

Knowledge changes should appear in the activity stream when they affect agent operations.

Example:

```json
{
  "time": "2026-05-20T10:30:00Z",
  "level": "info",
  "type": "knowledge_updated",
  "agent": "research-agent",
  "message": "Updated the project wiki with AR Studio MVP decisions."
}
```

Example:

```json
{
  "time": "2026-05-20T10:35:00Z",
  "level": "warning",
  "type": "retrieval_stale",
  "agent": "research-agent",
  "message": "The RAG index is older than one or more source documents."
}
```

Recommended event types:

- `knowledge_updated`
- `knowledge_added`
- `knowledge_removed`
- `knowledge_reviewed`
- `rag_index_started`
- `rag_index_completed`
- `rag_index_failed`
- `retrieval_performed`
- `retrieval_stale`
- `citation_missing`
- `knowledge_access_denied`

## Citations and audit trail

When an agent uses retrieved knowledge to make a decision or recommendation, the relevant sources should be traceable.

A report should be able to answer:

- What did the agent retrieve?
- Which source was used?
- Was the source current?
- Was the source allowed for that agent?
- Did the final output cite or summarize the source accurately?

AR OS does not require every event to include full retrieved text. In many cases, that would leak private data or create unnecessary logs.

Instead, prefer source references:

```json
{
  "type": "retrieval_performed",
  "agent": "research-agent",
  "message": "Retrieved 3 sources for the AR Studio MVP plan.",
  "sources": [
    {
      "id": "project-wiki/ar-studio-mvp",
      "title": "AR Studio MVP Plan",
      "uri": "wiki://ar-studio-mvp",
      "freshness": "current"
    }
  ]
}
```

## Knowledge as risk

Knowledge problems should become operational risks when they can affect work quality.

Examples:

- stale RAG index
- missing runbook
- unreviewed memory
- source document unavailable
- conflicting project decisions
- uncited recommendation
- restricted data requested by the wrong agent

Example risk:

```json
{
  "id": "risk-rag-stale",
  "title": "RAG index is stale",
  "severity": "medium",
  "status": "open",
  "owner": "research-agent",
  "description": "The retrieval index is older than the project wiki. Recommendations may miss recent decisions."
}
```

## Access control

Not every agent should see every knowledge source.

AR OS should allow knowledge resources to be marked with access expectations, even if enforcement is handled by a connector or runtime.

Possible access levels:

- `public`
- `workspace`
- `project`
- `restricted`
- `private`
- `unknown`

Sensitive materials should not be copied into event logs.

## What should not be stored

Do not store these in wiki, memory, RAG indexes, examples, or logs:

- API keys
- passwords
- access tokens
- private keys
- credit card data
- personal identifiers that are not required for the task
- raw private conversation dumps
- secrets hidden inside screenshots or documents

If a source contains sensitive information, store a safe reference and access policy instead of copying the content.

## AR Studio implications

A macOS AR Studio viewer can show knowledge as part of the agent office:

- Knowledge Room
- wiki status
- RAG index freshness
- stale source warnings
- missing citation alerts
- knowledge-related risks
- sources used by a report
- recent knowledge updates

This helps the operator answer a critical question:

```text
Are my agents working from the right knowledge?
```

## Minimal v0 scope

The first AR OS version does not need to implement RAG.

It only needs to describe:

- whether a wiki exists
- whether a RAG index exists
- when it was last updated
- whether any sources are stale
- whether knowledge-related risks exist
- which knowledge events occurred recently

That is enough for connectors and viewers to make knowledge visible without choosing a specific retrieval stack.
