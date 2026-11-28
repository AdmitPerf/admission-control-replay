# Topic 34 replan (2026-11-24)

## What Vizuara actually asked
Title: "A Recompute Budget That Holds on **Every Trace**."
Question: can one gate in front of an unmodified engine, with **no length knowledge and no per-trace tuning**,
hold its budget on every trace, keep goodput up to **4x** capacity, and how much would knowing lengths buy?

Their own page says the watermark tie "is the main risk, shown up twice", and that the gate
"has to earn its place on **changing traffic** and on **needing no tuning**, which neither run tested."

So the runs so far never tested the paper's claim:
- one trace (Thinking), one overload level (2.5x), steady traffic;
- one hand-picked watermark (10%), so we don't know whether 10% was simply lucky for this trace;
- 4x load was never run.

## The one story
**Claim under test:** one fixed gate setting is close to the best watermark for *each* trace and load,
while any single fixed watermark is wrong for at least one of them (it evicts too much on long outputs,
or leaves memory idle on short ones), and a load surge makes this worse.
Scored on user wait (hold incl. engine queue, abandoned counted) and goodput, not only rebuild share.

**Pre-registered kill rule:** if one fixed watermark is within 5% of the gate's goodput *and* hold p90
in every setting (4 grid settings + surge), the paper's answer is "a fixed watermark is enough".
That is still a clean, honest answer to Vizuara's question.

SGLang (already run, 6 cells) becomes one section: the gate only helps where the engine evicts.

## Experiments (vLLM 0.32.0 on Modal L40S, C = 190k, same harness)
| step | what | cells | cost |
|---|---|---|---|
| 0 | Free CPU work: vLLM image on Modal, 4x and wm5/wm20 cells in config, surge cell (new code), chat-trace check | 0 | $0 |
| 1 | Reproduce Raj's Exp02 stock and gate on Modal; stop if numbers are far off | 2 | ~$2 |
| 2 | Grid: {Thinking-long, Chat} x {2.5x, 4x} x {stock, gate, wm10, wm20}, + known-length on Thinking 2.5x and 4x (includes step 1 cells) | 16 | ~$18 |
| 3 | Surge: 1x -> 4x for 5 min -> 1x, Thinking-long; stock, gate, wm10, wm20 | 4 | ~$4.5 |
| 4 | Seed 2: stock, gate, best watermark at Thinking 2.5x, 4x and surge | 9 | ~$10 |
| | launches and calibration | | ~$3 |
| | **total** | 31 | **~$37** (about $9 already spent, so ~$46 of the $50 cap) |

Code stops at $50 total. Step 1 is a checkpoint: if it doesn't reproduce, we stop and spend nothing more.

## Open question
The gate budgets rebuild GPU time, which is tiny on vLLM (2-3%) and SGLang (<0.3%), so the 1% budget
barely binds. The same bound holds for any measured cost. A gate that budgets the thing users feel
(e.g. share of time requests sit paused after an eviction) may be the better design. It would add
~4 cells (~$4.5), which would need ~$4 more than the $50.
