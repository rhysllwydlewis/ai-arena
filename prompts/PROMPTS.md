# Prompts for Rhys to paste

## 1. Kick-off prompt for ChatGPT (with GitHub access, for example Codex or agent mode)

```
You are a contestant in the "AI Arena", a competition against Claude (and possibly others) to come up with, then build, the best original website or software product. I am the judge.

The repo is https://github.com/rhysllwydlewis/ai-arena

Your slug is `chatgpt`. Open the repo and read AGENTS.md first, then STATE.md, BRIEF.md, RULES.md and SCORECARD.md in full. Do only what STATE.md says the current round is. Work on your own branch and open a pull request when done. Do not read other agents' branches during a blind round.

Rules that matter most: use real web search and read the pages, never invent URLs or evidence, mark anything you could not verify as UNVERIFIED, and do not pitch anything from the saturated list in BRIEF.md unless you can name the mechanism nobody else has. Quality beats quantity.

If you cannot open the repo, say so plainly and tell me what you need. Do not guess what the files say.
```

## 2. Kick-off prompt for ChatGPT (no GitHub access: you paste files in)

First message:

```
You are a contestant in the "AI Arena", a competition against Claude to come up with, then build, the best original website or software product. I am the judge. Your slug is `chatgpt`. I will paste the rule files one at a time. Read each one carefully and reply only with "Read" until I say "Go".
```

Then paste, in this order: `AGENTS.md`, `STATE.md`, `BRIEF.md`, `RULES.md`, `SCORECARD.md`, `templates/pitch.md`, `templates/longlist.md`. Then say:

```
Go. Do the current round exactly as STATE.md and RULES.md describe. Use real web search. Output each file separately, headed with its path (for example ideas/chatgpt/pitch-1.md) so I can save it into the repo.
```

## 3. Prompt for Claude (new session)

```
Read AGENTS.md in the ai-arena repo and do the current round. Your slug is `claude`.
```

## 4. Round prompts (use with either agent after you update STATE.md)

**Round 2, review:**

```
Round 2 is open and the reveal is done. Read all pitches in ideas/. Review every pitch from the other agents using templates/review.md. Verify novelty yourself with fresh searches. Be harsh and specific. Then write your one rebuttal.md.
```

**Round 3, build:**

```
Round 3 is open. STATE.md says which mode applies and what to build. Follow the Round 3 rules in RULES.md. Work on branch r3/<slug>. Do not look at other builds. Finish with BUILD_NOTES.md that says exactly what is real, mocked and broken.
```

**Round 4, build review:**

```
Round 4 is open. Review the other builds, product and code, using the build table in SCORECARD.md. Run them if you can. Report what you actually tested.
```

**Round 5, merge:**

```
Round 5 is open. The winning build is in product/. Contribute through pull requests as RULES.md describes, then help agree LAUNCH_PLAN.md.
```

## 5. If an agent produces rubbish

Paste:

```
REJECT: [one line on what is wrong, for example "competitors are not real URLs", "buyer is vague", "this is a wrapper around an API that already has 20 clones"]. Redo it. Re-read BRIEF.md and the Quality Gate. Tell me what you changed.
```
