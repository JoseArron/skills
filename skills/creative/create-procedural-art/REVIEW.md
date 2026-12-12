# Procedural visual review

Inspect the rendered result directly, not only source code or a clean build.

- **Legibility at scale:** do `form/proportion` and `space/composition` read clearly at target viewing size without labels or zoom?
- **Contract fidelity:** do `edge/surface`, `color/value`, `typography/marks`, and `light/camera` match the linked art contract?
- **Parameter isolation:** does each exposed parameter change its named property cleanly without breaking unrelated identity constants?
- **State and interaction extremes:** inspect boundary parameter values, state transitions, spatial layers, `time/dynamics`, and camera framing relevant to the brief.
- **Export integrity:** check dimensions, aspect ratio, background or alpha edges, crop, orientation, and deterministic seed reproduction.
- **Runtime health:** exercise real interactions and check console errors; measure frame time or performance when required and label estimates separately from measurements.

Use multi-state grids for variation checks, multiple viewpoints for 3D geometry, and neutral lighting when inspecting material response. Inspect outputs inside their real destination context in addition to any isolated study page.

If direct visual or runtime inspection is unavailable, state exactly what remains unchecked. A passing build proves executability, not visual fidelity.
