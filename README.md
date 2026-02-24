# 2D Robot Arm Simulator (Forward + Inverse Kinematics)

Beginner-friendly, offline-friendly robotics project in pure Python (standard library only).
Simulates a 2-link planar robot arm and supports:

- **FK (Forward Kinematics):** joint angles → tip position
- **IK (Inverse Kinematics):** target (x, y) → possible joint angles (elbow-up / elbow-down)

## Features

- Interactive CLI with two modes:
  - `fk <theta1_deg> <theta2_deg>`
  - `ik <x> <y> [up|down]`
- IK returns 0/1/2 solutions depending on reachability
- IK solutions are verified by running FK and printing the resulting tip position

## Run

```bash
python src/arm_sim.py
```
