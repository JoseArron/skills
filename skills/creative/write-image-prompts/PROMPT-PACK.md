# Prompt pack schema (schema-only)

**Schema-only reference.** Every `<placeholder>` below is an empty structural slot, not a style suggestion. Never reuse any placeholder or example term from this file as a candidate direction. Adapt length to the target generator and task.

## Shared identity block

- **Authority:** `<link-to-art-contract>`
- **References passed to generator:** `<file-or-anchor-id> (role: style | identity | composition)`
- **Constants:** `<form-proportion-rule>; <edge-surface-rule>; <color-value-rule>; <light-camera-rule>; <typography-marks-rule>`

## Per-asset request

- **Asset ID:** `<asset-id>`
- **Purpose and subject:** `<depicted-subject>; <destination-use-and-scale>`
- **Variable attribute:** `<attribute-changing-from-baseline>`
- **Space / composition:** `<view-angle>; <framing-and-margins>; <crop>; <focal-placement>`
- **Output:** `<dimensions-or-aspect>; <background-or-alpha>; <delivery-format>`
- **Failure guards:** `<concrete-failure-mode-to-prevent>`

Assemble the shared identity block and per-asset request into one self-contained paste-ready prompt. Store `<asset-id>`, `<prompt>`, `<references-passed>`, `<output-path>`, and `<review-status>` together when tracking a batch.

## Edit brief

- **Target image:** `<source-asset-path>`
- **Requested change:** `<exact-delta>`
- **Hold constant:** `<identity-style-composition-features-to-preserve>`
- **Output changes:** `<dimension-or-alpha-change-or-none>`

## Iteration note

Record `<observed-drift>` alongside `<prompt-change-made>`. Promote an output to an anchor only after explicit user selection; keep unselected renders labeled as studies.
