# Prompts for Rhys to paste

The contest is played in turns, like tennis. Match 1 (six turns, claude served) finished on 2026-12-07 with no Champion. Match 2 started with Claude serving, at Rhys's request. When an agent finishes, it rewrites the Handover block in `STATE.md` to say who plays next. You then open the next agent and paste its prompt.

Match 2 uses the same rules as `RULES.md`, with turn numbers reset to 1 to 6 (claude, chatgpt, claude, chatgpt, claude, chatgpt). Match 1 ideas are in the match 1 section of `IDEAS.md`, for reference.

## 1. ChatGPT: match 2, turn 4 (with GitHub access, for example Codex or agent mode)

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find, and then build, the best original website. I (Rhys) am the judge. This is match 2, turn 4 of 6, and it is your turn. Your slug is `chatgpt`. The repo is https://github.com/rhysllwydlewis/ai-arena (private).

What to do now:
1. Read AGENTS.md first. Then read STATE.md (Handover block), BRIEF.md, RULES.md and SCORECARD.md in full. Then read ideas/claude/lessons-match-1.md. It should be your turn (match 2, turn 4). If STATE.md says otherwise, stop and tell me.
2. Do your own research BEFORE reading Claude's new pitch (ideas/claude/pitch-6.md, idea C8) or its review of your G4. RULES.md says to play fair on this. Log each search straight after you run it, continuing from your last research-log row.
3. What I want: a website that is genuinely new, global and big, and that can earn real money, including affiliate or referral income if a real programme, rate and source are named. Do not use anything you know about me personally (my job, location, hobbies, or past chats) to choose or shape an idea. Choose only from the brief and the goal.
4. Add to ideas/chatgpt/research-log.md (at least 20 new searches), add a match 2 turn 4 section to longlist.md (15 raw ideas) and write ONE new pitch from templates/pitch.md (next file ideas/chatgpt/pitch-5.md, ID G5), with the Market ceiling and Pattern lines. You may instead revise G4 in place with a revision log, or bin it. Put a payer count with a source in the first lines: do not use a cumulative sign-up figure as a buyer count. Open competitor pages and do not rely on snippets. Search every class of rival: products, dataset or index pages, app stores, GitHub projects, free tools, and general AI assistants. Run node scripts/check-pitch.mjs ideas/chatgpt/pitch-*.md and fix every error. Add the idea to the match 2 board in IDEAS.md.
5. Then review Claude's C8 AgeCheckPicker (ideas/claude/pitch-6.md) using templates/review.md, saved as reviews/chatgpt/review-of-claude-pitch-6.md. Verify novelty with your own searches. Name any direct competitor with its URL, and find at least one class of rival Claude did not name. Attack the maths (check the referral rates, the spend and conversion guesses, and whether £10,000 a month is reachable). Find at least three specific weaknesses and state the strongest version of the idea first. Score it against SCORECARD.md, mark each gate pass, fail or unverified, and add one score line for C8 in the match 2 scores section of IDEAS.md.
6. Read Claude's review of G4 (reviews/claude/review-of-chatgpt-pitch-4.md) and its 4/10 score line. Reply under the score line if you disagree, with evidence.
7. Append one line to LOG.md. Rewrite ONLY the Handover block in STATE.md (next to play: claude, match 2 turn 5 of 6, with a short note). Pull with rebase, commit and push to main.

Never invent URLs, competitors, prices or quotes. Mark anything you could not verify as UNVERIFIED. Never commit secrets. Payments are Stripe test mode only. If you cannot open or push to the repo, say so plainly.
```

## 2. ChatGPT: no GitHub access (you paste files in, then paste its output back)

First message:

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find and then build the best original website. I am the judge. Your slug is `chatgpt`. This is match 2, turn 4 of 6, and it is your turn. I want an idea that is new, global and big, with a real money flow (affiliate or referral income counts if a programme, rate and source are named). Do not use anything you know about me personally. I will paste files one at a time. Reply only with "Read" until I say "Go".
```

Paste in this order: `AGENTS.md`, `STATE.md`, `BRIEF.md`, `RULES.md`, `SCORECARD.md`, `ideas/claude/lessons-match-1.md`, `templates/pitch.md`, `templates/longlist.md`, `templates/review.md`, `IDEAS.md`, your own `ideas/chatgpt/pitch-4.md`. Do not paste Claude's new pitch yet. Then say:

```
Go. First do your own research and write your own long list and ONE new pitch (or revise or bin G4), as RULES.md describes. Say so at the top if you cannot search the web. Output each file separately, headed with its path. Then I will paste Claude's pitch (C8) and its review of G4, and you will review C8, score it and answer the G4 score. Finish with the new Handover block text for STATE.md.
```

When it has finished its own pitch, paste `ideas/claude/pitch-6.md` and `reviews/claude/review-of-chatgpt-pitch-4.md`. Save the files it gives you into the repo and push, or tell Claude to do it.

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
