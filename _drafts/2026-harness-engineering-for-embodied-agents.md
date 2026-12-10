---
title: "Harness engineering for embodied agents"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## What a harness is

An agent is a model plus a harness. The harness is everything around the model: the tools it can call, how
observations are formatted, how errors are reported back, what state is kept between steps, and when the
episode stops. For software agents the harness often matters as much as the model. For embodied agents it
matters even more, because actions have physical consequences and observations are high-dimensional.

## Design principles

1. **Small, typed tools.** Expose actions as narrow functions with typed arguments and units ("move end
   effector to pose P in frame F"), not free text. Validate arguments before execution and return precise
   errors.
2. **Observations as structured state plus pixels.** Give the model a compact symbolic summary (objects,
   poses, contacts, gripper state) alongside images, so it does not have to recover geometry from pixels
   every step.
3. **Errors are observations.** A failed grasp, an unreachable pose or a planner timeout should come back as
   a structured message the agent can reason about and recover from.
4. **Deterministic replay.** Log every tool call and observation so episodes can be replayed exactly. This
   is what makes debugging, evaluation and RL on the harness possible.
5. **Safety outside the model.** Workspace limits, force limits and emergency stops belong in the harness,
   enforced regardless of what the model proposes.
6. **Multi-agent roles.** A planner, an executor and a checker can be separate agents sharing one harness;
   the checker's verdict doubles as a reward signal.

## Standard interfaces

Protocols such as the Model Context Protocol make it possible to expose simulators, planners and perception
modules as tools to any capable model. That separates "which model" from "which robot", and lets the same
evaluation harness be reused across both.

## The harness is also the RL environment

If tools are typed, errors are structured and outcomes are checkable, the harness is already an RL
environment: reset, step through tool calls, compute a verifiable reward. Building the harness carefully up
front pays off twice.

## Open questions

What is the right granularity of tools for manipulation: skills, poses or joint commands? And how much of the
world state should be given to the model versus inferred from perception?
