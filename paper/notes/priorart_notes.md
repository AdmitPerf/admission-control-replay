# Prior-art notes (working)
- PreemptBench, EMNLP Industry 2026 (aclanthology 2026.emnlp-industry.145; github KevinHuangW/preemptbench): 7 victim policies, LIFO (vLLM default) strong; length oracle no gain; SLO breach incl. survivorship; post-hoc rescoring.
- Stint arXiv 2611.20106 (Nov 15 2026): "KV thrashing"; existing systems leave >1/5 of requests stalled >1 min; CPU snapshot, age-based readmission, protection; Qwen3-32B H200; no pause >50 s; p99 TPOT -50.7%.
- Basin 2611.02543: agent sessions, PD-disaggregated SGLang, metastability, budget adapted from hit-rate feedback (PFF), length predictor.
- Cheng/Do/Nguyen 2607.16892 (IEEE IC2E'26): DRO reservation, critical fractile, assumed preemption cost.
- Euro-Par 2026 EdgeKV: Lyapunov drift-plus-penalty with virtual debt queues for KV admission (simulator).
- Nie/Si/Zhou ICML 2026 "Queueing LLM Inference": stability with KV memory.
- Dong & Cao 2604.11001 flow control, activation budget, stability.
- Ao et al 2504.11320 fluid-guided (WAIT); Ao et al 2606.15555 service-induced congestion.
- cmu-rule 2611.04807 (known lengths).
- Feng/Yang/Zhang GSA 2601.22996; regime-aware 2607.09248; tight ratio 2608.16944 (Jaillet model).
- Quota-based aging 2610.17795; Cascade 2608.06557; Llumnix OSDI24 (preemption loss quantified: 8% preempted at 62% load).
- PAVE partial KV eviction MASCOTS 2026.
- Gibbs & Candes 2106.00170 ACI; PFF control (Chu & Opderbeck 1972).
- Stint details: Shi, Wan, Ruan, Huang, Min Lin, Jialin Li. Fig 2: median longest pause by preemption count 0/1/2+ = 0.09/22.1/39.7 s (LCB200, Qwen3-32B). Uses CPU snapshots, age-based readmission, protection, hidden-state remaining-length estimates. vLLM-like recompute baseline.
# Venues (verified Nov 22 2026)
- MLSys 2027: Bellevue WA, Jun 21-25 2027; paper deadline Oct 30 2026 (PASSED). mlsys.org/Conferences/2027/Dates
- ICLR 2027: main Apr 26-28, workshops Apr 29-30 2027 in San Francisco (iclr.cc CallForWorkshops). Main deadline passed. Workshop paper deadlines TBD (accepted workshops list).
- ICLR 2027 workshop guidelines (iclr.cc/Conferences/2027/WorkshopGuidelines): workshop acceptance Nov 29 2026; suggested contribution deadline Feb 1 2027; mandatory accept notification Feb 26 2027. SF Apr 29-30 2027.
- ICML 2027: Rio de Janeiro, Brazil (NOT US). Deadline Jan 22 2027.
- SIGMETRICS 2027: Atlanta GA (FCRC) Jun 7-10 2027; winter round abstract Jan 4 2027, paper Jan 11 2027 AoE. sigmetrics.org/sigmetrics2027/pages/cfp.html
- OSDI 27: Baltimore Jul 7-9 2027; abstract Dec 1, paper Dec 8 2026.
- ATC 2027: Rennes France (NOT US), Jan 19 2027.
- NSDI 27 Providence RI May 11-13 2027; both deadlines passed.
- HotOS XXI 2027: Burghausen Germany (NOT US), Feb 1 2027.
- MLSys 2027 workshops: no call found yet (Bellevue WA, Jun 21-25 2027).
# Pricing (checked Nov 22 2026)
- Modal L40S $0.000542/s = $1.95/h GPU; CPU $0.0000131/core/s; mem $0.00000222/GiB/s. modal.com/pricing
- Lambda: no L40S. A6000 48GB $1.09/h, A100 40GB $1.99/h, GH200 96GB $2.59/h, A10 $1.29. lambda.ai/pricing
- RunPod L40S pod $1.09/h (16 vCPU, 94 GB RAM); serverless 48GB tier $1.89/h. runpod.io/pricing
