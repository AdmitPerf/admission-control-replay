# Full cell table, as of 28 Nov 2026

Qwen3-8B, one L40S, 190k KV tokens, prefix caching off, 720 s counting window. **good** = finished requests with hold <= 5 s, where hold counts door wait, engine queue and pauses after an eviction. **evicted** = share of counted requests preempted (vLLM) or retracted (SGLang) at least once. **gave up** = no first token within 30 s. **rebuild share** = GPU time spent rebuilding evicted requests. One seed unless marked AA (same arrivals repeated) or s2-s5 (arrival seeds 2-5).

## vLLM 0.32.0 (Exp03)

| engine | cell | trace | load | arm | counted | good | evicted | gave up | rebuild share | hold p99 (s) | valid |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| vLLM | C_gate_25 | chat | 2.5x | gate | 4152 | 96 | 0.5% | 75% | 0.57% | 30 | no: chat capacity mis-set |
| vLLM | C_gate_40 | chat | 4.0x | gate | 6557 | 66 | 0.1% | 98% | 0.06% | 30 | no: chat capacity mis-set |
| vLLM | C_probe | chat | probe | stock | 405 | 405 | 0.0% | 0% | 0.00% | 2 | no: chat capacity mis-set |
| vLLM | C_probe2 | chat | probe | stock | 1007 | 391 | 6.7% | 4% | 3.11% | 30 | no: chat capacity mis-set |
| vLLM | C_stock_25 | chat | 2.5x | stock | 4152 | 96 | 1.7% | 79% | 1.72% | 30 | no: chat capacity mis-set |
| vLLM | C_stock_40 | chat | 4.0x | stock | 6557 | 66 | 0.1% | 98% | 0.13% | 30 | no: chat capacity mis-set |
| vLLM | C_wm10_25 | chat | 2.5x | wm10 | 4152 | 86 | 0.0% | 73% | 0.00% | 30 | no: chat capacity mis-set |
| vLLM | C_wm10_40 | chat | 4.0x | wm10 | 6557 | 66 | 0.0% | 97% | 0.00% | 30 | no: chat capacity mis-set |
| vLLM | C_wm20_25 | chat | 2.5x | wm20 | 4152 | 75 | 0.0% | 73% | 0.00% | 30 | no: chat capacity mis-set |
| vLLM | C_wm20_40 | chat | 4.0x | wm20 | 6557 | 66 | 0.0% | 97% | 0.00% | 30 | no: chat capacity mis-set |
| vLLM | Cm_gate_25 | chat | 2.5x | gate | 2101 | 103 | 1.3% | 39% | 0.78% | 30 | yes |
| vLLM | Cm_gate_40 | chat | 4.0x | gate | 3309 | 96 | 0.9% | 65% | 0.60% | 30 | yes |
| vLLM | Cm_stock_25 | chat | 2.5x | stock | 2101 | 103 | 5.9% | 41% | 3.83% | 30 | yes |
| vLLM | Cm_stock_40 | chat | 4.0x | stock | 3309 | 96 | 2.8% | 66% | 2.33% | 30 | yes |
| vLLM | Cm_wm10_25 | chat | 2.5x | wm10 | 2101 | 101 | 0.0% | 40% | 0.00% | 30 | yes |
| vLLM | Cm_wm10_40 | chat | 4.0x | wm10 | 3309 | 86 | 0.0% | 63% | 0.00% | 30 | yes |
| vLLM | Cm_wm20_25 | chat | 2.5x | wm20 | 2101 | 85 | 0.0% | 37% | 0.00% | 30 | yes |
| vLLM | Cm_wm20_40 | chat | 4.0x | wm20 | 3309 | 75 | 0.0% | 57% | 0.00% | 30 | yes |
| vLLM | T_gate_25 | thinking | 2.5x | gate | 107 | 51 | 12.1% | 38% | 0.79% | 157 | yes |
| vLLM | T_gate_40 | thinking | 4.0x | gate | 239 | 36 | 6.3% | 75% | 1.13% | 80 | yes |
| vLLM | T_gate_40_s2 | thinking | 4.0x | gate | 211 | 42 | 5.2% | 67% | 1.29% | 59 | yes |
| vLLM | T_gate_40_s3 | thinking | 4.0x | gate | 215 | 36 | 10.2% | 67% | 1.77% | 360 | yes |
| vLLM | T_gate_40_s4 | thinking | 4.0x | gate | 207 | 38 | 4.8% | 70% | 1.10% | 39 | yes |
| vLLM | T_gate_40_s5 | thinking | 4.0x | gate | 226 | 36 | 6.6% | 74% | 1.05% | 82 | yes |
| vLLM | T_gate_surge | thinking | surge | gate | 128 | 50 | 7.0% | 50% | 0.50% | 118 | yes |
| vLLM | T_known_25 | thinking | 2.5x | known | 107 | 52 | 0.0% | 36% | 0.00% | 30 | yes |
| vLLM | T_known_40 | thinking | 4.0x | known | 239 | 45 | 0.0% | 69% | 0.00% | 30 | yes |
| vLLM | T_stock_25 | thinking | 2.5x | stock | 107 | 47 | 23.4% | 28% | 2.62% | 216 | yes |
| vLLM | T_stock_25_AA | thinking | 2.5x | stock | 107 | 48 | 22.4% | 29% | 2.60% | 184 | yes |
| vLLM | T_stock_40 | thinking | 4.0x | stock | 239 | 36 | 15.1% | 68% | 4.10% | 472 | yes |
| vLLM | T_stock_40_s2 | thinking | 4.0x | stock | 211 | 41 | 16.1% | 60% | 3.62% | 447 | yes |
| vLLM | T_stock_40_s3 | thinking | 4.0x | stock | 215 | 40 | 15.3% | 65% | 3.93% | 463 | yes |
| vLLM | T_stock_40_s4 | thinking | 4.0x | stock | 207 | 38 | 14.5% | 63% | 4.20% | 475 | yes |
| vLLM | T_stock_40_s5 | thinking | 4.0x | stock | 226 | 41 | 11.9% | 68% | 4.15% | 471 | yes |
| vLLM | T_stock_surge | thinking | surge | stock | 128 | 49 | 19.5% | 38% | 2.26% | 205 | yes |
| vLLM | T_wm10_25 | thinking | 2.5x | wm10 | 107 | 51 | 4.7% | 36% | 0.34% | 34 | yes |
| vLLM | T_wm10_40 | thinking | 4.0x | wm10 | 239 | 47 | 6.3% | 72% | 1.02% | 178 | yes |
| vLLM | T_wm10_40_s2 | thinking | 4.0x | wm10 | 211 | 36 | 5.7% | 69% | 1.57% | 297 | yes |
| vLLM | T_wm10_40_s3 | thinking | 4.0x | wm10 | 215 | 42 | 7.9% | 69% | 1.82% | 332 | yes |
| vLLM | T_wm10_40_s4 | thinking | 4.0x | wm10 | 207 | 41 | 6.8% | 67% | 1.99% | 147 | yes |
| vLLM | T_wm10_40_s5 | thinking | 4.0x | wm10 | 226 | 45 | 6.2% | 73% | 1.59% | 228 | yes |
| vLLM | T_wm10_surge | thinking | surge | wm10 | 128 | 46 | 9.4% | 48% | 0.46% | 69 | yes |
| vLLM | T_wm20_25 | thinking | 2.5x | wm20 | 107 | 46 | 4.7% | 45% | 0.19% | 30 | yes |
| vLLM | T_wm20_40 | thinking | 4.0x | wm20 | 239 | 51 | 1.7% | 74% | 0.18% | 30 | yes |
| vLLM | T_wm20_40_s2 | thinking | 4.0x | wm20 | 211 | 33 | 0.9% | 70% | 0.05% | 30 | yes |
| vLLM | T_wm20_40_s3 | thinking | 4.0x | wm20 | 215 | 53 | 0.5% | 70% | 0.05% | 30 | yes |
| vLLM | T_wm20_40_s4 | thinking | 4.0x | wm20 | 207 | 43 | 0.0% | 69% | 0.08% | 30 | yes |
| vLLM | T_wm20_40_s5 | thinking | 4.0x | wm20 | 226 | 46 | 2.7% | 73% | 0.42% | 90 | yes |
| vLLM | T_wm20_surge | thinking | surge | wm20 | 128 | 50 | 0.0% | 53% | 0.00% | 30 | yes |

