# Figure 3 Timing Audit

## Scope

This P1.1 audit checks the consistency between the AllGaits Fig. 3 contact timing values supplied by the user, `src/allgaits/gaits.py`, exported phase matrices, CPG coupling sign, tests, and documentation wording.

The required local PDF path was checked:

`$WORKSPACE_ROOT/papers/2411.04787v1.pdf`

It was not present during this audit. See `docs/NEED_USER_INPUT.md`. The audit below uses the user-supplied Fig. 3 timing values and does not add new uncited paper claims.

## 1. Fig. 3 Raw 2x2 Contact Timing

The raw visual tables are interpreted as:

```text
top-left     top-right
bottom-left  bottom-right
```

| Gait | Raw 2x2 timing |
| --- | --- |
| Lateral Sequence Walk | `[[0.5, 0.0], [0.25, 0.75]]` |
| Amble | `[[0.5, 0.0], [0.3, 0.8]]` |
| Trot | `[[0.5, 0.0], [0.0, 0.5]]` |
| Pace | `[[0.5, 0.0], [0.5, 0.0]]` |
| Bound | `[[0.0, 0.0], [0.5, 0.5]]` |
| Pronk | `[[0.0, 0.0], [0.0, 0.0]]` |
| Canter | `[[0.7, 0.0], [0.0, 0.3]]` |
| Transverse Gallop | `[[0.5, 0.6], [0.0, 0.1]]` |
| Rotary Gallop | `[[0.6, 0.5], [0.0, 0.1]]` |

## 2. Code LEG_ORDER

`src/allgaits/gaits.py` defines:

```python
LEGS = ("FR", "FL", "HR", "HL")
```

## 3. Visual 2x2 To LEG_ORDER Mapping

Mapping assumption:

```text
top-left     -> FR
top-right    -> FL
bottom-left  -> HR
bottom-right -> HL
```

Therefore the phase vector is always:

```text
[FR, FL, HR, HL] = [top-left, top-right, bottom-left, bottom-right]
```

This convention is now encoded as `FIGURE3_VISUAL_LAYOUT = (("FR", "FL"), ("HR", "HL"))`.

## 4. Code Phase Vectors

| Gait key | Display name | Phase vector `[FR, FL, HR, HL]` |
| --- | --- | --- |
| `walk` | Walk | `[0.5, 0.0, 0.25, 0.75]` |
| `amble` | Amble | `[0.5, 0.0, 0.3, 0.8]` |
| `trot` | Trot | `[0.5, 0.0, 0.0, 0.5]` |
| `pace` | Pace | `[0.5, 0.0, 0.5, 0.0]` |
| `bound` | Bound | `[0.0, 0.0, 0.5, 0.5]` |
| `pronk` | Pronk | `[0.0, 0.0, 0.0, 0.0]` |
| `canter` | Canter | `[0.7, 0.0, 0.0, 0.3]` |
| `transverse_gallop` | Transverse Gallop | `[0.5, 0.6, 0.0, 0.1]` |
| `rotary_gallop` | Rotary Gallop | `[0.6, 0.5, 0.0, 0.1]` |

## 5. Phase Bias Matrix Formula

The code uses:

$$
\phi_{ij}=2\pi(p_j-p_i)
$$

where \(p_i\) is the phase offset for leg \(i\) in cycle units under `LEG_ORDER=[FR, FL, HR, HL]`.

## 6. Eq. 2 Coupling Sign

The CPG equation uses:

$$
\dot\theta_i=\omega_i+\sum_j r_j w_{ij}\sin(\theta_j-\theta_i-\phi_{ij})
$$

With \(\phi_{ij}=2\pi(p_j-p_i)\), the coupling term is zero at the target relative phase:

$$
\theta_j-\theta_i=\phi_{ij}.
$$

The local sign is stabilizing: if \(\theta_i\) is slightly ahead while other legs are at target phase, the term for leg \(i\) becomes negative and pulls it back. This is tested in `tests/test_phase_convention.py`.

## 7. Sanity Check Results

- All 9 gaits exist in code.
- `LEG_ORDER` is fixed as `[FR, FL, HR, HL]`.
- Every phase vector has shape `(4,)`.
- Every \(\Phi\) has shape `(4,4)`.
- Every diagonal entry is 0.
- Every \(\Phi\) is finite.
- \(\Phi\) is antisymmetric exactly under the unwrapped radian convention and modulo \(2\pi\).
- Trot: FR-HL and FL-HR share phase.
- Pace: FR-HR and FL-HL share phase.
- Bound: front legs share phase and hind legs share phase.
- Pronk: all four legs share phase.
- CPG smoke remains finite.

## 8. Artificial Or Human Uncertainty

- The required local PDF was not present under `$WORKSPACE_ROOT/papers/`, so direct local PDF visual verification is still pending.
- The Fig. 3 timing values in this audit are the user-supplied values.
- Duty factors in `gaits.py` remain educational plotting defaults and are not part of this phase-offset audit.

## 9. Code Modifications

Code was modified:

- Corrected Amble from `[0.5, 0.0, 0.7, 0.2]` to `[0.5, 0.0, 0.3, 0.8]`.
- Normalized all contact-timing provenance to Fig. 3.
- Added explicit Fig. 3 raw timing constants and visual layout mapping.
- Added tests for Fig. 3 values and phase convention.
- Added `scripts/audit_gait_matrices.py`.
