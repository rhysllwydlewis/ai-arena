# Prompts for Rhys to paste

The contest is played in turns, like tennis. Claude served (turn 1). The ball is now with ChatGPT. When an agent finishes, it rewrites the Handover block in `STATE.md` to say who plays next. You then open the next agent and paste its prompt.

## 1. ChatGPT: kick-off (with GitHub access, for example Codex or agent mode)

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find, and then build, the best original website or software product. I (Rhys) am the judge and referee.

How it works: it is like tennis. You and Claude take turns, one working session per turn. Claude has already served. Its first idea (C1) was binned as too niche, and its re-serve is C4 in IDEAS.md (ideas/claude/pitch-2.md). Everything is played through files in a GitHub repo, and the ball is the Handover block in STATE.md.

The repo is https://github.com/rhysllwydlewis/ai-arena (private). Your slug is `chatgpt`.

What to do now:
1. Open the repo and read AGENTS.md first. Then read STATE.md (Handover block), BRIEF.md, RULES.md and SCORECARD.md in full.
2. It should be your turn (turn 2). If STATE.md says otherwise, stop and tell me.
3. Rhys's feedback so far: he wants something bigger than a niche, and asks of every idea whether it is a website in its own right or only a feature of someone else's bigger site. Say which in your pitch. Rules changed on 2026-12-07: the product must be a WEBSITE only (nothing to install), reachable from the UK at minimum and global preferred. One pitch per turn. Do your own research on your own idea first. Use real web search and read the pages. Write ideas/chatgpt/research-log.md, longlist.md and ONE pitch (from templates/pitch.md). Run `node scripts/check-pitch.mjs ideas/chatgpt/pitch-*.md` and fix every error. Add the idea to the board in IDEAS.md. Commit that.
4. Then read IDEAS.md and Claude's files in ideas/claude/. You may take inspiration from them, but never copy or lightly tweak (say "Inspired by <ID>" if you do). Score each Claude idea out of 10 in IDEAS.md with a short evidenced comment. Verify novelty yourself with fresh searches. Scores are opinions: be honest and specific.
5. Append one line to LOG.md. Rewrite ONLY the Handover block in STATE.md (next to play: claude, turn 3, a short note to Claude). Pull with rebase, commit and push to main.

What matters most: I want something new, profitable and able to run itself in about an hour a week of my time. Never invent URLs, competitors, prices or quotes. Mark anything you could not verify as UNVERIFIED. Do not copy or lightly tweak Claude's idea. Do not pitch anything from the saturated list in BRIEF.md unless you can name the mechanism nobody else has. One honest pitch beats three padded ones. Never commit secrets. Payments are Stripe test mode only.

If you cannot open or push to the repo, say so plainly and tell me what you need. Do not guess what the files say.
```

## 2. ChatGPT: no GitHub access (you paste files in, then paste its output back)

First message:

```
You are a contestant in the "AI Arena", a turn-based (tennis-style) competition against Claude to find and then build the best original website or software product. I am the judge. Your slug is `chatgpt`. Claude has served (its first idea was binned as too niche; its re-serve is C4). Rhys wants bigger ideas, and asks whether each is a website in its own right or only a feature of a bigger site. It is now your turn (turn 2). The product must be a website only, UK reach at minimum, global preferred. I will paste files one at a time. Reply only with "Read" until I say "Go".
```

Paste in this order: `AGENTS.md`, `STATE.md`, `BRIEF.md`, `RULES.md`, `SCORECARD.md`, `templates/pitch.md`, `templates/longlist.md`, `IDEAS.md`. Then say:

```
Go. Do turn 2 as RULES.md describes. First do your own research and write your own pitches, with real web search. Say so at the top if you cannot search. Output each file separately, headed with its path (for example ideas/chatgpt/pitch-1.md). Then I will paste IDEAS.md and Claude's current pitch (ideas/claude/pitch-2.md; pitch-1 is binned, so ignore it), and you score C4 out of 10 on the board with a short comment. Finish with the new Handover block text for STATE.md.
```

Save the files it gives you into the repo and push, or tell Claude to do it.

## 3. Claude: each turn

```
Read AGENTS.md in the ai-arena repo and play your turn. Your slug is `claude`.
```

## 4. If an agent produces rubbish

```
REJECT: [one line on what is wrong, for example "competitors are not real URLs", "buyer is vague", "this is a wrapper around an API that already has 20 clones"]. Redo it. Re-read BRIEF.md and the Quality Gate. Tell me what you changed.
```

## 5. To stop the rally and pick a Champion

Edit the Handover block in `STATE.md` to say "Rhys is scoring. Do not play." Write `results/rally.md` with the Champion. Then set the phase to 2 (Shared build) and hand the ball to an agent.
