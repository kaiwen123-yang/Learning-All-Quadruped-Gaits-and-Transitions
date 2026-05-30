# Reproduce

## Stage 0: Audit Only

```bash
cd /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
git checkout repro/bootstrap
scripts/bootstrap_workspace.sh
scripts/env_check.sh
```

This records the current WSL, CUDA, Git, conda, Python, disk, memory, and environment-variable state. It does not install Isaac Gym, Isaac Lab, system packages, or CUDA changes.

## Stage 1: Educational Minimal Reproduction

```bash
python3 -m pytest
python scripts/plot_gait_timings.py
python scripts/smoke_cpg.py
scripts/sync_workspace.sh
```

Expected outputs:

- `$WORKSPACE_ROOT/results/gait_phase_matrices.json`
- `$WORKSPACE_ROOT/figures/gait_timings/*.png`
- `$WORKSPACE_ROOT/figures/cpg_smoke/*_smoke.png`
- `$WORKSPACE_ROOT/results/minimal_cpg/*.npz`
- `$WORKSPACE_ROOT/results/minimal_cpg/summary.json`
- `$WORKSPACE_ROOT/logs/minimal_cpg_smoke.log`
- `$OBSIDIAN_VAULT_DIR/06_Results/*.md`

## Stage 2: Strict Reproduction Gate

Do not start this without explicit approval. The strict path requires a separate Python 3.8 conda environment and Isaac Gym Preview 4 import/headless validation before any training.

Planning-only scripts:

```bash
bash scripts/check_install_prereqs_dryrun.sh
bash scripts/plan_create_conda_env.sh
bash scripts/plan_isaacgym_import_test.sh
bash scripts/plan_headless_sample_test.sh
```

These are DRY RUN scripts. They do not create environments, install packages, download SDKs, or run samples.

P3.1 approved validation command:

```bash
conda run -n allgaits-igym-py38 python scripts/test_isaacgym_import.py
```

Current result: `import isaacgym` failed with `libpython3.8.so.1.0` loader error. Stop here unless a new strict-route retry is approved. Do not run official headless samples, Go1 integration, RL training, or environment-count scaling while this gate is failed.

P3.1.1 closure command:

```bash
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-igym-py38
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}"
python scripts/test_isaacgym_import_ldpath.py
python scripts/test_torch_cuda_smoke.py
```

Closure result: `LD_LIBRARY_PATH` fixed Isaac Gym import, but the Torch CUDA smoke test failed on RTX 5080 `sm_120` with `no kernel image is available for execution on the device`. Do not run official headless samples or Go1 integration under this strict stack.

## Stage 3: Engineering Port Gate

Use Isaac Lab only as a fallback or explicit user choice. This is an engineering port, not a strict reproduction.
