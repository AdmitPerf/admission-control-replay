# Topic 34 novelty check (2026-11-24)

## Already done by others
| What we show | Who already did it |
|---|---|
| Long stalls after eviction on long-output (reasoning) workloads | Stint, arXiv 2611.20106 (Nov 2026): "KV thrashing", >1/5 of requests stalled >1 min |
| Better choice of which request to evict, on both vLLM and SGLang | BidKV, SC26 (CGCL-codes/BidKV); PreemptBench, EMNLP 2026 Industry |
| Theory: KV growth causes eviction cycles; admission rules to avoid them | Ao, Dong, Luo, Simchi-Levi, arXiv 2606.15555: eviction limit cycles, up to 50% throughput loss |
| Queue-or-preempt dispatch trade-off in engines | "Is the GPU Half-Empty or Half-Full?", arXiv 2410.17840 (LARRY) |
| Controlled vLLM vs SGLang comparison | arXiv 2611.05991 (TOMPECS): prefix cache and chunked prefill, multi-agent; not overload or eviction |
| KV-aware admission proxy in front of an unchanged vLLM | SHARD Gateway, kvwarden, TokenFlow-Gateway (products and repos, not papers) |
| SGLang's own feedback admission (new_token_ratio, jumps up after a retraction) | SGLang docs and source |
| Feedback rule with a long-run budget bound | Virtual-queue control (Gibbs & Candes 2021), page-fault-frequency control (1970s) |

## Not found anywhere (so far)
1. The same reasoning trace, load and KV size on vLLM and SGLang, showing that overload takes two different forms:
   vLLM evicts (29% of requests, ~66 s p90 pause), while SGLang queues (8% evicted, 38% give up before the first token).
2. Scoring by user-visible hold that includes engine-queue time and counts abandoned requests, so neither engine is flattered.
3. Door admission around an unchanged engine helps only where evictions dominate (vLLM), and only moves the wait on SGLang.

## Risks
- Point 1 is predictable for someone who has read SGLang's scheduler. A reviewer may call it expected.
- One seed and ~107 requests per cell. One model, one GPU, one trace.
- The gate itself is not new (SGLang's ratio, the gateways, virtual-queue control).

## To make it stand up
- Second seed, and one more trace or model.
- vLLM and SGLang hold-time vs goodput curves on one plot, with Stint and BidKV cited as the engine-side fixes.
- Load-surge cell: the one setting where the gate could beat a fixed watermark.
