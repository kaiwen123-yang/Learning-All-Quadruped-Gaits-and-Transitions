# P6.1 Trainer Backend Dependency Gate

## 2026-05-31 status

- `rsl_rl`: missing
- `rl_games`: missing
- `skrl`: missing
- narrow dependency repair performed: false
- packaging conflict: present
- psutil conflict: present

Local Isaac Lab metadata identifies `rsl-rl-lib==3.1.2`, `rl-games` from the
Isaac Sim GitHub branch, and `skrl>=1.4.3` as trainer dependencies. P6.1 did not
install them because official training is not eligible while dependency and
bootstrap gates are blocked.
