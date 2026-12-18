# Architecture

PinDesk is a team of four agents that audits how open-source builds download binaries. For every place a
Dockerfile, Makefile or build script fetches a file from the network, it asks one question: does the build check
that it got the bytes the project meant to get?

```mermaid
flowchart LR
    subgraph Corpus
        R[21 real repositories<br/>at pinned commits] --> X[deterministic extraction:<br/>candidate lines, code blocks,<br/>variable definitions]
    end
    X --> S[Scout<br/>is this line a download site?]
    S --> V[Verifier<br/>PINNED / SAME_ORIGIN / NONE<br/>with the evidence line]
    V --> RV[Reviewer<br/>repo verdict, overrides, fixes]
    RV --> M[Maintainer review<br/>hand labels]
    M --> C[Curator<br/>turns corrections into lessons]

    subgraph Meko[Meko datapack, one per run]
        KB[(Knowledge base<br/>the handbook)]
        MEM[(Shared memory<br/>team lessons)]
        COL[(Collective memory<br/>confirmed lessons)]
        CONV[(Conversations<br/>one per agent per repo:<br/>decision turns + call trace)]
        ART[(Artifacts<br/>prompts, checkpoints)]
    end
    S <-->|context_search| KB
    V <-->|context_search| MEM
    S -->|turn| CONV
    V -->|turn| CONV
    RV -->|turn| CONV
    CONV -->|handoff: conversation_get| V
    CONV -->|handoff| RV
    C -->|memory_add| MEM
    MEM -->|memory_promote| COL
    COL --> KB
    S & V & RV -->|artifact_put| ART

    CONV --> A[Audit report, explain page,<br/>replay, resume]
    A <--> YB[(YugabyteDB ledger<br/>decisions, sites, repos, lessons)]
```

## The agents

| Agent | Unit of work | Decides | Output |
|---|---|---|---|
| Scout | one build file | which candidate lines are download sites (package installs, health checks, API calls, metadata lookups and checksum fetches are not) | `{sites: [{id, download, why}]}` |
| Verifier | one download site | PINNED (checked against a hash or key written in the repo), SAME_ORIGIN (checked against a checksum fetched from the same place), NONE | `{class, evidence, why}` |
| Reviewer | one repository | verdict PASS / FAIL / NO_DOWNLOADS, overrides when the evidence does not hold, one fix per unsafe site | `{verdict, overrides, fixes, summary}` |
| Curator | one repository, after the maintainer's review | which corrections are worth remembering, generalised into a pattern | `{lessons: [{id, pattern, why}]}` |

The model never sees raw repositories. Deterministic code (`pindesk/sites.py`) finds candidate lines (`curl`,
`wget`, `ADD <url>`, calls to download helpers), cuts the code block around each one, and looks up where the
variables the block uses are set, in any build file of the repository (so a hash defined in another script is
visible). Both modes get exactly the same code text.

The maintainer review is the hand-labelled ground truth (`corpus/labels.csv`). It is applied after a repository
is scored, so a correction can only help later repositories, as a human review would.

## Two modes, one pipeline

`pindesk/pipeline.py` runs both modes. Only the context provider (`pindesk/context.py`) changes.

| | Baseline (no Meko) | Meko |
|---|---|---|
| Handbook | the whole handbook (5 files) in every call | `context_search` over the knowledge base, with the decision phrased as the policy question: up to 4 passages |
| Lessons | every lesson so far, a shared blackboard in every call | `context_search` over shared memory: up to 3 lessons that match the code |
| Handoffs | upstream agents' outputs for the repository, as a shared transcript in every call | read back from the upstream agent's Meko conversation (`conversation_get`) |
| Decision record | local log | a turn in the agent's Meko conversation: input, output, reasoning, plan, metadata; Meko adds the call trace |
| Prompts | local log | Meko artifact per decision (`artifact_put`), for replay |
| Checkpoints | local file | Meko artifact + orchestrator turn after each repository; `--resume` reads them back |
| Learning | lessons appended to the blackboard | `memory_add`; a lesson taught again by a second repository, or returned to decisions the maintainer then confirmed in two other repositories, is promoted to collective memory (`memory_promote`), which Meko serves from the knowledge base |

Same model, same instructions, same task text, temperature 0, JSON-schema outputs, same repository orders (seeds).

## How Meko is used

| Meko feature | Where | Why |
|---|---|---|
| Datapack | one per run (`pindesk-<run>`) | isolates a run's knowledge, memory and traces |
| Knowledge base (`knowledgebase_upload_document`) | the handbook | agents get the policy passages that matter for a decision instead of the whole policy |
| `context_search` | twice before every model call: knowledge base, then memory | the agent gets only the passages and lessons that fit; Meko logs both searches in the decision trace |
| Shared memory (`memory_add`, `memory_search`) | Curator writes, every agent reads | a correction made on one repository helps every agent on the next |
| Collective memory (`memory_promote`) | lessons confirmed in two repositories | confirmed lessons join the knowledge base for all agents |
| Conversations and turns (`conversation_create`, `conversation_add_message`) | one conversation per agent per repository, one turn per decision | the decision trace: reasoning, plan, metadata (tokens, latency, retrieved ids, evidence), and Meko's own record of the calls made before the turn |
| Handoffs (`conversation_get`) | Verifier reads Scout, Reviewer reads Verifier | the record an auditor reads is the record the next agent acted on |
| Artifacts (`artifact_put`, `artifact_get`) | every prompt, every checkpoint | replay a decision exactly (with or without the lessons: `pindesk replay`, `pindesk ablate`); resume a stopped run |
| REST trace data (`/datapacks/:id/conversations/:cid`) | `pindesk audit`, `pindesk explain` | the audit report and explain pages are built from what Meko recorded |
| Context Gaps (`/datapacks/:id/questions`) | `pindesk audit` (the report's Context Gaps section) and the Meko web UI | searches Meko answered poorly, counted per run and per agent, with the ones asked most often |

## YugabyteDB ledger

`pindesk ledger` loads every run into YSQL (YugabyteDB, PostgreSQL-compatible): `runs`, `decisions` (with the
Meko conversation, turn, prompt artifact, handbook passages and memory ids of each decision), `sites` (every
candidate line with the team's answer and the maintainer's), `repos` and `lessons`. The audit report's tables are
SQL over this ledger, joined to Meko's trace by decision id. On Meko Cloud each datapack has its own YSQL
database; this build runs Meko locally, so the ledger runs in a local YugabyteDB container.
