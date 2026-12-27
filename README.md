# Autonomous Robot Research

Can domain randomization improve sim-to-real transfer of reinforcement learning navigation in a low-cost two-wheel-drive robot?

## Plan

1. Build a 2D simulation of a differential-drive robot in Python.
2. Train a navigation policy with PPO under fixed conditions.
3. Train a second policy with domain randomization.
4. Test both on a physical robot and compare the results.

## Current status

Early stage (Phase 1: robot model).

- Done: `Robot` class that calculates forward speed and turn rate, and updates heading
- Next: position updates, then obstacles and a target

## How to run

    python test_robot.py
