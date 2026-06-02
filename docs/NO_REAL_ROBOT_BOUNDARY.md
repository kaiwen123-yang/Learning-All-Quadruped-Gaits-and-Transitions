# No Real Robot Boundary

This workspace is not safe for real robot deployment.

Reasons:

- No real robot safety plan exists.
- No hardware-in-the-loop validation exists.
- No actuator, torque, contact, thermal, emergency-stop, or operator-safety validation exists.
- Runtime smokes use Isaac Lab process isolation and bounded CPU simulation only.
- The current policy path remains simulation-only.

Forbidden:

- Real Go2 deployment.
- Real robot control.
- Real robot safety claims.
- Sim-to-real claims.
