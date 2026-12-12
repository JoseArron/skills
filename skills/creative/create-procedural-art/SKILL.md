---
name: create-procedural-art
description: "Research visual and algorithmic precedents and build editable art through code (SVG, Canvas, shaders, 2D/3D). Use for parameterized runtime visuals."
---

# Create procedural art

Translate researched visual direction into a controllable visual system. Code is the medium; rendered output still undergoes art review.

## 1. Research visual and algorithmic precedents and run the anti-cliché gate

Read the active art contract, target device, stack, and any existing proof renders. Follow explicit runtime constraints (code-only geometry, target renderer, or library requirements).

Before writing generative code, inspect **at least 3 primary precedents** (published generative works, shader studies, computational print or architectural systems, or live code artworks) spanning distinct visual or algorithmic lineages, including **at least 1 outside the brief's obvious category**. For each precedent record creator, work, verified URL or source, observed visual mechanics (`form/proportion`, `edge/surface`, `color/value`, `space/composition`, `light/camera`), and the algorithmic technique producing it.

Name the **3 most predictable procedural defaults** for this brief and exclude them unless explicitly requested.

**Done when:** at least 3 inspected precedents (visual mechanism + algorithmic method) and 3 excluded category defaults are recorded.

## 2. Diverge before locking a system

When the visual or algorithmic direction is open, design or build **at least 3 structurally distinct studies** (using parallel subagents with opposing structural or algorithmic lenses when exploring). Run a **distance check** across every pair: studies must differ on **at least 2 structural axes** among `form/proportion`, `edge/surface`, `color/value`, `space/composition`, `light/camera`, and underlying generative method. Palette or random-seed swaps fail.

Present competing studies at matching scale and view without recommending a single winner during exploration; let the user select or hybridize. When comparing renderers for an already-selected direction, hold source geometry and composition constant so the comparison stays unconfounded.

**Done when:** at least 3 studies pass the 2-axis distance check (or the brief already locks a single direction and renderer).

## 3. Build the parameterized visual grammar

Choose SVG, Canvas, shaders, 2D/3D geometry, or an established library based on behavior and export needs. Keep procedural deliverables genuinely procedural; raster textures belong in image generation only when requested and disclosed.

Expose parameters that map directly to active art decisions across the medium's structural axes (`form/proportion`, `edge/surface`, `color/value`, `space/composition`, `typography/marks`, `light/camera`, `time/dynamics`). Separate geometry, rendering, and behavior only where requested variation benefits.

- Seed randomness whenever reproduction matters; keep defined identity invariants stable across parameter and render changes.
- Verify structural legibility across `form/proportion` and `space/composition` before fine surface or material polish.
- Build irregularity, grain, or precision deliberately according to the contract.

## 4. Prove the hard constraint and review

Build a representative still, animation, or interactive study that tests the hardest requirement. Interactive briefs require live interaction, not static previews alone. Expose focused controls without building an unrequested editor, and preserve approved or unrelated runs.

Inspect the rendered output against [REVIEW.md](REVIEW.md) before declaring readiness. Deliver editable source, the run command or page, key parameters, seed and renderer versions when reproduction depends on them, and requested exports. Link the art contract and label open questions. Use `design-motion` for movement and `build-asset-library` for reusable catalogs when needed.

**Done when:** rendered output passes every applicable check in [REVIEW.md](REVIEW.md) (or uninspected limits are explicitly stated) and reproducible run instructions are verified.
