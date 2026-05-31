# p5 cpg policy interface

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

P5 was not implemented because the P4 empty-scene gate did not pass.

Design retained for the next gated run:

- Preserve AllGaits `LEG_ORDER=(FR, FL, HR, HL)`.
- Map Go2 legs as `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Keep action `a=[mu, omega] in R^8` with four `mu` and four `omega` values.
- Reuse `src/allgaits/gaits.py`, `cpg.py`, and `pattern_formation.py`.
- Leave Isaac Lab env base class, articulation binding, sensors, task registration, and trainer flags as TODO until gates pass.
- Tests for any future skeleton must remain pure Python and must not require Isaac Lab, assets, or trainer dependencies.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
# 2026-05-31 P5/P6 update

- Policy action interface preserved as `a=[mu, omega] in R^8`.
- The adapter validates shape `(8,)`, splits `mu=a[0:4]`, `omega=a[4:8]`, and treats `omega` as Hz before converting to rad/s for the current CPG oscillator.
- No policy network, trainer, or Isaac Lab action term is included in P5.
