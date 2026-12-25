# IncidentPilot — Can a restart explain an earlier outage?

I built a read-only Rust tool that correlates Prometheus metrics with Kubernetes events. In a local lab, I reproduced two checkout failures that both returned HTTP 503 and verified recovery after each rollback.

## The problem

A checkout request failed after a deployment. The on-call engineer needed to distinguish a connection timeout from a crashing dependency. A deployment appeared in both timelines.

## Design

I linked every hypothesis to event IDs and tested whether a model would respect the order of events. I replayed four captured timelines and four modified cases three times with each of two Qwen 27B quantizations. The models received the rules and observations without the answer key.

```mermaid
flowchart LR
    A["Collect observations"] --> B["Order by time"] --> C["Check evidence"] --> D["Review findings"]
```

## Decision

Both quantizations matched 15 of 24 decisions. In one modified case, each blamed a restart recorded one second after the first error spike. The validator rejected all 18 incorrect decisions during a separate replay.

## Limits

The 48 decisions came from eight distinct inputs. The test measures whether the model followed a specific set of rules. A valid finding still requires human investigation.

## Evidence

[Source code](https://github.com/mqasimca/incidentpilot) · [Blind replay study](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/docs/benchmarks/README.md) · [Kubernetes lab](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/lab/README.md) · [Validator replay test](https://github.com/mqasimca/incidentpilot/blob/f56aaf2beebc554aacf6d17e497835f28e3295da/src/benchmark.rs)

[Back to résumé](../README.md)
