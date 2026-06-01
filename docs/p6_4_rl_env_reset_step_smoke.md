# P6.4 AllGaits-Go2 RL Env Reset/Step Smoke

Status: `done`.

The reset/step smoke ran `AllGaits-Go2-RL-Smoke-v0` through a parent/child wrapper with CPU simulation and a fixed trot action:

`[1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]`

Result: `allgaits_go2_rl_env_step_passed_controlled_termination`.

Observed checks:

- asset spawn: passed
- reset: passed
- action validation: passed
- q_cmd validation: passed
- joint order validation: passed
- command applied: passed
- steps completed: `20`
- observation finite: true
- reward finite: true
- termination checked: true
- close returned: false
- parent controlled termination: true

The Isaac telemetry helper remained after the runtime smoke and was cleaned by targeted PID termination. No training or simulation process remained alive afterward.

This was not training. It used no optimizer, no policy network, no PPO loop, and no performance metric.
# P6.4.1 Addendum

P6.4.1 adds separate trainer-compatible reset/step smoke wrappers. They were not run in this round because WSL command execution was unavailable. The P6.4 runtime result remains the last completed AllGaits-Go2 reset/step smoke.
