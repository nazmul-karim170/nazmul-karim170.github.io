---
title: "Verifiable rewards for agentic robots"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## The problem

Language-model agents got much better once their rewards stopped coming from a judge's opinion and started
coming from execution: the code compiles and the tests pass, or the proof checks. Robot agents mostly still
learn from rewards that are hand-shaped, sparse, or scored by another model looking at a video. Those signals
are noisy, easy to exploit, and hard to scale.

## The idea: make the outcome checkable

A reward is *verifiable* when a program, not a person or a model's impression, decides whether the task was
done. For embodied agents this means pairing each task with a checker that reads simulator or sensor state:

- **Goal predicates** over object poses ("the mug is upright and inside the bin", within a tolerance).
- **Constraint checks** that must hold throughout an episode: no collisions above a force threshold, no
  object leaving the workspace, joint limits respected.
- **Execution checks** for the agent's own outputs: a generated plan or program must parse, every tool call
  must be valid, and every intermediate step must leave the world in a consistent state.

The reward can then be a small composition of these checks: success, minus constraint violations, minus a
small cost for invalid actions. That is easy to audit and hard to game.

## Why it matters

- **Less reward hacking.** A checker that reads the true state cannot be fooled by an output that only looks
  right.
- **Cheap scale.** New tasks are new predicates, not new labelling campaigns.
- **Fit with RL post-training.** Group-relative policy optimisation and similar methods need many cheap,
  reliable scalar rewards; execution-based checks provide exactly that.

## Pitfalls

- **Checker coverage.** If the predicate is incomplete, the policy will find the gap. Treat checkers as code:
  test them, version them, and add adversarial cases.
- **Sim-to-real.** A predicate over simulator state has no direct analogue on a real robot; you need
  perception that estimates the same quantities, with known error bars.
- **Sparse success.** Long-horizon tasks rarely succeed early; decompose them into verifiable sub-goals
  rather than adding learned shaping terms.

## Open questions

How should verifiable outcome rewards be combined with preference signals for things a predicate cannot
capture, such as smoothness or how natural a motion looks? And how do we verify tasks whose success
conditions are themselves stated in natural language?
