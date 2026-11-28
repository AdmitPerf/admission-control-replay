# Topic 34: prior art, what the paper should claim, and where to send it

Checked 22 Nov 2026. Every venue date below was read on the official page that day.

## 1. The closest work, and what it means for us

**Stint** (Shi, Wan, Ruan, Huang, Lin, Li, arXiv 2611.20106, 15 Nov 2026) is now the nearest paper, and it appeared one week ago. It names our failure "KV thrashing": a preempted request loses and rebuilds its state again and again while producing little new output. On reasoning replays it finds that existing systems leave more than a fifth of requests stalled for over a minute, and that the median longest pause is 0.09 s for requests never preempted, 22 s for those preempted once and 40 s for those preempted twice or more. Its fix is engine-side (CPU snapshots of the KV, age-based readmission, a protected turn of decoding after return, length estimates from hidden states). Its own words: "preemption cannot be avoided without delaying admission." That is exactly the door we test. So our pause numbers (one stock request in ten paused for 66 s) are no longer a new finding by themselves. What is still open is the admission side: can a gate in front of an unmodified engine cut those pauses, and what does it cost in goodput and door wait?

**PreemptBench** (EMNLP 2026 Industry, aclanthology 2026.emnlp-industry.145, code github.com/KevinHuangW/preemptbench) benchmarks seven victim-choice rules on reasoning workloads. vLLM's default (evict the newest) is a strong baseline, and a length oracle for choosing the victim gives no significant gain. It also corrects goodput for "survivorship": it counts every accepted request, including late and unfinished ones. Two lessons for us: our "knowing the length bought nothing" result is consistent with theirs (on the victim side; ours is on the admission side), and our goodput must count requests that gave up in the proxy queue, as Exp02 already does.

**Basin** (arXiv 2611.02543) already uses feedback on a measured signal to set an admission budget, "following page-fault-frequency control", with the cache hit rate as the signal, a per-session length predictor and a profiled cliff, on prefill/decode-disaggregated SGLang for agent sessions. It has no stated bound. So "feedback instead of a model" is not new. What differs: our signal is rebuild time, we use no predictor, and we state the bound (with its fine print).

**Cheng, Do, Nguyen** (arXiv 2607.16892, IEEE IC2E 2026) reserve a quantile of the output length chosen by a cost ratio rho, and simulate with an assumed preemption penalty and "discard and restart" semantics. Our runs measure that penalty on a real engine that keeps generated tokens. It is much smaller than they assume.

**Virtual-queue and Lyapunov control for KV admission.** EdgeKV ("Lyapunov-Guided KV Cache Control for Multi-tenant Edge LLM Servicing", Euro-Par 2026) runs drift-plus-penalty control with virtual "SLO debt" queues over admission, quotas and eviction, in a simulator. With Gibbs and Candes (adaptive conformal inference, 2106.00170) and 1970s page-fault-frequency control, this confirms that the gate's update and its long-run bound are standard tools. We must present the bound as a known argument applied with care, not as a contribution.

**Theory of memory-constrained scheduling.** Jaillet et al.'s online KV scheduling model and the tight Theta(n) ratio that followed (2608.16944); GSA (Feng, Yang, Zhang, 2601.22996) and the regime-aware follow-up (2607.09248); fluid-guided WAIT (Ao et al., 2504.11320) and service-induced congestion (Ao et al., 2606.15555); flow control with stability (Dong and Cao, 2604.11001); a queueing model with KV memory (Nie, Si, Zhou, ICML 2026); the c-mu rule with known lengths (2611.04807). Most assume restart-on-eviction or known lengths. None measures what an eviction costs on vLLM or SGLang.

**Systems that touch preemption cost.** Llumnix (OSDI 2024) measured the latency penalty of preemption (8% of requests preempted at 62% memory load) and migrates requests across instances. Quota-based aging (2610.17795) and Cascade (2608.06557) work on fairness and starvation from the scheduling side.

