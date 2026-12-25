# inferwhy — How latency metrics hid a missed request

I built a Rust CLI to test streaming LLM APIs. On a local two-slot llama.cpp server at five requests per second, the client completed 149 of 150 requests at a concurrency limit of two. At four, it completed 300 of 300 across two 30-second trials.

## The problem

A team choosing a concurrency limit needs to know whether users get a response at the offered rate. A client that skips a request when busy can make latency look better.

## Design

I scheduled arrivals independently of completions and counted every scheduled request. I required two complete rounds with 100% success, first-output p95 at most 150 ms and end-to-end p95 at most 500 ms.

```mermaid
flowchart LR
    A["Fixed schedule"] --> B["Client cap"] --> C["llama.cpp"] --> D["Compare with schedule"]
```

| Client cap | Duration | Completed | First output p95 | End-to-end p95 |
| --- | --- | --- | --- | --- |
| 2 | 30 s | 149/150 | 103.57 ms | 364.17 ms |
| 4 | 2 × 30 s | 300/300 | 103.75 ms | 364.58 ms |

Latency figures show the worst per-round p95.

## Decision

With a limit of two, the client skipped one request. That request never entered the latency sample, so both latency targets passed. With a limit of four, all 300 requests completed and the worst first-output p95 was 103.75 ms. For this workload, I’d start at four and monitor missed arrivals alongside latency.

## Limits

I used a repeated counting prompt and a 16-token output limit. Five requests per second was the highest rate in the longer trial. To set a production limit, repeat the test with representative prompts, output lengths and arrival rates.

## Evidence

[Source code](https://github.com/mqasimca/inferwhy) · [Capacity study and reproduction steps](https://github.com/mqasimca/inferwhy/blob/v1.0.0/docs/study.md) · [Version 1.0.0 release](https://github.com/mqasimca/inferwhy/releases/tag/v1.0.0)

[Back to résumé](../README.md)
