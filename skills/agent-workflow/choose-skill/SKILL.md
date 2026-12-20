---
name: choose-skill
description: "Choose a skill or sequence of skills for the work you want to do."
---

# Choose a skill

Recommend the smallest skill or flow that reaches the user's outcome. Read a skill's `SKILL.md` before stating what it does or recommending that a step be skipped. Give the recommended starting point and why; show alternatives only when the choice matters.

Routing does not require every skill in a flow. A scoped task can start in the middle. Suggest explicit-only skills for the user to invoke; do not automatically start their workflows. When the user already authorizes work governed by a model-invoked skill, load it through the Skill tool when available or read its `SKILL.md`, then continue that work.

## Planning and implementation

| Outcome | Start here | Continue when needed |
| --- | --- | --- |
| Understand who the product serves and the evidence behind that belief | `understand-the-user` | `grilling` to settle the plan |
| Stress-test a plan and retain domain decisions | `grilling` (or `grill-with-docs`) | `domain-modeling` maintains the configured `GLOSSARY.md` and ADRs |
| Gather facts before making a decision | `research` | Feed cited findings into the relevant plan or creative brief |
| Build a team-ready meeting brief with a reference storyboard | `brief-and-storyboard` | `plain-english` + `deslop-written` before sharing |
| Explore an effort with unresolved dependent decisions | `wayfinder` | `to-spec` once the route is clear |
| Answer a design question with a throwaway artifact | `prototype` | Feed its observed behavior into the plan |
| Turn an agreed plan into tracked work | `to-spec`, then `to-tickets` | One self-contained ticket per file or issue, with blocking relationships |
| Build a single ticket (with its spec) or small scoped change | `implement` | `verify-and-record`, focused reviews, then `code-review` |
| Build a complete ticketed spec with parallel workers | `implement-spec` | One integration branch, `verify-and-record`, and final `code-review` |
| Produce a post-code mental-model diff and recorded web/mobile walkthroughs | `verify-and-record` | Human audit on laptop or phone before final manual tap-through |
| Implement behavior test-first | `tdd` | Red, green, refactor at the agreed seam |
| Diagnose a broken, failing, or slow behavior | `diagnosing-bugs` | Reproduce, isolate, fix, and verify |
| Process raw incoming requests | `triage` | Send agent-ready work to implementation |

Read the `## Agent skills` configuration for `{agentRoot}` and tracker conventions. Use `setup-skills` when configuration is needed; do not require setup for an unrelated standalone task. Locally tracked work uses the configured root rather than an assumed scratch directory. Use `setup-ts-deep-modules` to enforce TypeScript module boundaries with `dependency-cruiser`.

## Creative work

Load only the skill whose deliverable the user needs. Start with `research-visuals` before locking an aesthetic so directions anchor on inspected primary references rather than generic defaults.

| Outcome | Skill |
| --- | --- |
| Wide primary visual research and divergent territories | `research-visuals` |
| Observable visual identity or art direction contract | `define-art-direction` |
| Copyable prompts and reference instructions for image generation | `write-image-prompts` |
| Executable procedural 2D or 3D graphics | `create-procedural-art` |
| Motion rules, timing, or animation implementation | `design-motion` |
| Sound cue design or an audio-generation brief | `design-sound` |
| Consistent reusable assets with a browsable catalog | `build-asset-library` |
| Researched naming territories and wordplay candidates | `brainstorm-names` |
| Music and reference research translated into a trailer plan | `plan-trailer` |

Use the harness's available image-generation skill or tool for producing or editing bitmap assets; `write-image-prompts` prepares prompts. Use `create-procedural-art` when editable code is the deliverable. Native artifact tools handle slide decks, documents, PDFs, and spreadsheets.

## Design, review, and closeout

- `ux-flows` designs or implements a user flow; `make-it-obvious` simplifies a confusing screen; `ux-review` reports usability findings on a built flow.
- `codebase-design` defines a module's interface and seam; `improve-codebase-architecture` surveys candidates for deeper modules. `domain-modeling` handles terminology and architectural decisions.
- `prune-cruft` removes complexity that does not earn its keep; `audit-implementation` checks feature behavior, query shape, stack fit, and tool use; `audit-security` checks trust boundaries. `code-review` evaluates a diff against Standards and Spec; `pr-review` runs the full human-reviewer PR pass.
- `pr` writes a concise reviewable PR description. `retro` reviews the session and proposes environment improvements.
- `handoff` packages sources and decisions when work travels to another agent, workspace, or colleague.
- `to-questionnaire` gathers answers from another person; `wizard` packages setup steps only the human can perform. `teach` supports continued learning, `wait-what` re-explains a confusing message, and `zoom-out` maps surrounding context.
- `declutter-device` frees up and organizes storage on a computer, phone, or external drive.
- `plain-english`, `deslop-written`, and `concrete-naming` govern prose and naming. `writing-for-agents` governs agent documents. `find-skills` discovers missing capabilities; `resync-upstream-skills` maintains derived skills.

## Handing work to another model

Model strengths change over time. When the user starts wide research, human-facing writing, visual judgment, or a second-opinion review from this router, offer once: run it here, or hand a self-contained prompt with exact file paths to another agent or model the user prefers. Skip the offer when the user already said to run here.
