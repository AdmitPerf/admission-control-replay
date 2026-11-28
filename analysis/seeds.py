"""Thinking 4x across arrival seeds: good requests per seed, rank within seed, mean/range per arm, paired gaps vs gate.
python seeds.py holds.json cells_dir"""
import json, sys, os, statistics as st, math
holds = {c["cell"]: c for c in json.load(open(sys.argv[1]))}
arms, seeds = ("stock", "gate", "wm10", "wm20"), ("", "_s2", "_s3", "_s4", "_s5")
g = {a: [holds[f"T_{a}_40{s}"]["good_full"] for s in seeds] for a in arms}
rb = {a: [json.load(open(os.path.join(sys.argv[2], f"T_{a}_40{s}", "measures.json")))["rebuild_share"] for s in seeds] for a in arms}
print("| arm | s1 | s2 | s3 | s4 | s5 | mean | range | rank per seed (1 = most good) | rebuild share range |")
print("|---|---:|---:|---:|---:|---:|---:|---|---|---|")
for a in arms:
    rk = []
    for i in range(5):
        v = sorted((g[b][i] for b in arms), reverse=True)
        lo, hi = v.index(g[a][i]) + 1, len(v) - v[::-1].index(g[a][i])
        rk.append(str(lo) if lo == hi else f"{lo}-{hi}")
    print(f"| {a} | " + " | ".join(map(str, g[a])) + f" | {st.mean(g[a]):.1f} | {min(g[a])}-{max(g[a])} | {', '.join(rk)} | "
          f"{min(rb[a]):.2%}-{max(rb[a]):.2%} |")
print()
tcrit = 2.776  # t(0.975, df=4)
for a in ("stock", "wm10", "wm20"):
    d = [x - y for x, y in zip(g[a], g["gate"])]
    m, s = st.mean(d), st.stdev(d)
    print(f"{a} - gate per seed {d}: mean {m:+.1f}, 95% CI {m - tcrit*s/math.sqrt(5):+.1f} to {m + tcrit*s/math.sqrt(5):+.1f}, "
          f"higher in {sum(x > 0 for x in d)}/5 seeds")
