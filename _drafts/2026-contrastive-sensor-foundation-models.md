---
title: "Sensor foundation models: learning from video and IMU together"
status: DRAFT -- review before publishing (needs employer clearance)
---

> Ideas informed by my industry work; no employer systems, data or results are described.

## Why sensors other than cameras

Inertial measurement units (IMUs), microphones and radio signals are cheap, private and always on, but
labelled data for them is scarce. Video, on the other hand, comes with rich pretrained models. Pairing the
two lets the camera teach the sensor.

## The recipe: contrastive alignment

When a person or device records video and IMU at the same time, each time window gives a natural positive
pair. A CLIP-style objective trains an IMU encoder so that its embedding of a window is close to the video
encoder's embedding of the same window and far from other windows in the batch. Often the video encoder (or
a video-language model) is frozen, so the IMU encoder inherits its semantic space, and with it zero-shot
retrieval and classification via text.

## Practical details that matter

- **Synchronisation.** Small timestamp offsets between streams quietly destroy positives; align carefully
  and consider tolerance to small shifts.
- **Window length.** Short windows capture motion primitives; long windows capture activities. Multi-scale
  training helps.
- **Hard negatives.** Adjacent windows of the same activity are near-duplicates; treat them carefully or the
  loss pushes apart things that should be close.
- **Device variation.** Sensor placement, sampling rate and calibration differ across devices;
  augmentations and normalisation should reflect this.

## What you get

A sensor encoder that can be fine-tuned with few labels, supports text-based queries, and runs on-device
without a camera.

## Open questions

How far does the alignment transfer across body placements and device types? And how should more than two
modalities (video, IMU, audio, RF) be aligned without one dominating?
