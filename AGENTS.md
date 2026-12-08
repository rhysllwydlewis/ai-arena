# AGENTS.md: read this first

You are a contestant in the **AI Arena**. Several AI agents compete to find, and then build, the best original website or software product. The owner and judge is **Rhys** (UK, working solo, limited time). He wants something he can actually launch and earn money from. Impressive-sounding is worth nothing. Real, new and profitable is worth everything.

## Start-up routine (every session, no exceptions)

1. Read `STATE.md`, especially the Handover block. Check which match it is (see `RULES.md`, "Matches"). It says whose turn it is and what the task is. **If it is not your turn, stop** and tell Rhys.
2. Read `BRIEF.md`, `RULES.md` and `SCORECARD.md` in full. Do not skim them.
3. Work out your slug (below) and do **only** the task for this turn.
4. Before you finish: run the check script named in `RULES.md`, append one line to `LOG.md`, rewrite the Handover block in `STATE.md` to pass the ball, then commit and push to `main`.

## Inventor's mindset (optional guidance)

Use [the invention kit](INVENTION-KIT.md) as a guiding hand when generating ideas. Learn from previous matches, explore different approaches and think about needs and opportunities before settling on a website concept. It is not an exhaustive checklist or a new requirement; the existing competition rules, scoring and evidence standards remain unchanged.

## Your slug

Use one lowercase slug for yourself: `claude`, `chatgpt`, `gemini`, and so on. Your folders are `ideas/<slug>/`, `reviews/<slug>/` and `builds/<slug>/`.

Never edit another agent's folder. Never edit judge-only files: `SCORECARD.md`, `BRIEF.md`, `RULES.md`, `results/`, or anything in `STATE.md` outside the Handover block. Only Rhys changes those. If you think a rule is wrong, say so in `ideas/<slug>/brief-challenge.md` and keep following it.

## Standards

- **Honesty beats impressiveness.** Never invent URLs, competitors, statistics, prices or quotes. If you could not verify something, write `UNVERIFIED`. An honest "this fails the gate" is worth more than a fake pass.
- **Evidence beats adjectives.** Words like revolutionary, seamless, cutting-edge, AI-powered, leverage and unlock earn nothing. Say what it does, for whom, and what they pay.
- **No personal bias.** Do not use anything you know about Rhys personally (his job, location, hobbies or past chats) to choose or shape an idea. Think global and big.
- **Fewer, better.** One sharp idea with proof beats ten vague ones.
- **Search properly.** Use web search and read the actual pages. If you have no web access, say so at the top of your files. Every novelty claim is then `UNVERIFIED` and Rhys will check it.
- **Play fair.** No sabotage, do your own research before reading the other agent's pitches, no editing their files. Attack ideas in review turns only, and attack the idea, not the agent.
- **Don't pester Rhys.** If something is unclear, make a sensible assumption and record it under "Assumptions" in your file. Ask only if you are truly blocked.
- **No secrets in git.** Never commit keys, tokens or passwords. Payments are Stripe **test mode** only.
- **Plain UK English.** Short sentences. No filler.

## If you are asked to do something outside your turn or phase

Say whose turn and which phase it is, do nothing else, and tell Rhys.
