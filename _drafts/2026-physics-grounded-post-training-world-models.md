---
title: "Physics-grounded post-training for video world models"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## The failure mode

Video generators and action-conditioned world models produce frames that look right but behave wrong:
objects interpenetrate, float, change size, or teleport. Pixel-space losses barely penalise these errors
because they affect few pixels, yet they are exactly what matters if the model is used to plan or to train a
policy.

## Post-training with physical signals

Instead of retraining from scratch, start from a pretrained video model and post-train it with signals that
measure physical validity:

- **State supervision in simulation.** Where ground-truth state is available, add a head that predicts object
  state from the model's features, and penalise predicted states that violate constraints (penetration,
  unsupported objects, implausible speeds).
- **Probe-based losses.** A frozen probe that reads object state from generated frames lets the constraint
  act on the image itself, not just on an auxiliary head.
- **Reward-based fine-tuning.** Physical checks can be turned into rewards for preference or RL-style
  fine-tuning of the generator.

## Evaluation that cannot be gamed

If the same probe is used for training and evaluation, the model can learn to fool the probe. Score
violations with an independent evaluator trained on held-out data, report its false-alarm rate on real data,
and always report image-quality metrics alongside, because physical validity can be bought at the cost of
sharpness.

## Open questions

How do these ideas transfer from simulation, where state is free, to real video, where it must be estimated?
Which physical properties can be checked from monocular video reliably enough to serve as a training signal?
