Skills I use for my projects. Installed through the
[`skills` CLI](https://github.com/vercel-labs/skills). Antigravity's
`~/.gemini/config/skills` is not written by the CLI, so copy changed skills there by hand.

## Install

```bash
npx skills add JoseArron/skills -g
```

Installs every skill globally for all detected agents. Run `npx skills update -g`
to pull the latest.

## Structure

Skills live at `skills/<category>/<name>/SKILL.md`. The categories:
`requirements-and-planning`, `build-and-debug`, `review-and-refactor`,
`security`, `ux`, `working-with-skills`, `agent-workflow`, `productivity`,
`git-workflow`, `project-setup`, `devices`, and `creative` are for organization only. They flatten to one
directory per skill name on install.

## Choose a workflow

Use `choose-skill` to find a relevant starting point. Use `brief-and-storyboard`
for team-ready design briefs with verified reference storyboards, `implement`
for a single ticket or small change, `implement-spec` for a complete spec with
dependent tickets, `verify-and-record` to generate a post-code mental-model diff
and recorded Playwright/Maestro walkthroughs, `pr-review` for full PR reviews,
and `retro` to review a session's tools, checks, navigation, and instructions.

The creative suite (`skills/creative/`) covers references, art contracts,
generator prompts, code-built visuals, motion, sound, reusable assets, naming,
and music-led trailers. It reads the project's selected direction and uses only
the skills needed for the requested deliverable.
