"""Check published CSVs and rebuild both plots without weights or video data."""
import argparse
import csv
import math
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1] / "result"
LEVELS = ["alpha0", "alpha025", "alpha05", "alpha1", "alpha4", "blur"]


def read(path):
    with (ROOT / path).open(newline="") as stream:
        return list(csv.DictReader(stream))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def table1():
    folder = "reproduction/stats/"
    data = read(folder + "reproduction.csv")
    video = read(folder + "videomae_seed0.csv") + read(folder + "videomae_frozen_seed0.csv")
    values = {}
    for metric, rows in [("FID", data), ("FVD", data), ("VideoMAE", video)]:
        subset = [r for r in rows if r["metric"] == ("FID" if metric == "FID" else "FVD")]
        scores = {r["condition"]: float(r["value"]) for r in subset if r["seed"] == "0"}
        check(len(subset) == len(scores) == 11, metric)
        s, st = [mean(scores[f"{mode}_sev{k}"] for k in range(1, 6)) for mode in ("S", "ST")]
        observed = (s, st, 100 * (st / s - 1), scores["frozen"])
        expected = {"FID": (119.53, 116.59, -2.5, 7.84),
                    "FVD": (1449.59, 1663.08, 14.7, 907.37),
                    "VideoMAE": (287.81, 861.25, 199.2, 796.66)}
        check(tuple(round(x, n) for x, n in zip(observed, (2, 2, 1, 2))) == expected[metric], metric)
        values[metric] = scores
    controls = read("checkA/stats/checkA.csv")
    baseline, = [float(r["value"]) for r in controls if r["condition"] == "A2_same_distribution"]
    check(round(baseline, 2) == 73.98, "Check A")
    return values, baseline


def table2():
    folder = "extension/stats/all_seeds/"
    raw = read(folder + "extension.csv")
    scores = {(r["condition"], int(r["seed"])): float(r["value"]) for r in raw if r["metric"] == "FVD"}
    check(len(raw) == len(scores) == 66, "Extension coverage")
    rows = read(folder + "summary.csv")
    summary = {(r["dataset"], r["condition"]): r for r in rows}
    check(len(rows) == len(summary) == 18, "Summary coverage")
    for scene, n in [("simple", 5), ("tennis", 3), ("asphalt", 3)]:
        for seed in range(n):
            d = [scores[f"{scene}_{k}", seed] for k in LEVELS]
            check(all(x < y for x, y in zip(d[:4], d[1:5])), (scene, seed))
        for k in LEVELS:
            group = [scores[f"{scene}_{k}", i] for i in range(n)]
            row = summary[scene, k]
            check(int(row["n"]) == n, (scene, k))
            for field, calc in [("mean", mean), ("std", stdev)]:
                value = float(row[field])
                check(math.isclose(value, calc(group), rel_tol=1e-9), (scene, k, field))
                row[field] = value
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plots", type=Path, help="New output directory for both PNGs")
    args = parser.parse_args()
    values, baseline = table1()
    summary = table2()
    print("Passed Table 1, Check A baseline, 11 orderings and 18 Table 2 summaries.")
    if args.plots:
        import run_extension
        import run_reproduction
        args.plots.mkdir(parents=True, exist_ok=False)
        run_reproduction.plot(args.plots / "reproduction.png", values, baseline)
        run_extension.plot(args.plots / "extension.png", summary)
