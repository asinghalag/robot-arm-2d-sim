# Planar Robot Arm | Forward & Inverse Kinematics

A numerical and geometric model of a two-link planar manipulator, implemented in Python without external dependencies. The interactive console explores how joint angles determine an end-effector position and how a Cartesian target maps back to joint configurations.

## Kinematic model

Both links have length 1 in the current implementation. Joint angles are relative to the preceding link.

```mermaid
flowchart LR
    A["Joint angles θ₁, θ₂"] --> B["Forward kinematics"]
    B --> C["Elbow and tip coordinates"]
    D["Target x, y"] --> E["Inverse kinematics"]
    E --> F["Elbow-up / elbow-down"]
    F --> B
```

The forward equations are:

- x = L₁ cos θ₁ + L₂ cos(θ₁ + θ₂)
- y = L₁ sin θ₁ + L₂ sin(θ₁ + θ₂)

Inverse kinematics uses the law of cosines to compute the two possible elbow configurations. Targets outside the reachable workspace are rejected. Forward kinematics evaluates each returned solution for comparison with the requested target.

## Run locally

Requires Python 3.10 or later. From the repository root:

```bash
python src/arm_sim.py
```

| Command | Purpose |
| --- | --- |
| `fk 0 90` | Compute the elbow and end-effector positions |
| `ik 1 1` | Find both inverse solutions |
| `ik 1 1 up` | Select the elbow-up branch |
| `ik 3 0` | Inspect unreachable-target handling |
| `help` | Show commands |
| `q` | Exit |

For `fk 0 90`, the expected elbow and tip are (1, 0) and (1, 1). For `ik 1 1`, the two nominal joint configurations are (0°, 90°) and (90°, −90°).

## Implementation

[`src/arm_sim.py`](src/arm_sim.py) contains the solver, radian/degree conversion and interactive interface.

The current model is kinematic and assumes unrestricted joints; it does not model dynamics, singularity analysis, obstacles or continuous trajectories. At workspace boundaries, the solver can return coincident branches. Future work includes numerical IK, joint limits, visualization and trajectory planning.

## Verification

A local smoke check confirmed the forward solution at `(0°, 90°)`, both inverse branches for `(1, 1)`, and rejection of `(3, 0)` as unreachable. Both returned inverse solutions were evaluated with forward kinematics.

[Engineering portfolio](https://asinghalag.github.io/)
