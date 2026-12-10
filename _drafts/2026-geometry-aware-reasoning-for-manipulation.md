---
title: "Geometry-aware reasoning for manipulation"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## The gap

Vision-language models describe scenes well but reason poorly about exact geometry: distances, clearances,
whether a part fits through an opening, how a grasp constrains rotation. Manipulation depends on exactly
these questions.

## Representations that carry geometry

- **Point clouds and meshes** give surface geometry; encoders such as point transformers turn them into
  tokens a language model can attend to.
- **Parametric and boundary representations** (primitives, sketches, extrusions, faces and edges) carry exact
  dimensions and topology, which is what tolerances and fits depend on.
- **Programmatic geometry**, where shapes are written as code, lets a model edit a shape by editing a program,
  and lets a checker verify the result by executing it.

## Reasoning patterns

1. **Ground, then reason.** First extract explicit quantities (poses, dimensions, contact normals), then
   reason symbolically over them, rather than asking the model to eyeball geometry from pixels.
2. **Verify by execution.** Proposed grasps, placements and assemblies can be checked by a geometry kernel or
   simulator (collision checks, reachability, stability), and the result fed back to the model.
3. **Multi-view consistency.** Answers should agree across views; disagreement is a cheap signal of
   hallucinated geometry.

## Training signal

Geometry gives unusually clean supervision: dimensions, collisions and fits can all be computed. That makes
supervised fine-tuning on synthetic geometry questions, followed by RL with execution-checked rewards, a
natural recipe.

## Open questions

Which geometric representation should a generalist robot model use internally? And how do we keep exact
reasoning when perception gives noisy, partial geometry?
