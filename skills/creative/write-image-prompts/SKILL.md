---
name: write-image-prompts
description: "Write image-generator prompts and edit briefs from an art contract and references. Use for single visuals, series, or prompt packs; not generation."
---

# Write image prompts

Translate an art contract and inspected references into paste-ready prompts or edit briefs that hold visual identity steady while varying the requested subject, scene, or state.

## 1. Read the visual authority and inspect references

Read the selected art contract, approved anchors, and intended destination use. If direction is supplied inline in the request, work from it directly; if visual direction is still unresolved, label prompts as `candidate` or hand off to `define-art-direction` when defining direction is part of the task.

Inspect every supplied reference directly before describing or editing it. Separate **style**, **identity**, and **composition** references, and state each reference's role explicitly when the target generator supports role controls.

## 2. Construct self-contained prompts

Keep stable identity rules together and separate per-asset variables. Read [PROMPT-PACK.md](PROMPT-PACK.md) as a **schema-only** structure for series and edit briefs; never reuse any placeholder or example term from this skill as a candidate direction.

Describe only the active structural axes that govern the output: `form/proportion`, `edge/surface`, `color/value`, `space/composition`, `light/camera`, and `typography/marks`, plus subject, action, background or transparency, viewing scale, and output format. Lead with observable physical traits rather than vague quality slogans.

- For recurring subjects across a series, hold contract constants steady while varying only the requested attribute.
- Make every series prompt self-contained enough to paste directly; rely on prior prompt context only when the generator explicitly receives the prior prompt or reference asset.
- For graphic or layout deliverables, specify framing margins, transparency or substrate, cropping, visual weight, and whether precise lettering belongs in editable layout code rather than raster generation.
- For an edit brief, state the target image, exact change requested, and exact features to hold unchanged through the tool's supported reference input.
- Include negative constraints only for concrete, likely failure modes specific to the brief.

Default to portable natural-language prompts when no generator is named. Adapt syntax, aspect ratios, reference flags, or negative fields only to verified capabilities of the specified tool.

## 3. Deliver or generate within scope

Return prompts only when asked for prompts. When actual raster images are requested, load the harness's available image-generation skill. For vector or code-native deliverables, hand off to `create-procedural-art`.

When images are generated, inspect every output against the art contract and anchors. Log visible drift and edit the smallest relevant prompt block; label uninspected outputs clearly as unverified. Keep prompt-to-output mappings and review states intact so `build-asset-library` can catalog them.

**Done when:** every prompt is self-contained, traces to the active contract or inspected references, respects prompt-only vs generation scope, and logs exact edits for any inspected drift.
