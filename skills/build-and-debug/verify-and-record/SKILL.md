---
name: verify-and-record
description: "Produce a post-code mental-model diff and recorded web/mobile walkthroughs so the user can audit changed flows before a final manual check."
---

# Verify and record

Lower the cost of manual verification without skipping due diligence. Produce a concise mental-model summary of what changed, run automated walkthrough recordings for affected surfaces, and package everything into one folder the user can inspect on a laptop or phone before doing a targeted manual check.

Read `AGENTS.md` / `CLAUDE.md` for `{agentRoot}` and repo commands. Save artifacts under `{agentRoot}/walkthroughs/<branch-or-slug>/`. Keep that folder out of git: add it to `.gitignore` when the agent root is tracked.

## 1. Write the post-code mental-model diff

Before pointing the user at raw code diffs, inspect the actual git diff across every affected repo and write `{agentRoot}/walkthroughs/<branch-or-slug>/SUMMARY.md` with:

- A short Mermaid diagram (flowchart or sequence) showing the changed data flow, state transitions, routes, and screens.
- A compact file-to-role map listing only modified files and what each change does.
- Any generated contract files updated (for example OpenAPI specs or shared client types).

State only what the code actually does; verify every symbol and route against the diff.

## 2. Record automated walkthroughs

Run only the surfaces affected by the change. Never claim a surface passed if it was not executed. If the repo has no Playwright config or Maestro flows, record the surface as unverified and do not install a harness.

- **Web flows (Playwright):** Use the Playwright MCP server when exploring or repairing selectors, then run the affected Playwright specs with video and step screenshots enabled (`video: 'on'`, `screenshot: 'on'`) across desktop and mobile viewports when layout changed. Copy or save the MP4s, PNGs, and HTML report into the walkthrough folder.
- **Mobile flows (Maestro on Android emulator):** Use `maestro mcp` when exploring or repairing selectors, then run the affected Maestro YAML flows with `maestro record` (MP4; check the flags against `maestro --help`) and `takeScreenshot` (step PNGs). Save the MP4s and step PNGs into the walkthrough folder.
- **Backend/API checks:** Run the repo's agreed verification checks (typecheck, contract check, targeted tests) and capture a short tail of relevant server logs if a live run occurred.

## 3. Hand back the audit packet

Append to `SUMMARY.md`:

- Exact commands run and pass/fail status.
- Unverified surfaces and why (for example physical-device camera scan, iOS hardware check, or offline state).
- A short **Manual tap-through checklist** (3 to 5 high-value checks only the human should verify on a real device or browser).
- Review access instructions if local phone-review tooling is configured (for example Tailscale Serve URLs for uncommitted diffs and the walkthrough gallery, or the PR link if pushed).

**Done when:** `SUMMARY.md` contains the verified post-code diagram, every affected automated walkthrough ran (or its skip reason is recorded), all videos/PNGs live under `{agentRoot}/walkthroughs/<branch-or-slug>/`, and the manual tap-through checklist is ready.
