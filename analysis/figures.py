"""Paper figures from scored runs. python figures.py VLLM_SCORED VLLM_CELLS SGL_SCORED SGL_CELLS OUTDIR"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
vs, vc, ss, sc, out = sys.argv[1:6]
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 200})
COL = {"stock": "#444444", "gate": "#d62728", "wm10": "#1f77b4", "wm20": "#2ca02c", "known": "#9467bd"}

def load(scored, cells):
    H = {c["cell"]: c for c in json.load(open(os.path.join(scored, "holds.json")))}
    for n, c in H.items():
        m = os.path.join(cells, n, "measures.json")
        c["rebuild_share"] = json.load(open(m))["rebuild_share"] if os.path.exists(m) else None
    R = {}
    for l in open(os.path.join(scored, "requests.jsonl")):
        r = json.loads(l)
        if r.get("schema") == "admitperf.request/1":
            R.setdefault(r["run_id"].split("/")[-1], []).append(r)
    return H, R

VH, VR = load(vs, vc)
SH, SR = load(ss, sc)
valid = lambda n: not n.startswith("C_") and "probe" not in n

# Fig 2: rebuild share vs p99 hold, every valid cell
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for H, mk, eng in ((VH, "o", "vLLM"), (SH, "s", "SGLang")):
    for n, c in H.items():
        if valid(n) and c["rebuild_share"] is not None:
            ax.scatter(100 * c["rebuild_share"], c["hold_full_p99"], marker=mk, s=16, color=COL.get(c["arm"], "k"),
                       alpha=0.85, edgecolor="none" if eng == "vLLM" else "k", linewidth=0.5)
for a, cl in COL.items():
    ax.scatter([], [], color=cl, s=16, label=a)
ax.scatter([], [], marker="o", color="w", edgecolor="k", label="vLLM")
ax.scatter([], [], marker="s", color="w", edgecolor="k", label="SGLang")
ax.axvline(1.0, ls=":", color="grey", lw=0.8)
ax.text(1.05, 250, "1% budget", fontsize=6, color="grey")
ax.set_xlabel("rebuild share of GPU time (%)")
ax.set_ylabel("p99 hold incl. engine queue (s)")
ax.legend(fontsize=5.5, ncol=2, frameon=False, loc="upper left", bbox_to_anchor=(0.02, 0.98))
fig.tight_layout(); fig.savefig(os.path.join(out, "rebuild_vs_hold.pdf")); plt.close(fig)

# Fig 3: CDF of engine-inclusive hold, thinking 2.5x, stock and gate on both engines
def holds(R, n):
    return np.sort([r["hold_incl_engine_queue_s"] for r in R[n] if r["status"] != "censored" and r["t_arr"] < 720])
fig, ax = plt.subplots(figsize=(3.4, 2.2))
for R, eng, ls in ((VR, "vLLM", "-"), (SR, "SGLang", "--")):
    for arm in ("stock", "gate", "wm10"):
        x = holds(R, f"T_{arm}_25")
        ax.step(np.maximum(x, 0.05), np.arange(1, len(x) + 1) / len(x), where="post", ls=ls, color=COL[arm], lw=1,
                label=f"{eng} {arm}")
ax.axvline(5, color="grey", lw=0.6, ls=":"); ax.text(5.3, 0.04, "5 s limit", fontsize=6, color="grey")
ax.axvline(30, color="grey", lw=0.6, ls=":"); ax.text(32, 0.04, "give up", fontsize=6, color="grey")
ax.set_xscale("log"); ax.set_xlabel("hold incl. engine queue (s)"); ax.set_ylabel("share of requests")
ax.legend(fontsize=5.5, frameon=False, ncol=2, loc="upper left")
fig.tight_layout(); fig.savefig(os.path.join(out, "hold_cdf.pdf")); plt.close(fig)

# Fig 4: good requests at thinking 4x by seed
seeds = ("", "_s2", "_s3", "_s4", "_s5")
fig, ax = plt.subplots(figsize=(3.4, 2.1))
for j, arm in enumerate(("stock", "gate", "wm10", "wm20")):
    y = [VH[f"T_{arm}_40{s}"]["good_full"] for s in seeds]
    ax.plot(np.arange(1, 6) + (j - 1.5) * 0.06, y, "-o", ms=3, lw=1, color=COL[arm], label=arm)
ax.set_xticks(range(1, 6)); ax.set_xlabel("arrival seed"); ax.set_ylabel("good requests (hold $\\leq$ 5 s)")
ax.text(4.6, 33.5, "A/A noise: 1", fontsize=6, color="grey")
ax.legend(fontsize=6, frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.15))
fig.tight_layout(); fig.savefig(os.path.join(out, "seeds_4x.pdf")); plt.close(fig)
print("counted check", len(holds(VR, "T_stock_25")), VH["T_stock_25"]["counted"])
