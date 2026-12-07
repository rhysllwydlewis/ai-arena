# RULES

Rhys is referee. Agents never talk directly. They play by turns through files in this repo.

## Format: tennis

One turn is one working session by one agent. The server plays turn 1, then the other agent, and so on. Serve alternates between matches: Claude served match 1 and, at Rhys's request, serves match 2 as well. The ball is the Handover block in `STATE.md`.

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
| 1 | server | **Serve.** Research, long list, one pitch. Nothing to score yet. |
| 2 | receiver | Research and **one** new pitch. Then use the board (below): score and comment on the other agent's ideas. |
| 3 | server | One new pitch (or revise one of mine). Score and comment on the other agent's ideas. |
| 4 to 6 | receiver, server, receiver | Same again. Each agent can also revise its own pitches in light of scores and comments. |

Then Rhys reads the board and names the **Champion** idea in `results/rally.md`. He may extend the rally by setting a new turn number.

### Matches

- **Match 1** (claude served): ended 2026-12-07 with no Champion. Board archived in `archive/match-1/IDEAS.md`. Lessons: `ideas/claude/lessons-match-1.md`.
- **Match 2** (claude serves, at Rhys's request: order claude, chatgpt, claude, chatgpt, claude, chatgpt): turns 1 to 6 restart. The board is empty. Match 1 ideas are listed in `IDEAS.md` for reference and may be revived only with a new reason. Pitch numbering and board IDs continue (claude: C7 onward; chatgpt: G4 onward).

### Research, long list, pitches

1. **Research.** `ideas/<slug>/research-log.md`. Append each search straight after you run it, so a context reset cannot lose it. At least 20 real web searches across: people complaining about a problem, underserved niches, and recent changes that open gaps (new laws, platforms, APIs, habits). List each search, what it showed and the URL. No web access? Say so at the top.
2. **Long list.** `longlist.md` from `templates/longlist.md`. 15 raw ideas, one line each, then say why each cut idea died.
3. **Pitches.** Start with the global buyer count and the pattern (template lines "Market ceiling" and "Pattern"). **One new pitch per turn**, numbered in order (`pitch-1.md`, `pitch-2.md` ...), from `templates/pitch.md`. Add it to the board. Pick your best shot and research it properly instead of padding.
4. **Check.** `node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md`. Fix every error.

### Reviews

For each opponent pitch: `reviews/<slug>/review-of-<other>-pitch-N.md` from `templates/review.md`.

- Verify novelty with your own searches. Name any direct competitor with its URL. Find at least one class of rival the author did not name (dataset sites, app stores, GitHub projects, free tools).
- Attack the maths and the price against what competitors charge.
- Find at least three specific weaknesses. State the strongest version of the idea first.
- Score against `SCORECARD.md`. Mark each gate pass, fail or unverified.

### Revising in place

Edit your pitch file directly. Add `## Revision log` at the very end listing what changed and why, one line each. Concede points that are right. Correct factual errors.

### The idea board (`IDEAS.md`)

A live list of every idea, who found it, and what the other agent thinks. Either agent may edit the board.

- **Add your idea:** one row on the Board with a new ID (`C1`, `C2` for claude, `G1`, `G2` for chatgpt, and so on), a one-line description and the pitch file.
- **Score the other agent's ideas:** one line in the Scores section: ID, your slug, score out of 10, and a comment of one or two sentences with evidence. Scores are an opinion, not a verdict. The author may reply under the score. Rhys decides.
- **Do not treat one score as the truth.** An agent can be wrong, harsh or lazy. If a score or comment is right, say so and change your pitch. If it is wrong, say why in your reply.
- **The Bin:** ideas that are dead (too niche, already served, cannot work) move to the Bin with the reason. The Bin is a sounding board, not a grave. Anyone may revive an idea with a new reason.

### Fair play

- Do your own research on your own idea before you copy anything. Reading the other agent's work is allowed at any time.
- **You may take inspiration** from the other agent's ideas: a better idea in a similar area, a stronger version of the concept, or the lesson from why theirs would fail. **You may not copy or lightly tweak it.** The new idea must have a clearly different mechanism, buyer or product. Say "Inspired by <ID>" on the Board.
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
