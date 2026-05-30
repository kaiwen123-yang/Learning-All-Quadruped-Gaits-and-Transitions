# Isaac Gym Strict Route Final Decision

Generated: 2026-05-30T20:35:00+08:00

## Decision

Final P3.1.1 case: Case B.

`libpython3.8.so.1.0` exists, and command-scoped `LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}"` fixes `import isaacgym`. The next required gate, a minimal PyTorch CUDA kernel on RTX 5080 `sm_120`, fails.

Final failure type: `torch_sm120_failed`.

Strict Isaac Gym route status: `blocked_on_torch_sm120`.

## Evidence Chain

1. P3.1 failed at import with `libpython3.8.so.1.0` not found.
2. P3.1.1 proved the library exists in the conda env.
3. `ldd gym_38.so` showed `libpython3.8.so.1.0 => not found`.
4. Temporary `LD_LIBRARY_PATH` fixed Isaac Gym import and `gymapi`.
5. PyTorch reported RTX 5080 capability `[12, 0]`.
6. Minimal CUDA tensor allocation failed with:

```text
CUDA error: no kernel image is available for execution on the device
```

7. Passive Isaac Gym binary inspection found visible `sm_86` / `compute_86` markers in `libPhysXGpu_64.so`, but no visible `sm_120` / `compute_120` markers. `cuobjdump` was not available, so this is supportive rather than a formal cubin inventory.

## Consequence

Do not enter P3.2 Go1/legged_gym integration on this strict Isaac Gym stack.

Do not run official Isaac Gym headless samples, RL training, or environment-count scaling under this stack unless the user explicitly approves a new environment-level CUDA/PyTorch strategy. That kind of work is outside P3.1.1 and was not attempted.

## Recommendation

Move to the Isaac Lab engineering port longtask. It must remain labeled as an engineering port rather than a strict Isaac Gym reproduction.

## P4 Follow-Up

The user approved the switch to the Isaac Lab engineering port on 2026-05-30. The strict result remains:

- strict reproduction attempt = attempted and blocked by hardware/software stack;
- engineering port = ongoing Isaac Lab / Go2 migration;
- P3.2 Go1/legged_gym strict integration = cancelled/no-go.

P4 does not revise the strict Isaac Gym conclusion.

P4.1 update: the Isaac Lab engineering port remains separate from this strict-route decision. The strict Isaac Gym route is still `blocked_on_torch_sm120`. The Isaac Lab route is an engineering port and is currently blocked at the Isaac Sim / Omniverse EULA import gate after installation under the user-approved 24G WSL policy.
