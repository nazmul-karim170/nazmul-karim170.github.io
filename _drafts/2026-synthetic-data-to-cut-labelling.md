---
title: "Synthetic data to cut labelling cost"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## Why

Labelling is slow and expensive, and the rare cases you most need are the hardest to collect. Generative
models and simulators can now produce realistic data with labels for free, but naive synthetic data often
helps less than expected.

## A pipeline that works

1. **Start from the failure list.** Generate data for the cases the current model gets wrong, not uniformly.
2. **Control, then randomise.** Use simulators or conditional generators to control the label-relevant
   factors (pose, class, layout) and randomise the nuisance factors (lighting, texture, background, sensor
   noise).
3. **Labels by construction.** Keep the generator's parameters as labels: boxes, masks, depth and poses come
   for free and are exact.
4. **Filter.** Use a strong model or consistency checks to drop generations that do not match their intended
   label; bad synthetic labels are worse than none.
5. **Mix and measure.** Mix synthetic with a small amount of real data and always evaluate on real held-out
   data only.

## Common pitfalls

- **Domain gap.** Models learn generator artefacts. Style randomisation, domain adaptation, and a small real
  fine-tuning set help.
- **Mode collapse.** Generators repeat themselves; measure diversity, not just realism.
- **Leakage.** If the generator was trained on data overlapping your test set, evaluation is optimistic.

## Connection to label-noise research

Synthetic labels are a form of noisy supervision. Techniques from learning with noisy labels (sample
selection, per-class balanced selection, semi-supervised training on the rejected samples) apply directly.

## Open questions

When is it cheaper to label real data than to engineer a synthetic pipeline? And how can we predict, before
training, whether a synthetic set will help?
