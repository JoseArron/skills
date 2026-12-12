---
name: brief-and-storyboard
description: "Assemble a team-ready design brief and sequential reference storyboard with verified real-world screenshots, glossary, and scope boundaries."
---

# Brief and storyboard

Turn research and design decisions into one scannable team document that aligns collaborators before a meeting or build. Pair plain-English rules with a sequential storyboard anchored in verified screenshots from familiar products, apps, or works so readers visualize every step immediately.

## 1. Frame status and scope

Start the document with a short status banner (`Draft` or `Agreed`, date, linked issue or ticket, and who needs to review). State the exact question the document settles in two sentences.

If the brief rests on unverified facts or visual references, run `research` or `research-visuals` first.

## 2. Build the core specification

Use tight scannable structure:

- **Overview table:** one row per move, flow step, or state showing where it happens, constraints/limits, visible cues, and resulting state.
- **Rules and edge cases:** short bullets in active voice, grouped by step or mechanic.
- **What users see and hear:** concrete UI, visual, and feedback cues (state markers, layout behavior, error/empty states, audio when relevant).

## 3. Add a sequential reference storyboard

Walk through the experience in chronological order as numbered scenes (`Scene 1`, `1.1`, `1.2`, ...):

- Write a one-sentence description of what happens at that beat.
- Embed or link a **verified primary reference image** (an inspected screenshot or official UI/press-kit frame from a familiar product, app, or game) matched to that exact beat. Never describe an image you did not inspect; mark any missing frame explicitly.
- Add a one-line **Design note** stating the exact visual or interaction mechanic borrowed from the reference.
- Cite **Source** (work title, creator/publisher, and verified URL).

## 4. Close with terminology and boundaries

End every brief with three short sections:

- **Glossary terms:** use the glossary format from `domain-modeling`.
- **Why it is built this way:** 2 to 4 bullets capturing the core tradeoffs that shaped the design.
- **Not decided here:** explicit out-of-scope or deferred decisions with links to the tickets that own them.

## 5. Polish

Run a fresh-eyes editing pass with `plain-english` and `deslop-written`. If the user wants to polish it elsewhere, export the draft and record its file path.

**Done when:** every scene step cites an inspected primary reference (or explicitly flags a missing frame), glossary terms follow the `domain-modeling` format, scope boundaries are listed, and the prose passes `plain-english` and `deslop-written` or the export path is recorded.
