---
name: define-art-direction
description: "Turn inspected visual references into an observable art contract and proof test. Use when locking visual rules for a project or fixing style drift."
---

# Define art direction

Translate inspected references and project constraints into observable production rules. Every rule must change a production or review decision.

## 1. Anchor on inspected references and run the anti-cliché gate

Read any existing art contract, owner decisions, rejected studies, and research notes. Follow explicit decisions over rough previews, and verify currency against active production or runtime specs before carrying counts or dimensions forward.

If no grounded reference set exists yet, run `research-visuals` first so rules derive from inspected real-world works rather than generic defaults.

Name the **3 most predictable category defaults** for this brief and state how this direction departs from them (unless the brief explicitly requests a conventional baseline).

When direction is still exploratory, compare **at least 3 structurally distinct candidate directions** differing on **at least 2 structural axes** (dispatching parallel subagents with opposing lenses when exploring). Present their tradeoffs without naming a single winner so the user selects or hybridizes.

**Done when:** every major visual rule traces to a project constraint or a specific inspected reference (creator, work, and observed mechanism), and departures from the 3 category defaults are explicit.

## 2. Write the contract

Select only the structural axes the medium requires: `form/proportion`, `edge/surface`, `color/value`, `space/composition`, `typography/marks`, `light/camera`, and `time/dynamics`. Read [CONTRACT.md](CONTRACT.md) as a **schema-only** field guide; never reuse any placeholder or example term from this skill as a candidate direction.

- State every rule in measurable or observable terms (ratios, edge behavior, value contrast, surface response, reading scale, spacing, light direction). Replace mood adjectives with the physical traits that produce them.
- Separate **constants** (fixed identity across the system) from **variables** (what changes per piece, subject, or state).
- Attribute each reference by the exact trait borrowed and the trait left behind, separating visual treatment from subject matter.
- Specify rules at the final viewing scale and destination medium, separating expressive artwork from functional graphics when their legibility needs differ.
- Preserve cultural specificity accurately using verified primary sources.

**Done when:** two independent producers reading only this contract and its linked references would make the same visual decisions on form, surface, color, and composition.

## 3. Prove the hardest constraint

Build one representative proof in the actual destination medium at intended viewing scale. Test the hardest constraint first (legibility at smallest scale, real renderer output, physical material response, or live movement).

Compare the rendered proof against every contract rule and list all mismatches. Fix either the proof or the rule and record which changed. Mark the contract `candidate` until the user explicitly selects it.

**Done when:** the proof is built and inspected in its real destination medium at target scale, and every mismatch against the contract is resolved or logged.

## 4. Record authority and hand off

Save the contract beside creative artifacts or under `{agentRoot}/creative/`. Record authority (`candidate`, `selected`, or `superseded`) and link this single file from downstream prompts, code, and manifests rather than duplicating rules.

Route downstream execution only to the relevant skill: `write-image-prompts`, `create-procedural-art`, `design-motion`, `design-sound`, or `build-asset-library`.