## SGLang 0.5.21 (Exp02 cells)

| engine | cell | trace | load | arm | counted | good | evicted | gave up | rebuild share | hold p99 (s) | valid |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| SGLang | T_gate_25 | thinking | 2.5x | gate | 107 | 49 | 8.4% | 38% | 0.24% | 72 | yes |
| SGLang | T_known_25 | thinking | 2.5x | known | 107 | 50 | 0.0% | 36% | 0.00% | 30 | yes |
| SGLang | T_stock_10 | thinking | 1.0x | stock | 51 | 48 | 0.0% | 0% | 0.00% | 3 | yes |
| SGLang | T_stock_25 | thinking | 2.5x | stock | 107 | 49 | 8.4% | 38% | 0.28% | 72 | yes |
| SGLang | T_stock_25_AA | thinking | 2.5x | stock | 107 | 49 | 7.5% | 38% | 0.25% | 73 | yes |
| SGLang | T_wm10_25 | thinking | 2.5x | wm10 | 107 | 50 | 6.5% | 41% | 0.22% | 72 | yes |

## Notes

- The 8 seed-1 chat cells (C_*) are invalid: the capacity estimate was 2x too high, so 73-98% of requests gave up in every arm. The Cm_* cells replace them, at the measured capacity.
- Chat at the measured capacity (Cm_*): overload is queueing, not eviction. At most 6% of requests are evicted, 37-41% give up at 2.5x and 57-66% at 4x, and the median engine-inclusive hold is about 29 s in every arm. Good requests: stock and gate tie (103 at 2.5x, 96 at 4x); the watermarks are lower (wm10 101 and 86, wm20 85 and 75).
- Chat capacity, by the rule fixed before the probes: 1.15 req/s (0.5x the old formula). Probe 1 passed every step up to 1.15 req/s (no request gave up, TTFT p90 <= 1.4 s). Probe 2 failed from the next step on: 1.38 req/s had TTFT p90 8.5 s, and 1.6 req/s and above had 3-46% giving up. The Cm_* cells rerun the 8 chat cells at 2.5x and 4x of 1.15 req/s.
- Second seed at thinking 4x (s2, different arrivals) reverses the seed-1 order: gate 42, stock 41, wm10 36, wm20 33, against wm20 51, wm10 47, gate 36, stock 36 on seed 1. The A/A repeat (same arrivals) moves by 1 request, so at 4x the arrival seed, not run noise, drives most of the gap between arms.