Harshul's survey (Jain, Sah, Sah, Khatri, Sah, "Admission Control for LLM Inference Serving: A Systematic Review", Preprints.org 2026, DOI 10.20944/preprints202611.1079.v1) fits the related-work section directly: of 16 admission-primary papers no two share a baseline set, and none reports the observed range of the signal it reads. Our paper does both (stock, watermark and known-length baselines; the range of the rebuild share and of KV use).

## 2. What the paper should claim

The results so far say the gate holds its budget but does not raise goodput, and a fixed 10% watermark does as well or better. A paper whose headline is "the gate" would be reviewed against Stint, Basin and the watermark, and would lose. I recommend this headline instead:

**"On vLLM an eviction is cheap in GPU time but expensive in waiting, and admission at the door can buy back most of the waiting without changing the engine."**

It rests on three things we already have or will have after the re-scoring. First, rebuilds cost only 2 to 3% of GPU time, because vLLM evicts the request with the least progress and keeps its tokens. We showed SGLang does the same, so the claim should hold on both engines. Second, the real cost is the hold time: in Exp02, stock had 197 evictions, 29% of requests evicted and a p90 pause near 66 s; the gate had 37, 18% and about 40 s; the watermark 17, 8% and about 1 s. The mean TPOT limit hid all of it. Third, the cost of buying the pauses back moves to the door: the gates lost more requests in their own queue. So the honest metric is total hold (door wait plus pauses), and the paper should show the trade-off curve between hold time and goodput for each arm.

In that paper the recompute-budget gate becomes one point on the curve: the arm that holds a stated budget with no tuning per trace, with its bound stated with the fine print. The watermark is the strong simple baseline. Known-length is the ceiling. That is a measurement paper with a clear, checkable message, and it complements Stint (engine-side) instead of competing with it.

There is one setting where the gate itself might win, and it is worth one experiment, not the paper: a load that changes over time (a surge, as in Basin). A fixed watermark is tuned for one load; the gate adapts. If the gate beats the best fixed watermark across a surge, that becomes a second result. If not, we report it.

Before writing, two checks against the data are needed. The hold-time numbers above come from one seed and one load, so the p90 and p99 need the A/A repeat and, ideally, a second seed. And "the watermark is as good" rests on one seed, so it must be stated as "within noise" unless a second seed separates them.

## 3. Where to send it (US only)

| Venue | Where and when | Deadline | Fit |
|---|---|---|---|
| ICLR 2027 workshops | San Francisco, Apr 29-30, 2027 | Suggested Feb 1, 2027; workshop list due Nov 29, 2026 | Best workshop fit if an efficient-inference or systems workshop is accepted; check the list on Nov 29 |
| ACM SIGMETRICS 2027 (main track) | Atlanta, GA (FCRC), Jun 7-10, 2027 | Winter round: abstract Jan 4, paper Jan 11, 2027 (AoE) | Main track that values measurement papers; reachable if SGLang and a second seed land by early January |
| MLSys 2027 workshops | Bellevue, WA, Jun 21-25, 2027 | No call posted yet | Good fit; usually spring deadlines. Watch mlsys.org |
| OSDI 2027 (main track) | Baltimore, MD, Jul 7-9, 2027 | Abstract Dec 1, paper Dec 8, 2026 | Not reachable: needs a system and far more runs than 2 weeks allow |

Not US, so excluded: ICML 2027 (Rio de Janeiro), ACM ATC 2027 (Rennes), HotOS 2027 (Germany). Already past: MLSys 2027 main track (Oct 30), NSDI 2027 (Sep 17), ICLR 2027 main track (Sep 25).

My honest read on a main track: SIGMETRICS winter (Jan 11) is the one main track within reach, and only with the measurement framing above, both engines, at least two seeds, and the hold-time curve. That is about seven weeks. The workshop path (ICLR 2027 workshop, Feb 1) is the safe first target, and a workshop paper does not block a later SIGMETRICS or MLSys 2028 submission if the workshop is non-archival. I would plan the workshop version first and decide on SIGMETRICS by mid-December, once the SGLang numbers exist.
