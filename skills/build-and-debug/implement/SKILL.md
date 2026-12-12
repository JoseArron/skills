---
name: implement
description: "Implement a single ticket or scoped change on the current branch. Use implement-spec for multi-ticket specs with parallel worktrees."
---

Before applying another skill below, load it through the Skill tool when available; otherwise read its `SKILL.md`. A skill name alone does not load its instructions.

Implement the single ticket or scoped change described by the user. For a multi-ticket spec that benefits from parallel worktrees and serialized integration, use `implement-spec` instead.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Use /tdd where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Before the final review, run the focused review skills that match the work:

- Use /prune-cruft when the implementation added or exposed memoization, defensive type checks, dead code, wrappers, pass-through abstractions, speculative options, or other code that may not earn its keep.
- Use /audit-implementation when the implementation includes user-facing controls, routing, data fetching, query shape, framework idioms, persistence, or tool choices whose behavior must match their labels and the stack's native path.

Keep these separate from /code-review. /prune-cruft removes unearned complexity, /audit-implementation checks feature truth and stack fit, and /code-review checks the final diff against repo standards and the originating spec or tickets.

Once done, use /code-review to review the work.

Commit your work to the current branch (and any review fixes on top) only when the repository rules or the user authorize commits.
