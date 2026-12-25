# RepoWitness — Can an agent trust an old citation?

I built a local CLI and Model Context Protocol (MCP) server that let coding agents check a claim against source code and inspect the revision behind the answer.

## The problem

A refactor removes a function that an agent remembers. Two new functions look plausible. Picking one automatically risks sending the next edit to the wrong place.

## Design

I validate claims against source before activating a new index. Each request reads a single immutable version, even if a rebuild finishes during the query.

```mermaid
flowchart LR
    A["Source and Git history"] --> B["Validate candidate index"] --> C["Activate snapshot"] --> D["CLI or MCP"]
```

## Decision

When reviewers approve competing targets, the conflict stays unresolved. The caller can inspect the alternatives and ask for review. Tests cover repeated approvals and competing targets.

## Limits

A cancelled rebuild can leave an older snapshot active. Check revision and coverage before editing. The tests cover conflict handling. Agent task completion remains unmeasured.

## Evidence

[Source code](https://github.com/mqasimca/repowitness) · [Index architecture](https://github.com/mqasimca/repowitness/blob/fb3e89c3fab31e850fce28953e67f3ef5aaded46/docs/architecture.md) · [Review tests](https://github.com/mqasimca/repowitness/blob/fb3e89c3fab31e850fce28953e67f3ef5aaded46/crates/repowitness-local/src/memory_revalidation/tests/reviews.rs)

[Back to résumé](../README.md)
