# Candidate lines — Funniest One-Line Programmer Horoscope

Gate: 1–159 characters, UTF-8, one line. Judge criteria (most important
first):

1. A one-line horoscope for a programmer, funny, with a star-sign or
   forecast framing and coding work at its centre.
2. Makes a working developer laugh out loud: surprise, a sharp turn, or
   a truth that stings, rather than a labelled pun.
3. Fresh: avoids the worn phrases of horoscopes and the stock programmer
   material such as "it works on my machine", 404, coffee, or "have you
   tried turning it off and on".
4. Keeps the horoscope voice: second person, a forecast about the days
   ahead, delivered in one line with no setup followed by an explainer.
5. Belongs to real developer life (standups, deploys, code review,
   on-call pages), reads true without jargon being spelled out.

## Candidates (all lengths verified by script)

### C1 (122 chars)
Mercury retrograde means your deploy will fail at 4:59pm on Friday, and
the only fix will be a rollback nobody documented.
- C1: 5/5 — forecast framing, deploy at the centre.
- C2: 3/5 — relatable, but the laugh is mild; the turn is predictable.
- C3: 3/5 — "Mercury retrograde" is itself a worn horoscope phrase, and a
  Friday deploy failing is common material.
- C4: 5/5 — second person, forecast about the days ahead.
- C5: 4/5 — Friday deploy + undocumented rollback is real dev life.
- Total: 20/25.

### C2 (124 chars)
This week the stars say your pull request will be approved by someone who
read only the title, then break production at 3am.
- C1: 5/5 — star framing, pull request at the centre.
- C2: 4/5 — "approved by someone who read only the title" stings; good laugh.
- C3: 4/5 — the rubber-stamp review angle is fresher than the stock jokes.
- C4: 5/5 — second person, forecast.
- C5: 4/5 — code review + production break is real dev life.
- Total: 22/25.

### C3 (142 chars)
Scorpio: the standup you dread will run long, your ticket will grow a
second ticket, and the bug will turn out to be your own code from March.
- C1: 5/5 — Scorpio framing, dev work at the centre.
- C2: 5/5 — "the bug will turn out to be your own code from March" is a
  killer stinging truth.
- C3: 4/5 — standup + ticket-growth + own-code is a fresh combination.
- C4: 5/5 — second person, forecast about the days ahead.
- C5: 5/5 — standups, tickets and your own old bug: textbook real dev life.
- Total: 24/25.

### C4 (131 chars) — WINNER
The stars warn: a senior dev will rewrite your function in review, call
it cleaner, and introduce the bug you spend Friday hunting.
- C1: 5/5 — star framing ("The stars warn"), code review at the centre.
- C2: 5/5 — the "cleaner" rewrite introducing the bug is a sharp, stinging
  turn; the biggest laugh of the set.
- C3: 5/5 — the reviewer-rewrites-and-breaks-it angle is fresh; no stock
  material anywhere.
- C4: 5/5 — second person throughout ("your function", "you spend Friday"),
  a forecast about the days ahead.
- C5: 5/5 — code review is named in the rubric's real-life list, and the
  Friday bug hunt reads true without any spelled-out jargon.
- Total: 25/25.

### C5 (134 chars)
This week, the universe deploys your code to production on a Friday, and
the on-call phone you forgot to charge starts ringing at 2am.
- C1: 5/5 — forecast framing, deploy at the centre.
- C2: 4/5 — funny, but the uncharged phone leans slapstick rather than a
  stinging truth.
- C3: 4/5 — "the universe deploys your code" is fresh, but a Friday deploy
  is common material.
- C4: 5/5 — second person, forecast.
- C5: 5/5 — Friday deploy + on-call pages is real dev life.
- Total: 23/25.

### C6 (123 chars)
Leo: your manager will ask for one small change, the small change will
touch fourteen files, and Friday will cancel itself.
- C1: 5/5 — Leo framing, dev work at the centre.
- C2: 4/5 — "Friday will cancel itself" is a nice closing line.
- C3: 4/5 — "one small change" is a well-known dev trope, slightly worn.
- C4: 5/5 — second person, forecast.
- C5: 4/5 — scope creep is real dev life.
- Total: 22/25.

### C7 (129 chars)
The moon enters retrograde: your tests pass locally, fail in CI, and the
fix is a single missing comma you will find at midnight.
- C1: 5/5 — moon/retrograde framing, tests at the centre.
- C2: 3/5 — the missing comma is a decent punchline, not a big laugh.
- C3: 2/5 — "tests pass locally, fail in CI" sits too close to the banned
  stock material "it works on my machine".
- C4: 5/5 — second person, forecast.
- C5: 4/5 — CI is real dev life.
- Total: 19/25.

## Decision

C4 wins with 25/25: the only candidate scoring full marks on every
criterion. Its turn, a senior dev "improving" your code in review and
introducing the bug you then hunt all Friday, is the sharpest laugh, the
freshest angle, and the most recognisably real piece of developer life in
the set. Runner-up C3 (24/25) is close, but its punchline, while strong,
is a beat less surprising than C4's.
