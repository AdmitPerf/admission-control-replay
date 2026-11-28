# SGLang stage 1: 6 core cells (Qwen3-8B, SGLang 0.5.21, one L40S, KV 190k, one seed)

Scored with the offline re-scorer (PR #1). Hold counts the time a request waits in SGLang's own queue as well as at the door.
Requests counted: those that arrived in the 720 s count window (107 at 2.5x load, 51 at 1.0x).

| cell | evictions | evicted | abandoned (no first token in 30 s) | hold p50 / p90 / p99 (s) | goodput at 5 s hold | finished |
|---|---|---|---|---|---|---|
| T_stock_10 (1.0x) | 0 | 0% | 0% | 0.2 / 1.2 / 2.5 | 48 | 48 |
| T_stock_25 | 9 | 8% | 38% | 20.4 / 30.0 / 72.4 | 49 | 64 |
| T_stock_25_AA (repeat) | 8 | 7% | 38% | 19.9 / 30.0 / 72.6 | 49 | 63 |
| T_gate_25 | 9 | 8% | 38% | 20.6 / 30.0 / 72.5 | 49 | 64 |
| T_known_25 | 0 | 0% | 36% | 10.7 / 30.0 / 30.0 | 50 | 66 |
| T_wm10_25 | 7 | 7% | 41% | 23.3 / 30.0 / 72.4 | 50 | 62 |

Rebuild share of GPU time: stock 0.28%, gate 0.24%, watermark 0.22%, known 0. The 1% gate budget never binds.

## What it means
- SGLang under overload queues requests instead of evicting them. Stock SGLang evicted 8% of requests; stock vLLM evicted 29% (197 evictions) on the same trace and load.
- The cost shows up as waiting: about 38% of requests give up before their first token (30 s limit), and that limit sets p90 hold for every 2.5x arm.
- Gate, watermark and known-length all land within one request of stock on goodput at 5 s (49-50). A gate at the door moves the wait from SGLang's queue to the door; it does not shorten it.
- The few evictions that happen are long: p99 hold is about 72 s, and pauses after an eviction reach 81 s.
- Every cell also has about 44 requests with a gap over 1 s that has no eviction behind it (also at 1.0x load). These are prefill stalls: SGLang runs a new prompt's prefill as its own batch (we do not pass `--enable-mixed-chunk`), so decoding stops for every running request meanwhile. The gaps have a median of 1.4 s and a max of 2.4 s (3.3 s on known-length). The server log shows 7-11 prefill runs per cell estimated at over 1 s each (max 2.2 s; 4.4 s on known-length). These stalls are small next to post-eviction pauses (70-80 s) and do not count in hold.

## Caveats
One seed, about 107 requests per cell. The 30 s abandonment limit caps most hold values, so p90 cannot separate the arms.
