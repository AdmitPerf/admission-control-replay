# Exp03 step 1: reproduce Raj's Exp02 on Modal vLLM 0.32.0 (one L40S, C = 190,000)

Engine reported 190,000 KV tokens; calibration PF 10,327 tok/s, tau_full 0.0567 s. Same cells and arrival seed (3425) as Exp02.

| measure | Raj stock | ours stock | Raj gate | ours gate |
|---|---|---|---|---|
| good requests (TTFT <= 30 s, TPOT <= 0.15 s), of 107 | 68 | 67 | 63 | 63 |
| abandoned before first token | 30 | 30 | ~38-41 (proxy) | 41 (proxy) |
| preemptions | ~197 | 187 | ~37 | 38 |
| rebuild share of GPU time | 2-3% | 2.6% | 0.35-0.72% | 0.79% |
| evicted requests, p90 pause | ~66 s | 59.6 s | ~40 s | 56.0 s |

Pre-registered step-1 check (config/exp03.json): goodput within 15% of Raj, stock interrupted_share >= 0.20 (ours 0.30),
gate rebuild_share <= 0.015 (ours 0.0079). **Pass.**

## Re-scored on user wait (tools/rescore.py, 5 s hold limit)

| arm | evicted share | hold p90 (incl. engine queue) | hold p99 | good at 5 s hold |
|---|---|---|---|---|
| stock | 23% | 120 s | 216 s | 47 |
| gate | 12% | 30 s (abandoned) | 156 s | 51 |

The old goodput rule (mean TPOT <= 0.15 s) ranks stock above the gate (67 vs 63) because a long pause averages out over
thousands of tokens. Counting the pauses, the gate is ahead (51 vs 47).

## Scorer fix found on this run

vLLM 0.32 logs a prefix-cache lookup for a preempted request on every scheduling attempt while it waits, not once at
resume (14,911 lookups for 232 preemptions). The scorer took the first lookup as the resume, so every vLLM pause came out
under 1 s and was dropped. It now takes the last lookup before the next preemption. Check: each finished request's
largest reconstructed pause is 0.06-1.6 s below its largest measured token gap. SGLang logs one lookup per resume, and its
scores are unchanged byte for byte. The synthetic engine now repeats lookups like vLLM, and the hand-made test covers it.
