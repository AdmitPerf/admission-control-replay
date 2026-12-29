"""Good requests at several hold limits, from the saved per-request records (no new runs).

python hold_limits.py requests.jsonl holds.json [requests.jsonl holds.json ...] > hold_limits.json

A request counts if it arrived in the first COUNT_WINDOW_S seconds. It is good at limit L when it finished and
  combined:  first wait + sum of later pauses <= L      (the paper's hold, hold_incl_engine_queue_s)
  split:     first wait <= L and sum of later pauses <= L, each checked on its own
  first:     first wait <= L, pauses ignored
  pauses:    sum of later pauses <= L, first wait ignored
The combined count at 5 s must equal the scored good_full, which this script asserts."""
import json, sys
from collections import defaultdict

COUNT_WINDOW_S = 720.0
LIMITS = (2, 5, 10, 20, 30)


def score(req_path, holds_path):
    recs = defaultdict(list)
    for line in open(req_path):
        r = json.loads(line)
        if r["schema"] == "admitperf.request/1":
            recs[r["run_id"].split("/", 1)[1]].append(r)
    out = []
    for c in json.load(open(holds_path)):
        rs = recs.get(c["cell"], [])
        if not rs and c["counted"]:
            out.append(dict(cell=c["cell"], missing=True))
            continue
        win = [r for r in rs if r["t_arr"] < COUNT_WINDOW_S]
        ok = [r for r in win if r["status"] == "ok"]
        row = dict(cell=c["cell"], arm=c["arm"], load=c["load"], counted=len(win), finished=len(ok))
        assert len(win) == c["counted"], (c["cell"], len(win), c["counted"])
        for L in LIMITS:
            fw = lambda r: r["first_wait_s"] <= L
            pz = lambda r: sum(r["pauses_s"]) <= L
            row[f"combined_{L}"] = sum(r["hold_incl_engine_queue_s"] <= L for r in ok)
            row[f"split_{L}"] = sum(fw(r) and pz(r) for r in ok)
            row[f"first_{L}"] = sum(fw(r) for r in ok)
            row[f"pauses_{L}"] = sum(pz(r) for r in ok)
        assert row["combined_5"] == c["good_full"], (c["cell"], row["combined_5"], c["good_full"])
        out.append(row)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    res = {}
    for i in range(0, len(a), 2):
        res[a[i]] = score(a[i], a[i + 1])
    json.dump(res, sys.stdout, indent=1)
