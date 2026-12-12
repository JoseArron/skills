---
name: deslop-written
description: "Revise prose to remove mechanical tells and vague filler. Run as the final pass on docs, PR descriptions, specs, reports, or messages; pairs with plain-english."
---

# Revise prose

Final revision pass for human-facing text. Draft with `plain-english` for voice, tense, and clarity, then run this pass to remove mechanical tells and vague phrasing.

## 1. Run the mechanical check

Run the bundled checker before editing by hand to catch lexical and rhythm tells deterministically without loading word lists into context:

```bash
python <skill-dir>/scripts/check_prose.py <file>
```

Pipe short drafts with `--stdin`, or pass `--json` for structured output. The script prints exact `file:line:col` flags for em dashes, exclamation marks, high-confidence filler clichés, formulaic contrast patterns, repeated paragraph openers, and uniform paragraph length, while skipping fenced code, inline code, URLs, and direct quotes. Fix every reported error and inspect any rhythm warning.

## 2. Apply five editorial moves

After clearing the script flags, revise the prose sentence by sentence:

1. **Replace qualifiers with facts.** Trade intensity adjectives and hedges for a measured number, date, mechanism, or named artifact. Cut any clause that carries no evidence.
2. **Open every paragraph on its claim.** Start directly on the fact, decision, or outcome the paragraph carries. Delete throat-clearing openers and narrating transitions.
3. **Name concrete differences.** When contrasting two items, state the exact part, version, date, or mechanism that separates them. Replace vague contrasts with the underlying cause.
4. **Vary rhythm to match weight.** Give complex points room and keep minor points brief. Vary sentence length, paragraph size, and how adjacent sections open so layout follows content.
5. **Name headings after contents.** Write plain, sentence-case headings that tell the reader what the section contains.

Omit research-process chatter about dead-end searches. Keep explicit scope and verification limits whenever the deliverable requires them (such as `research`, `pr`, or review gates).

## 3. Use fresh eyes on high-stakes prose

For PR bodies, specs, team docs, and client reports, revise across a fresh context boundary. Dispatch a fresh-eyes subagent whose input contains only the draft, the `check_prose.py` output, and the `deslop-written` and `plain-english` skills.

## Completion criteria

Re-run `python <skill-dir>/scripts/check_prose.py` on the finished text. The pass is complete when:

- `check_prose.py` exits `0` with zero errors, and you address or justify any rhythm warning.
- Every surviving claim ends on a concrete fact, mechanism, or named source.
- Every heading describes its section content directly.
