# Reproducing the FVD experiments

[Final report](../project_report_ChanyoungKim.pdf) · [Table and figure guide](../README.md) · [Recorded results](result/) · [Upstream toolkit README](https://github.com/chanyoung4math/snu-fall-2026-signal-processing/blob/a90ca63e75173ad6bc53716e04eb199cbaeeb9ba/experiments/README.md)

For a quick CPU check, follow sections 1–2. For Table 1 continue through section 5. For Table 2 run sections 1–3 and 6. The full runs require a CUDA GPU, UCF-101 and network access for model weights. All commands use Bash.

## Verify the archived results first

From the course repository root in the original checkout, run `python experiments/scripts/check_report.py` with Python 3.10. This checks the three Table 1 rows, the clean baseline, the ordering in each extension run and all 18 means and sample SDs. With the dependencies installed, add `--plots rebuilt-plots` to regenerate both graphs in a new directory. This reads the published CSVs without running inference.

## 1. Isolate a rerun

Start at the course repository root with the desired commit checked out. Run this block once in a new Bash session. It creates a detached Git worktree next to this checkout. Only the new copy's published outputs move to `published-result/`. Your original checkout stays intact.

```bash
set -euo pipefail
run_dir=$(mktemp -d "$PWD/../fvd-run.XXXXXXXX")
git worktree add --detach "$run_dir" HEAD
cd "$run_dir/experiments"
mv result published-result
mkdir result
printf 'Run directory: %s\n' "$PWD"
```

Stay in that **same directory** for the remaining commands. Keep this worktree local. Its Git status will reflect the moved files. Use a new worktree for each independent run.

Why isolate the entire directory? Even without large arrays, tracked JSON metadata and preview folders can block generation. Check A can overwrite its CSV and JSON. VideoMAE's `--resume` can reuse a completed result pair. A fresh tree keeps these behaviors separate from the evidence submitted with the report.

## 2. Install and check on CPU

The recorded Linux environment used Python 3.10, PyTorch 2.5.1 and CUDA 12.1. Install from this directory so the editable package uses the bundled code. See [requirements](requirements.txt) and [environment notes](../project_scripts/0_environment.md).

```bash
conda create -n cdfvd python=3.10 -y
conda activate cdfvd
python -m pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121
python -m pip install -r requirements.txt
python -m pip check
python scripts/test_features.py --cpu-only --seed 42
python scripts/test_render.py --seed 0
python -m project.render --preview --dataset simple --seed 0
```

If the environment already exists, activate it and skip creation. Inspect `result/test_features/stats/results.json` and `result/extension/data/preview/simple_seed0/clip0.gif`. These checks need neither UCF-101 nor pretrained weights.

## 3. Prepare disjoint UCF-101 samples

Extract [UCF-101](https://www.crcv.ucf.edu/data/UCF101/UCF101.rar) under `data_download/UCF-101/<class>/*.avi` in this worktree, or link an existing extracted dataset there. The 13 uncompressed clean, distorted and frozen arrays alone occupy 19.5 GiB. Allow additional space for the dataset, feature caches, rendered clips and weights. See [storage](project/STORAGE.md) and [sampling](project/ucf_clips.md).

```bash
export CUDA_VISIBLE_DEVICES=0
python -c 'import torch; print(torch.cuda.get_device_name(0))'
test -d data_download/UCF-101
clean=result/ucf101_clean
exp=result/reproduction
python -m project.ucf_clips --seed 0 --out "$clean/data/clips_seed0"
python -m project.ucf_clips --seed 1 --exclude "$clean/data/clips_seed0.json" --out "$clean/data/clips_seed1"
```

Each set has 2,048 clips of 16 frames at 128 × 128. Seed 1 excludes the videos in the seed 0 manifest. Tennis and Asphalt use frames from the seed 1 cache. Keep each array together with its JSON metadata.

## 4. Generate Table 1 inputs and run Check A

Inspect the four preview clips under `result/reproduction/data/preview/` before generating the ten blur sets.

```bash
python -m project.corrupt_ucf --preview --seed 0
```

```bash
python -m project.corrupt_ucf --full --seed 0
python -m project.make_frozen --seed 0
for seed in 0 1; do
  python -m project.extract_latents --input "$clean/data/clips_seed${seed}.npy" --out "$clean/latent/i3d_clean_seed${seed}"
done
for condition in {S,ST}_sev{1..5} frozen; do
  python -m project.extract_latents --input "$exp/data/${condition}_seed0.npy" --out "$exp/latent/i3d_${condition}_seed0"
done
stats=i3d_ucf101_2048_res128_len16_skip1_seed0.pkl
mkdir -p cdfvd/fvd_stats_cache
curl -fL "https://content-debiased-fvd.github.io/files/$stats" -o "cdfvd/fvd_stats_cache/$stats"
test ! -e result/checkA/stats/checkA.csv && test ! -e result/checkA/stats/checkA.json || exit 1
python scripts/run_checkA.py
```

Check A uses the public reference statistics, both clean sets and the severity-5 features. Keep its default output path so Table 1 scoring finds the clean baseline.

## 5. Score Table 1

```bash
python scripts/run_reproduction.py --seed 0
python scripts/run_videomae.py --seed 0 --include-frozen --resume
```

Compare `result/reproduction/stats/` with the [published files](result/reproduction/stats/). Check for both metrics across 11 conditions in `reproduction.csv`. Missing inputs can cause partial results. For VideoMAE-v2, average the five S and five ST rows separately in `videomae_seed0.csv` and read Frozen from `videomae_frozen_seed0.csv`.

## 6. Render and score Table 2

The CPU step already created Simple. Generate the two remaining previews separately to avoid a collision. The first full pass generates α = 4 for seed 0. The completion pass adds it for every remaining seed.

```bash
for scene in tennis asphalt; do
  python -m project.render --preview --dataset "$scene" --seed 0
done
python -m project.render --check
python -m project.render --full
python -m project.render --full --complete-alpha4
python scripts/run_extension.py --all-alpha4
```

Compare [all-seed results](result/extension/stats/all_seeds/) with `result/extension/stats/all_seeds/`. Expect 66 scores across 11 runs, six conditions each. The following check validates the seed coverage and ordering independently of the graph.

```bash
python - <<'PY'
import csv
from pathlib import Path
path = Path("result/extension/stats/all_seeds/extension.csv")
with path.open(newline="") as stream:
    rows = list(csv.DictReader(stream))
scores = {(r["condition"], int(r["seed"])): float(r["value"]) for r in rows}
assert len(scores) == len(rows) == 66
for scene, count in [("simple", 5), ("tennis", 3), ("asphalt", 3)]:
    for seed in range(count):
        d = [scores[f"{scene}_{k}", seed] for k in
             ("alpha0", "alpha025", "alpha05", "alpha1", "alpha4", "blur")]
        assert all(x < y for x, y in zip(d[:4], d[1:5])), (scene, seed, d)
print("Verified all 11 runs")
PY
```

## Restarting safely

- After an interruption, inspect the last completed stage and its metadata. Use VideoMAE's `--resume` only for the same inputs and settings.
- For a scoring-only rerun, use a fresh `--out` directory with `run_reproduction.py` or `run_extension.py`. This changes the stats destination only. Cached features still use their original paths.
- For a new generation run, repeat section 1 from the original checkout. Preserve the previous run for comparison.

The bundled evaluation library derives from [Ge et al., CVPR 2024](https://github.com/songweige/content-debiased-fvd). See the [MIT license](LICENSE).
