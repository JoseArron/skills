# Plain Tickets: Worked Examples

## Naming progression

The real path a ticket took, including the wrong middle step.

**Before.** `THE CUT — honest loss reporting: response shape, endpoint paths and names, in one regen`

Codename (test 1). Three clauses (test 2). `regen` is a build step (test 4). "the cut" meant *one
cutover*, which the name never says.

**First attempt.** `Stop the Missing column hiding loss, in one regen`

Still fails. `Stop X hiding Y` inverts the sentence to force the defect into the title, and `regen`
survived. The reaction was "it still sounds like words just placed together".

**Second attempt.** `Fix the Missing column`

Passes tests 1–5. Verb, three words, points at a real header on screen. But it fails test 6: it reads
as a frontend display bug, when most of the ticket is a backend contract break — a response-shape
rename, endpoint paths moving, a field rename — with a small client cleanup riding along. The
reaction was "if we're going with column it reads more like a display bug on the frontend, right?".
It was.

**Shipped.** `Split Missing into loss and lacking`

Names the mechanism, not the location. One merged value becomes two named ones —
`countVariance` (loss) and `emptiesLacking`. Nothing here can be misread as a calculation fix (nothing
is recalculated) or a display fix (the split happens in the API response, not the render). The three
contract breaks and the regen order still live in the body.

## Rewriting a description

**Before:** *"Taking the larger of the two hides theft whenever customers hold more empties than the
Branch has lost. The engine underneath is correct; the API named its results wrong."*

**After:** *"The page shows the larger of the two. So when customers hold more empties than the Depot
lost, the loss disappears from the screen. The calculation is correct. The API gave its results the
wrong names."*

What changed: one idea per sentence, "engine underneath" replaced with the plain "calculation",
Branch/Depot matched to the glossary, and the semicolon split into two sentences.
