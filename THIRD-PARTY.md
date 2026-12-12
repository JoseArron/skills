# Third-party content

This repo is MIT licensed (see [LICENSE](LICENSE)). The skills below are copied or
adapted from [mattpocock/skills](https://github.com/mattpocock/skills), also MIT
licensed:

> MIT License: Copyright (c) 2026 Matt Pocock

## Copied or adapted from mattpocock/skills v1.3.2 (`d1478fc`)

Synced from the recorded v1.3.1 baseline (`24fe0ef`) to v1.3.2 (`d1478fc`), plus selected safe cherry-picks from upstream `main` (`5bcbaba`: `tdd` mock-drift `#1580`, `handoff` timestamp and staleness warning `#1554`, `grilling` wait-for-facts `#1553`/`#1574`, `prototype` trimmed summaries `#1545`, `wizard/template.sh` `tput dim` fallback `#1540`, `teach` orphaned `GLOSSARY-FORMAT.md` removal `#1565`, `setup-skills` GitHub sub-issues frontier query `#1508`, `code-review` optional working-tree WIP mode `#1532`, and `setup-ts-deep-modules`).

- `skills/project-setup/setup-ts-deep-modules/` ← `skills/in-progress/setup-ts-deep-modules/` (`5bcbaba`): adopted with multi-harness skill loading.
- `skills/agent-workflow/chief-of-staff/` ← `skills/in-progress/chief-of-staff/` (`5bcbaba`): the wiki defaults to the configured agent root; examples name no person or repo.
- `skills/productivity/writing-fragments/` ← `skills/in-progress/writing-fragments/` (`5bcbaba`): description adds a trigger.
- `skills/productivity/writing-shape/` ← `skills/in-progress/writing-shape/` (`5bcbaba`): description adds a trigger.
- `skills/requirements-and-planning/domain-modeling/` ← `skills/engineering/domain-modeling/`
- `skills/requirements-and-planning/grill-me/` ← `skills/productivity/grill-me/`
- `skills/requirements-and-planning/grill-with-docs/` ← `skills/engineering/grill-with-docs/`: adapted to allow model invocation; its domain-modeling branch is also folded into `grilling`.
- `skills/requirements-and-planning/grilling/` ← `skills/productivity/grilling/`
- `skills/requirements-and-planning/prototype/` ← `skills/engineering/prototype/`
- `skills/requirements-and-planning/research/` ← `skills/engineering/research/`: adapted to save notes under the configured agent root.
- `skills/requirements-and-planning/to-questionnaire/` ← `skills/productivity/to-questionnaire/`: adapted to save questionnaires under the configured agent root.
- `skills/requirements-and-planning/to-spec/` ← `skills/engineering/to-spec/`
- `skills/requirements-and-planning/to-tickets/` ← `skills/engineering/to-tickets/`
- `skills/requirements-and-planning/triage/` ← `skills/engineering/triage/`
- `skills/requirements-and-planning/wayfinder/` ← `skills/engineering/wayfinder/`: adapted to default to local Markdown maps under the configured agent root, and to allow model invocation.
- `skills/agent-workflow/handoff/` ← `skills/productivity/handoff/`: adapted to allow model invocation.
- `skills/agent-workflow/retro/` ← `skills/engineering/retro/`: evidence-backed recommendations, scoped edits, optional reports under the configured agent root.
- `skills/agent-workflow/choose-skill/` ← `skills/engineering/ask-matt/`: deliberate de-personalized rename; routes local engineering, UX, security, creative, and artifact capabilities.
- `skills/productivity/teach/` ← `skills/productivity/teach/`
- `skills/productivity/wait-what/` ← `skills/productivity/wait-what/`: resolves `GLOSSARY.md` and `GLOSSARY-MAP.md` through the configured agent root.
- `skills/working-with-skills/writing-for-agents/` ← `skills/productivity/writing-for-agents/`: follows the upstream rename from `writing-great-skills`; invocation guidance accounts for Codex metadata and available skill-loading mechanisms.
- `skills/build-and-debug/codebase-design/` ← `skills/engineering/codebase-design/`
- `skills/build-and-debug/diagnosing-bugs/` ← `skills/engineering/diagnosing-bugs/`: local addition: `diff` against a pristine copy to prove a forced mutation landed.
- `skills/build-and-debug/implement/` ← `skills/engineering/implement/`: preserves focused `prune-cruft` and `audit-implementation` gates before `code-review`.
- `skills/build-and-debug/implement-spec/` ← `skills/engineering/implement-spec/`: uses local tracker/root conventions, bounded internal subagents, separate worktrees, serialized integration, preserved dirty work, agreed test seams, focused reviews, and evidence-backed completion.
- `skills/review-and-refactor/code-review/` ← `skills/engineering/code-review/`
- `skills/review-and-refactor/improve-codebase-architecture/` ← `skills/engineering/improve-codebase-architecture/`
- `skills/build-and-debug/tdd/` ← `skills/engineering/tdd/`
- `skills/build-and-debug/wizard/` ← `skills/engineering/wizard/`: saves one-run wizards under the configured agent root and documents Git Bash/WSL use on Windows.
- `skills/git-workflow/git-guardrails-claude-code/` ← `skills/misc/git-guardrails-claude-code/`
- `skills/git-workflow/pr/` ← `skills/engineering/pr/`: concrete problem and behavior first; optional useful visuals; observed validation and proportionate rollback risk.
- `skills/project-setup/setup-pre-commit/` ← `skills/misc/setup-pre-commit/`

## Local adaptations

- `skills/project-setup/setup-skills/` ← `skills/engineering/setup-matt-pocock-skills/`: renamed and
  de-personalized; preserves the configurable agent root and user-doc setup. Supporting
  reference docs (`domain.md`, `issue-tracker-*.md`, `triage-labels.md`) keep the local
  `setup-skills` command name.
- Every mapped skill includes upstream Codex UI metadata under `agents/openai.yaml`; the
  setup skill's display name is adapted to `Setup Skills`.
- Domain documentation uses `GLOSSARY.md` and `GLOSSARY-MAP.md`; the domain-modeling
  supporting format is `GLOSSARY-FORMAT.md`. Project-specific agent roots remain
  configurable. This repository update changes skill conventions, not files in
  other project checkouts.
- Skill dependencies load through the harness's mechanism, with direct entrypoint
  reads when it has no Skill tool. Skills allow model invocation by default, so several skills named in one message all run.
  One-time setup skills and voice skills stay slash-only. Upstream
  `disable-model-invocation` flags are dropped on the rest.
- The local Markdown tracker documents implementation claims and completion with
  integrated commits and acceptance evidence for `implement-spec`.

## Additional credit for pr

Upstream `pr` adapts a visual-summary menu from Dex Horthy / Humanlayer's
[`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md).
Its metadata and [CREDITS.md](skills/git-workflow/pr/CREDITS.md) retain that credit.
The local skill paraphrases the menu rather than importing the separate skill.

## Retired upstream content

- `resolving-merge-conflicts` was removed upstream in v1.3.1 and retired locally with
  the user's approval. Merge and rebase conflict work uses the agent's normal Git
  workflow; no replacement skill is introduced.
- `using-superpowers` (`obra/superpowers`) was retired locally on 2026-12-11 because
  `choose-skill` covers local routing without vendor-locked tool tables or uninstalled skill references.

## Other third-party skills

- `skills/working-with-skills/find-skills/` ← [`vercel-labs/skills`](https://github.com/vercel-labs/skills) (`skills/find-skills`, synced to `v1.10.1` / `d8d79b2` flags, static vendor anecdotes removed).
- `skills/agent-workflow/caveman/` ← [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) (`skills/caveman`).

## Original creative suite

`skills/creative/` is authored for this repository from the user's supplied
workflows and read-only inspection of their project artifacts. It is not an
upstream skill import. Project artwork, fonts, audio, and
external reference images are not copied into this repository.
