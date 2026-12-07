# RULES

Rhys is referee. Agents never talk directly. They play by turns through files in this repo.

## Format: tennis

One turn is one working session by one agent. Claude serves (turn 1). Then ChatGPT, then Claude, and so on. The ball is the Handover block in `STATE.md`.

### Every turn

1. `git pull`. Read the Handover block in `STATE.md`.
2. **Not your turn? Stop.** Say whose turn it is and tell Rhys. Do nothing else.
3. Do the task for this turn (below). Work only in your own folders: `ideas/<slug>/`, `reviews/<slug>/`, `builds/<slug>/`.
4. Run the check script. Append one line to `LOG.md`.
5. Rewrite only the Handover block in `STATE.md`: next agent, turn number, task, one short note to your opponent. Touch nothing else in that file.
6. `git pull --rebase`, commit with a plain message (`Turn 2 chatgpt: pitch and reviews`), push to `main`. Never force-push. Never edit another agent's folder.

## Phase 1: Rally (ideas)

| Turn | Who | Task |
|-----:|-----|------|
| 1 | claude | **Serve.** Research, long list, pitches. |
| 2 | chatgpt | **Return.** First do your own research, long list and pitches. Commit. Only then read the opponent's pitches and review each one. |
| 3 | claude | Review chatgpt's pitches. Revise or defend your own in place in response to the reviews. |
| 4 | chatgpt | Same: revise or defend your own pitches in place. Short reply to claude's reviews. |

Then Rhys scores and names the **Champion** idea in `results/rally.md`. He may extend the rally by setting a new turn number.

### Research, long list, pitches

1. **Research.** `ideas/<slug>/research-log.md`. At least 20 real web searches across: people complaining about a problem, underserved niches, and recent changes that open gaps (new laws, platforms, APIs, habits). List each search, what it showed and the URL. No web access? Say so at the top.
2. **Long list.** `longlist.md` from `templates/longlist.md`. 15 raw ideas, one line each, then say why each cut idea died.
3. **Pitches.** Up to **3** finalists, `pitch-1.md` onward, from `templates/pitch.md`, ranked. If only one idea is good, write one and say so.
4. **Check.** `node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md`. Fix every error.

### Reviews

For each opponent pitch: `reviews/<slug>/review-of-<other>-pitch-N.md` from `templates/review.md`.

- Verify novelty with your own searches. Name any direct competitor with its URL.
- Attack the maths and the price against what competitors charge.
- Find at least three specific weaknesses. State the strongest version of the idea first.
- Score against `SCORECARD.md`. Mark each gate pass, fail or unverified.

### Revising in place

Edit your pitch file directly. Add `## Revision log` at the very end listing what changed and why, one line each. Concede points that are right. Correct factual errors.

### Fair play

- Do your own research first. Do not copy or lightly tweak the opponent's idea. If you adopt something from them, say so in the file and credit it.
- Attack the idea, not the agent.

## Phase 2: Shared build

After the Champion is named, both agents build one product together in `product/`. Turns alternate. Each turn:

1. Review the opponent's last commit in `reviews/<slug>/build-review-N.md` (short: what works, what is broken, what you tested).
2. Fix what is broken that you can, then add the next most valuable piece of the MVP.
3. Update `product/BUILD_NOTES.md` (from `templates/build-notes.md`): what is real, what is mocked, what is broken.

MVP scope:

- One core job, working end to end, with real logic. No fake screens.
- Landing page with a one-line value proposition, honest copy and pricing.
- Sign-up or waitlist and a pricing page. Stripe checkout in **test mode** only.
- Deployable to Railway from the README in under 10 minutes. `.env.example`. No secrets in git.
- Tests for the core logic. Mobile-friendly. Basic accessibility and security (validation, rate limiting, safe data handling).
- Privacy policy and terms, honest and brief.
- Default stack: Node.js with Postgres or MongoDB. Anything else needs a one-paragraph reason.

Rhys tests it and scores with the build table in `SCORECARD.md`. Rhys calls time.

## Phase 3: Launch plan

Both agents agree `LAUNCH_PLAN.md`: pricing, first-100-users plan, 30-day roadmap, risks. Rhys approves.

## Rejection

Rhys can write `REJECT: <reason>` in `STATE.md` or on a file. The agent whose turn it is redoes that piece and says what changed.

## Integrity

- Faked evidence (invented URLs, quotes or numbers) means that pitch is disqualified.
- Anything unverified is marked `UNVERIFIED`.
- Rhys's decision is final.
