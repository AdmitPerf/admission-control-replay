# Exp03 (every-trace test), vLLM 0.32.0, Qwen3-8B, 1x L40S, C = 190k KV tokens, seed 1

All 20 new cells plus the 2 step-1 cells ran. Scored with the corrected re-scorer; goodput = finished requests with
hold (door wait + engine queue + post-eviction pauses) <= 5 s, of the requests arriving in the counting window.

## Thinking-long trace (valid)

| setting | stock | gate | wm10 | wm20 | known-length |
|---|---:|---:|---:|---:|---:|
| 2.5x, good (of 107) | 47 | 51 | 51 | 46 | 52 |
| 4x, good (of 239) | 36 | 36 | 47 | 51 | 45 |
| surge 1x->4x->1x, good (of 128) | 49 | 50 | 46 | 50 | - |
| 2.5x, p99 hold (s) | 216 | 157 | 34 | 30 | 30 |
| 4x, p99 hold (s) | 472 | 80 | 178 | 30 | 30 |
| surge, p99 hold (s) | 205 | 118 | 69 | 30 | - |
| 2.5x / 4x / surge, abandoned | .28/.68/.38 | .38/.75/.50 | .36/.72/.48 | .45/.74/.53 | .36/.69/- |

- No single watermark is best everywhere: wm10 wins at 2.5x (51 vs 46), wm20 at 4x (51 vs 47) and the surge (50 vs 46).
- The gate does not hold everywhere either: it matches the best watermark at 2.5x and in the surge, but at 4x it ties
  stock (36 vs 51). There its rebuild share was 1.13%, over its own 1% target: it reacts only after rebuilds happen.
- p90 hold is 30 s (the abandonment limit) in almost every cell, because more than 10% of requests give up. So p90
  cannot separate the arms; p99 does.

## Chat trace (not valid)

Calibration overestimated chat capacity. It took the smaller of a KV limit and a prefill limit, each measured alone,
but on chat the GPU is shared by prefill and decode: TPOT went from 0.06 s to 0.2-0.4 s, and at "2.5x" prefill alone
needs ~130% of the GPU. 73-98% of requests abandoned and all four arms tie (96/96/86/75 at 2.5x, 66 each at 4x).
These cells measure a server that is fully saturated, not 2.5x and 4x.

## Pre-registered rule

Applied as written: NEITHER CLAIM (each watermark is within 5% of the gate in 3 of 5 settings). Two chat settings are
invalid, so the rule is not properly applied yet. The p90 criterion is also uninformative here (see above).

## Spend

Modal billed $29.13 across both Topic 34 apps; the batch ended 2026-11-25 20:41 UTC. About $21 left under the $50 stop.
Step 4 (second seed) has not run.
