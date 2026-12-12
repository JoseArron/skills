---
name: pr-review
description: "Review a pull request and draft copy-paste GitHub comments."
---

# Deep PR Review

Review one or more pull requests from first principles and hand back two outputs: a concise technical audit, and ready-to-paste GitHub comments (top-level plus exact-line inline notes) in the reviewer's own voice.

## 1. Pull full PR context

Gather every surface of the PR before judging code:

- Fetch the PR branch, base branch (`dev` or `main`), commits, diff, PR body (linked issues, `CONCERNS`, checklists, diagrams, "How to test"), and existing review threads.
- Inspect sibling open PRs and recent base-branch merges for **cross-PR drift** (conflicting types, stand-in schemas superseded by merged code, duplicated helpers).
- Fetch the user's own past PR comments in this repo. They set the language, register, and length of the comments drafted in step 5.

Done when the PR head diff, PR body, existing comments, sibling PR context, and the user's past comments are all in hand.

## 2. Run the review lenses

Invoke the installed skills as single sources of truth:

- **`/code-review`**: Standards and Spec against the base branch. Keep both axes separate in the report.
- **`/audit-implementation`**: label-truth (UI labels, diagrams, and "How to test" steps match actual behavior), stack-native idioms (framework-native constructs vs hand-built ones), and misused tools.
- **`/prune-cruft`**: unused fields, single-caller helpers on base classes, duplicated plumbing, and oversized debug or logging code.
- **`/concrete-naming`**: names and comments against the repo glossary.
- **`/ux-review`**: whenever the PR touches UI, user-facing copy, mobile layout, or authored content.

Done when every applicable lens has been run against the actual PR diff, not only the summary.

## 3. Challenge entity ownership, patterns, and authored data

Dig past surface style into four high-leverage checks:

- **Entity and action test:** For every new manager, registry, state container, base class, or clunky map (`_x_by_y_id`), name (a) which domain entity actually owns each field and method, (b) what the concrete action is, and (c) whether it splits one concept or bundles two unrelated jobs. Compare against established sibling modules in the same repo.
- **PR body truth check:** Compare diagrams, `CONCERNS`, acceptance checklists, and "How to test" steps line by line against the code. Answer every open concern the author explicitly raised.
- **Quantitative data audit:** When a PR adds large data files (JSON, CSV, fixtures, engine resource files), run a quick scratch script to measure distributions, duplicates, tells, schema alignment, and formatting instead of eyeballing.
- **Primary-source verification:** When a pattern looks unreadable, over-abstracted, or questionable for the language, verify against official docs or run `/research` on real open-source repos before recommending an alternative.

Done when every bug, leak, ownership mismatch, and data claim is backed by a verified line number, script output, or primary-source doc, and anything untested (headless run, physical device) is stated plainly.

## 4. Offer concrete options for architectural calls

When a finding asks for structural change rather than a one-line fix, lay out 2 to 3 concrete options with honest tradeoffs (clean idiomatic shape vs minimal bug-fix path to unblock the sprint) so the reviewer chooses the bar.

## 5. Deliver the audit and copy-paste comments

1. Write the technical audit first: `## Standards` and `## Spec` kept separate with one-line summaries, followed by concise sections for Prune Cruft, Audit Implementation, Entity Ownership / Options, and PR Body / Diagrams.
2. Run **`/plain-english`** and **`/deslop-written`** over the audit prose.
3. Draft the copy-paste GitHub comments in the language and register of the user's past PR comments from step 1:
   - One top-level review comment. Open with one short line on what works, answer the author's concerns directly, put blockers before optional nits, and end with a short check-in when a design call is open.
   - Exact-line inline comments (`path` + verified line numbers on the PR head), 1 to 3 short lines each, ready to paste one by one.
   - Give each finding its *why* in one plain clause: what breaks, leaks, or confuses users or teammates later.
   - Label non-blockers as optional. Use numbered bold headings when the top-level comment has 2 or more distinct issues.
   - Keep identifiers, paths, types, and UI labels in backticks. Use hyphens or periods, not em dashes. Skip corporate filler.

Done when every finding maps to a verified `file:line`, every author concern has a direct reply, and both the audit and copy-paste comments are ready without editing.
