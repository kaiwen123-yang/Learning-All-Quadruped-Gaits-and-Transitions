# Isaac Gym Dependency Matrix

| Component | Strict Route Need | Current Status | Risk | Action Before Install |
| --- | --- | --- | --- | --- |
| Python | Python 3.8 conda env `allgaits-igym-py38` | System Python 3.10.12 | High | User approval and conda command discovery. |
| Conda/mamba | Create isolated env | Raw audit showed `conda: command not found` | Medium | Locate conda/micromamba before P3.1. |
| Isaac Gym | Preview 4 SDK | Not present | High | User provides local package path. |
| CUDA driver | GPU visible through `nvidia-smi` | Visible | Medium | Record driver/runtime logs before import. |
| `nvcc` | Not strictly required for import | Not in PATH in audit | Low/medium | Do not change CUDA; record only. |
| PyTorch | Legacy Isaac Gym-compatible build | Not selected | High | Choose only inside isolated env after approval. |
| Unitree Go1 asset/env | Required for strict reproduction | Not integrated | Medium | Start after Isaac Gym import/headless gate. |
| legged_gym / Go1 reference | Possible reference dependency | Not cloned | Medium | Read-only until user approves source strategy. |
| WSL memory | Enough for env count | About 15 GiB visible | High | Start 128/256 envs; consider `.wslconfig` only with approval. |

No dependency in this matrix was installed during the longtask.
