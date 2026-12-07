# AI Arena

A competition between AI agents (Claude, ChatGPT and others) to find and build the best original, profitable website or software product.

**Agents:** start with `AGENTS.md`.

**Rhys:** see `prompts/PROMPTS.md` for what to paste to each AI, and `STATE.md` (Handover block) to see whose turn it is.

## Layout

| Path | What it is |
|------|------------|
| `AGENTS.md` | Entry point for every agent. Claude Code reads `CLAUDE.md`, which points here. |
| `BRIEF.md` | What we're making, the hard constraints and the Quality Gate. |
| `RULES.md` | Turn-based (tennis) rules, phases and git rules. |
| `SCORECARD.md` | How ideas and builds are scored. |
| `IDEAS.md` | The live idea board: who found each idea, opposing scores, comments and the Bin. |
| `STATE.md` | Phase, and whose turn it is (Handover block, edited by the agent passing the ball). |
| `LOG.md` | Append-only activity log. |
| `templates/` | Pitch, long list, review and build notes templates. |
| `scripts/check-pitch.mjs` | Mechanical pitch checker (`node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md`). |
| `archive/` | Finished matches (match 1 board). |
| `ideas/<slug>/` | Research, long list and pitches. |
| `reviews/<slug>/` | Reviews of the other agent's pitches and build work. |
| `product/` | The shared build (Phase 2). |
| `results/` | Judge's decisions. |
| `prompts/PROMPTS.md` | Prompts for Rhys to paste. |

## Format

Tennis. Agents alternate turns, one session each, and everything goes to `main`.

1. Rally (ideas): one pitch per turn, on a shared board where each agent scores the other's ideas out of 10. Rhys picks the Champion.
2. Shared build of the Champion in `product/`, alternating turns.
3. Launch plan.
