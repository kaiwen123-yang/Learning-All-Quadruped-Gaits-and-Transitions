# Environment Audit

Generated: 2026-05-30T15:27:34+08:00

REPO_ROOT: `/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions`

WORKSPACE_ROOT: `/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions`

OBSIDIAN_VAULT_DIR: `/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/notes/obsidian`

## Judgement

- GitHub SSH: normal. See raw command output below.
- CUDA visibility: visible through `nvidia-smi`.
- Conda availability: uncertain. The original summary overestimated this from the raw log; P1.2 review found `conda` may not be on PATH and must be rechecked before P3.1.
- Current Python: `Python 3.10.12`.
- Isaac Gym Python fit: Isaac Gym Preview 4 commonly expects a Python 3.8 style environment; this current interpreter is only an audit baseline and should not be treated as the strict reproduction environment.
- Educational minimal reproduction fit: suitable if `numpy`, `matplotlib`, and `pytest` import successfully.
- Strict Isaac Gym reproduction fit: not yet validated. It needs a separate Python 3.8 conda environment, Isaac Gym Preview 4 import/headless tests, and small env-count smoke tests before training.
- Largest current risk: RTX 5080 Laptop GPU plus Ubuntu 22.04/WSL2 and about 15Gi total, 14Gi available WSL memory may be incompatible or insufficient for legacy Isaac Gym and large 4096-env runs.

## Prohibited Actions During This Stage

- Isaac Gym was not installed.
- Isaac Lab was not installed.
- No `sudo apt install` was run.
- System CUDA and shell profile files were not modified.
- No formal training was started.

## Raw Command Output


## pwd

```text
/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
```

## whoami

```text
kaiwen
```

## uname -a

```text
Linux LAPTOP-ATOM6ID4 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun  5 18:30:46 UTC 2025 x86_64 x86_64 x86_64 GNU/Linux
```

## lsb_release -a

```text
No LSB modules are available.
Distributor ID:	Ubuntu
Description:	Ubuntu 22.04.5 LTS
Release:	22.04
Codename:	jammy
```

## echo $WSL_DISTRO_NAME

```text
Ubuntu-22.04
```

## git --version

```text
git version 2.34.1
```

## git remote -v

```text
origin	git@github.com:kaiwen123-yang/Learning-All-Quadruped-Gaits-and-Transitions.git (fetch)
origin	git@github.com:kaiwen123-yang/Learning-All-Quadruped-Gaits-and-Transitions.git (push)
```

## git status

```text
On branch repro/bootstrap

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.env.example
	.gitignore
	configs/
	papers/
	pyproject.toml
	scripts/
	src/
	tests/

nothing added to commit but untracked files present (use "git add" to track)
```

## ssh -T git@github.com || true

```text
Hi kaiwen123-yang! You've successfully authenticated, but GitHub does not provide shell access.
```

## gh auth status || true

```text
github.com
  ✓ Logged in to github.com account kaiwen123-yang (/home/kaiwen/.config/gh/hosts.yml)
  - Active account: true
  - Git operations protocol: ssh
  - Token: gho_************************************
  - Token scopes: 'admin:public_key', 'gist', 'read:org', 'repo'
```

## nvidia-smi

```text
Sat May 30 15:27:34 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 590.62                 Driver Version: 592.01         CUDA Version: 13.1     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 5080 ...    On  |   00000000:02:00.0  On |                  N/A |
| N/A   47C    P8              8W /  175W |    3027MiB /  16303MiB |      1%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
```

## nvcc --version || true

```text
bash: line 1: nvcc: command not found
```

## python3 --version

```text
Python 3.10.12
```

## which python3

```text
/usr/bin/python3
```

## conda --version || micromamba --version || true

```text
bash: line 1: conda: command not found
bash: line 1: micromamba: command not found
```

## conda info || true

```text
bash: line 1: conda: command not found
```

## command -v bwrap || true

```text
/usr/bin/bwrap
```

## df -h

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sdd       1007G   98G  858G  11% /
rootfs          7.9G  2.7M  7.9G   1% /init
none            7.9G     0  7.9G   0% /dev/shm
none            7.9G  964K  7.9G   1% /run
none            7.9G     0  7.9G   0% /run/lock
none            7.9G  100K  7.9G   1% /run/user
tmpfs           1.6G   12K  1.6G   1% /run/user/1000
drivers         401G  282G  119G  71% /usr/lib/wsl/drivers
none            7.9G     0  7.9G   0% /usr/lib/wsl/lib
none            7.9G  4.0K  7.9G   1% /mnt/wsl
none            7.9G  324K  7.9G   1% /mnt/wslg/versions.txt
none            7.9G  324K  7.9G   1% /mnt/wslg/doc
none            7.9G     0  7.9G   0% /usr/lib/modules/6.6.87.2-microsoft-standard-WSL2
C:\             401G  282G  119G  71% /mnt/c
D:\             280G  157G  124G  56% /mnt/d
E:\             272G  193G   80G  71% /mnt/e
F:\             186G   91G   96G  49% /mnt/f
G:\             239G  202G   37G  85% /mnt/g
```

## free -h

```text
               total        used        free      shared  buff/cache   available
Mem:            15Gi       710Mi        14Gi       4.0Mi       326Mi        14Gi
Swap:           32Gi          0B        32Gi
```

## printenv | grep -E "CUDA|CONDA|ROS|WSL|PYTHON|ALLGAITS|OBSIDIAN" || true

```text
WSL2_GUI_APPS_ENABLED=1
OBSIDIAN_VAULT_DIR=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/notes/obsidian
WSL_DISTRO_NAME=Ubuntu-22.04
WSL_INTEROP=/run/WSL/1615_interop
ALLGAITS_REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
ALLGAITS_WORKSPACE_ROOT=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
WSLENV=
```
