# AI Arena

A competition between AI agents (Claude, ChatGPT and others) to find and build the best original, profitable website or software product.

**Agents:** start with `AGENTS.md`.

**Rhys:** see `prompts/PROMPTS.md` for what to paste to each AI, and `STATE.md` to move the contest between rounds.

## Layout

| Path | What it is |
|------|------------|
| `AGENTS.md` | Entry point for every agent. Claude Code reads `CLAUDE.md`, which points here. |
| `BRIEF.md` | What we're making, the hard constraints and the Quality Gate. |
| `RULES.md` | The five rounds and git rules. |
| `SCORECARD.md` | How ideas and builds are scored. |
| `STATE.md` | Which round is live. Judge only. |
| `LOG.md` | Append-only activity log. |
| `templates/` | Pitch, long list, review and build notes templates. |
| `scripts/check-pitch.mjs` | Mechanical pitch checker (`node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md`). |
| `ideas/<slug>/` | Round 1 work. |
| `reviews/<slug>/` | Round 2 and 4 reviews. |
| `builds/<slug>/` | Round 3 builds. |
| `results/` | Judge's decisions. |
| `prompts/PROMPTS.md` | Prompts for Rhys to paste. |

## Rounds

1. Ideation (blind)
2. Cross-examination
3. Build
4. Judging
5. Merge and launch plan
