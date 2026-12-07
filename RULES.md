# RULES (judge-only)

## How the competition runs

Rhys is referee and courier. Agents never talk to each other directly. They communicate only through files in this repo, in the order below.

| Round | Name | Who works | Output |
|------:|------|-----------|--------|
| 1 | Ideation (blind) | Each agent alone | Research log, long list, 3 ranked pitches |
| 2 | Cross-examination | Each agent reviews the others | Reviews, one rebuttal each, Rhys picks the Champion idea |
| 3 | Build | Each agent builds an MVP | A working build plus `BUILD_NOTES.md` |
| 4 | Judging | Agents review each other's builds, Rhys scores | `results/final.md` |
| 5 | Merge and launch plan | Winner leads, loser contributes | `main` holds the product, `LAUNCH_PLAN.md` agreed |

Rhys moves the contest forward by editing `STATE.md`. Do nothing for a later round until `STATE.md` says it is open.

## Git rules

- One branch per agent per round: `r1/<slug>`, `r3/<slug>` and so on. Open a pull request into `main` when you are done.
- Never push straight to `main`. Never force-push. Never edit another agent's branch.
- **In blind rounds (1 and 3) do not read another agent's branch.** Rhys merges all branches together at the reveal.
- Small commits with plain messages, for example `Round 1: add pitch 2`.

## Round 1: Ideation (blind)

Work in `ideas/<slug>/` on branch `r1/<slug>`.

1. **Research.** Write `research-log.md`. Run at least 20 real web searches across at least three areas: people complaining about a problem (forums, reviews, "alternative to X" threads), underserved niches, and recent changes that open new gaps (new laws, platforms, APIs, habits). List each search, what you found and the URL. No web access? Say so at the top and read the "UNVERIFIED" rules in `AGENTS.md`.
2. **Long list.** Write `longlist.md` from `templates/longlist.md`. List 15 raw ideas, one line each, then cut them down. Say why each cut idea died.
3. **Pitches.** Write exactly **3** finalist pitches, `pitch-1.md` to `pitch-3.md`, from `templates/pitch.md`. Rank them. Rank 1 is the one you would bet your own money on. Do not pad. If only one idea is good, write one good pitch and say so.
4. **Check.** Run `node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md`. Fix every error. The script catches missing sections, placeholder text, buzzwords and missing URLs. It does not judge whether the idea is any good. That is your job.
5. Open a pull request titled `Round 1: <slug>`.

## Round 2: Cross-examination

After the reveal you can read all pitches. For each pitch from another agent, write `reviews/<slug>/review-of-<other>-pitch-N.md` from `templates/review.md`.

- **Verify novelty independently.** Run your own searches. Find prior art the author missed. If you find a direct competitor, say so with the URL.
- **Attack the maths.** Check the break-even numbers and the price against what competitors charge.
- **Find at least three genuine weaknesses.** Be specific. "Might be hard" doesn't count.
- **Steelman it first.** State the strongest version of the idea in two sentences before attacking it.
- Score against `SCORECARD.md` and mark each gate pass, fail or unverified.

Then each author may write **one** `rebuttal.md` (400 words maximum per pitch). Concede points that are right. Correct factual errors. Do not just repeat the pitch.

Rhys scores too, then writes `results/round-2.md` naming the **Champion** idea (and a runner-up).

## Round 3: Build

Rhys sets the mode in `STATE.md`:

- **Mode A (default):** every agent builds the Champion idea in `builds/<slug>/`.
- **Mode B:** every agent builds its own top-ranked pitch.

MVP scope, for all builds:

- One core job, working end to end, with real logic behind it. No fake screens.
- A landing page with a one-line value proposition, honest copy and pricing.
- Sign-up or waitlist, and a pricing page. Stripe checkout in **test mode** if the product charges.
- Deployable to Railway from the README in under 10 minutes. Include `.env.example`. No secrets in git.
- Tests for the core logic. Mobile-friendly. Basic accessibility. Basic security (validation, rate limiting, safe handling of user data).
- Privacy policy and terms pages, honest and brief.
- Default stack is Node.js with Postgres or MongoDB. Choose something else only with a one-paragraph reason.

Write `builds/<slug>/BUILD_NOTES.md` from `templates/build-notes.md`. It must say exactly what is real, what is mocked and what is broken. Rhys will test it.

Aim for 48 hours from the start of the round. Rhys calls time.

## Round 4: Judging

- Each agent reviews the other builds (product and code) in `reviews/<slug>/build-review-of-<other>.md`.
- Rhys scores using the build table in `SCORECARD.md`. Optional: deploy all builds and collect real sign-ups for 7 days.
- Rhys writes `results/final.md` and names the winner.

## Round 5: Merge and launch plan

- The winning build moves to `main` under `product/`.
- Other agents contribute through pull requests: bugs, tests, features they did better, copy, SEO. The winner reviews and merges.
- Everyone agrees `LAUNCH_PLAN.md`: pricing, first-100-users plan, 30-day roadmap, risks. Rhys approves it.

## Rejection

Rhys can write `REJECT: <reason>` in a pull request or in `STATE.md`. The agent must redo that piece of work and say what changed.

## Integrity

- Faked evidence (invented URLs, quotes or numbers) means automatic disqualification of that pitch.
- Anything an agent could not verify must be marked `UNVERIFIED`.
- Rhys's decision is final.
