# SGLang replay plan (not started; waiting for Harshul's yes)

Prices were checked on the providers' pages on 22 Nov 2026.

## What it answers

Do evictions cost the same on SGLang as on vLLM, and does the ranking of the arms (stock, gate, known-length, 10% watermark) hold? We use the same model (Qwen3-8B, same revision), the same GPU type (one L40S), the same KV cap (190,000 tokens), the same trace, the same cells and the same scoring (rebuild share plus the new hold-time scores).

## Two things in SGLang that change the experiment

1. **SGLang reads `max_new_tokens` when it admits a request.** It reserves min(max_new_tokens, 4096) tokens times a ratio it adapts (`SGLANG_CLIP_MAX_NEW_TOKENS_ESTIMATION`, default 4096). The vLLM runs sent max_tokens = the true length. On SGLang that would leak the length to the engine for every request under 4,096 tokens, which is half our trace (the median is 4,085). Fix: send max_new_tokens = 16,000 (the clip) for every request, and have the proxy close the stream after the trace length. SGLang then aborts the request and frees its memory, just as if it had finished.
2. **Stock SGLang is already a reservation gate.** Because of point 1, plain SGLang holds requests back by its own estimate, while vLLM admits greedily. So "stock" means something different on the two engines, and the paper must say so. It is also a result in its own right: does SGLang's built-in reservation already give what our gate gives?

SGLang evicts ("retracts") the request with the fewest decoded tokens, keeps its tokens, and always keeps one request running. That matches the condition in the corrected bound.

## Free work first (my time, no GPU)

- **Server launcher.** `--max-total-tokens 190000 --disable-radix-cache --max-running-requests 256 --context-length 40960 --chunked-prefill-size 8192 --random-seed 0`, versions pinned in a lockfile.
- **Retraction log.** SGLang has no plugin hook like vLLM's. A small `sitecustomize.py` on the server's PYTHONPATH wraps `ScheduleBatch.retract_decode` and the re-admission of a retracted request, and writes the same `preempt`/`lookup` lines as the vLLM plugin. It changes no decision. Risk: the scheduler runs in a child process, so this has to be checked in the GPU smoke test.
- **Proxy changes.** SGLang streaming, the 16,000-token max with the proxy cutting the stream at the trace length, and reading SGLang's metrics (it exports a retraction counter). The gate arms stay as they are.
- **CPU checks.** Run the synthetic engine with SGLang's eviction order, run the existing fake-engine plumbing test against an SGLang-shaped fake, and run the hold-time re-scorer on the output.

## Paid runs, in stages (each stage needs your yes)

Each cell lasts 1,260 s plus up to 3 min of drain, about 24 min in all.

| Stage | What | GPU time |
|---|---|---|
| 0 | Setup, 16 GB model download, smoke test (4 short cells), calibration | ~0.8 h |
| 1 | The 6 core cells of Exp02, one seed | ~2.4 h |
| 2 (optional) | The 3 remaining cells, plus a second seed of the 6 core cells | ~3.6 h |

## Cost per provider

| Provider | GPU and rate | Stages 0+1 | All stages | Note |
|---|---|---|---|---|
| RunPod | L40S pod, $1.09/h (16 vCPU, 94 GB RAM) | ~$3.50 | ~$7.40 | Cheapest exact match. A pod bills while idle, so the budget stop must delete the pod |
| Modal | L40S $1.95/h plus 8 CPU cores and 32 GiB ≈ $2.59/h | ~$8.30 | ~$17.60 | Billed per second. Close to the $20 cap if all stages run. The Starter plan includes $30/month of credits |
| Lambda | No L40S; nearest is an A6000 48 GB at $1.09/h | n/a | n/a | Not recommended: a different GPU makes the results incomparable with the vLLM L40S runs |
| Anthropic / OpenAI | not needed | $0 | $0 | |

These estimates include a 10% margin on GPU time. Disk and egress are cents.

## Budget stop (in code)

- A ledger file records every started hour at the provider's rate.
- Before each cell the runner checks that spend so far plus the next cell stays under the cap (hard cap $20 per provider; the default stop is the estimate for the stage you approve). If not, it stops cleanly.
- A second guard on the provider side: on Modal, a function timeout of cap / rate; on RunPod, the pod deletes itself at the same deadline.
- The run refuses to start without an explicit `--approved-usd` argument.

## My recommendation

RunPod for stages 0 and 1 (about $3.50), after the free work passes on CPU. Then decide on stage 2 from the results. Compare against vLLM only when the vLLM numbers come from the same L40S type.