- Five arrival seeds at thinking 4x (seed 1 plus s2-s5), good requests:

| arm | s1 | s2 | s3 | s4 | s5 | mean | range | rank per seed (1 = most good) | rebuild share range |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| stock | 36 | 41 | 40 | 38 | 41 | 39.2 | 36-41 | 3-4, 2, 3, 3-4, 3 | 3.62%-4.20% |
| gate | 36 | 42 | 36 | 38 | 36 | 37.6 | 36-42 | 3-4, 1, 4, 3-4, 4 | 1.05%-1.77% |
| wm10 | 47 | 36 | 42 | 41 | 45 | 42.2 | 36-47 | 2, 3, 2, 2, 2 | 1.02%-1.99% |
| wm20 | 51 | 33 | 53 | 43 | 46 | 45.2 | 33-53 | 1, 4, 1, 1, 1 | 0.05%-0.42% |

stock - gate per seed [0, -1, 4, 0, 5]: mean +1.6, 95% CI -1.8 to +5.0, higher in 2/5 seeds
wm10 - gate per seed [11, -6, 6, 3, 9]: mean +4.6, 95% CI -3.7 to +12.9, higher in 4/5 seeds
wm20 - gate per seed [15, -9, 17, 5, 10]: mean +7.6, 95% CI -5.3 to +20.5, higher in 4/5 seeds

  Within an arm the seeds move good requests by 5-20, against 1 request of A/A noise. wm20 is first on 4 seeds and last on s2; the gate is first on s2 and last or tied last on the other 4. No paired 95% interval excludes zero, so 5 seeds cannot rank the arms at 4x. The gate exceeds its 1% budget on every 4x seed (1.05-1.77%).
