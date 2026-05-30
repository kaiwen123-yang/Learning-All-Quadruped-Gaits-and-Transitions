# Leg Order And Phase Convention

## LEG_ORDER

The code uses:

```python
LEG_ORDER = [FR, FL, HR, HL]
```

In code this is:

```python
LEGS = ("FR", "FL", "HR", "HL")
```

## Timing Unit

Fig. 3 contact timings are normalized single gait cycle percentages represented as cycle fractions in \([0,1)\). For example, `0.5` means half a gait cycle.

## Phase Offset Units

- Phase offsets \(p_i\): cycle units.
- Phase bias \(\phi_{ij}\): radians.

The conversion is:

$$
\phi_{ij}=2\pi(p_j-p_i)
$$

## Eq. 2 Consistency

The code's CPG coupling term is:

$$
\sum_j r_j w_{ij}\sin(\theta_j-\theta_i-\phi_{ij})
$$

When the target relative phase is reached:

$$
\theta_j-\theta_i=2\pi(p_j-p_i)=\phi_{ij},
$$

so every sine argument is zero and the coupling term does not perturb the target gait. A small advance in \(\theta_i\) creates a negative correction on leg \(i\), so the sign is locally stabilizing.

## Diagonal

For all gaits:

$$
\phi_{ii}=2\pi(p_i-p_i)=0.
$$

## Antisymmetry

The unwrapped code matrix satisfies:

$$
\phi_{ij}=-\phi_{ji}.
$$

Modulo \(2\pi\), entries such as \(\pi\) and \(-\pi\) are equivalent. The audit script reports modulo antisymmetry after wrapping \(\Phi+\Phi^T\) to \([-\pi,\pi]\).

## JSON Export Fields

`$WORKSPACE_ROOT/results/gait_phase_matrices.json` contains:

- `leg_order`: the code order `[FR, FL, HR, HL]`.
- `figure3_visual_layout`: the assumed visual mapping `[[FR, FL], [HR, HL]]`.
- `phase_bias_formula`: the formula used to generate \(\Phi\).
- `gaits`: per-gait payload.
- `figure3_raw_2x2`: raw Fig. 3 visual timing table.
- `phase_offsets`: mapped phase vector by leg name.
- `contact_windows`: educational plotting contact windows using the current duty factor.
- `phase_bias_matrix`: \(\Phi\) in radians.
- `source`: provenance note.
