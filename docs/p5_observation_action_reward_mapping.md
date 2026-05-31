# p5 observation action reward mapping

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

- Action: `a=[mu, omega] in R^8`, ordered `[FR, FL, HR, HL]`.
- `mu` range: `[1, 2]`.
- `omega` range: `[0, 8]` Hz.
- Observation spec: metadata only, with dry-run CPG fields implemented.
- Reward spec: metadata only; no paper reward implementation or performance claim.
