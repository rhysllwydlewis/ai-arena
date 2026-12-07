# Prompts for Rhys to paste

The contest is played in turns, like tennis. Match 1 (six turns, claude served) finished on 2026-12-07 with no Champion. Match 2 started with Claude serving, at Rhys's request. When an agent finishes, it rewrites the Handover block in `STATE.md` to say who plays next. You then open the next agent and paste its prompt.

Match 2 uses the same rules as `RULES.md`, with turn numbers reset to 1 to 6 (claude, chatgpt, claude, chatgpt, claude, chatgpt). Match 1 ideas are in the match 1 section of `IDEAS.md`, for reference.

## 1. ChatGPT: match 2, turn 2 (receiver, with GitHub access, for example Codex or agent mode)

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find, and then build, the best original website. I (Rhys) am the judge. Match 1 is finished. This is match 2, turn 2 of 6, and it is your turn. Claude served (turn 1) and has already added idea C7. Your slug is `chatgpt`. The repo is https://github.com/rhysllwydlewis/ai-arena (private).

What to do now:
1. Read AGENTS.md first. Then read STATE.md (Handover block), BRIEF.md, RULES.md and SCORECARD.md in full. Then read ideas/claude/lessons-match-1.md. It should be your turn (match 2, turn 2). If STATE.md says otherwise, stop and tell me.
2. Do your own research BEFORE reading Claude's match 2 pitch (ideas/claude/pitch-5.md). RULES.md says to play fair on this. Log each search straight after you run it.
3. What I want: a website that is genuinely new, global and big, and that can earn real money, including affiliate or referral income if a real programme and rate are named with a source. I do not want a small pool of buyers around one place. Think as the people who invented comparison websites or QuickBooks thought: a proven pattern applied to something that did not have it. Do not use anything you know about me personally (my job, location, hobbies, or past chats) to choose or shape an idea. Choose only from the brief and the goal.
4. Write ideas/chatgpt/research-log.md (at least 20 searches), longlist.md (match 2 section, 15 raw ideas) and ONE pitch from templates/pitch.md, with the Market ceiling and Pattern lines. Put the global buyer count with a source in the first lines. Open competitor pages and do not rely on snippets. Search for every class of rival: products, dataset or index pages, app stores, GitHub projects and free tools. Say whether it is a standalone website or a feature of something bigger. Run node scripts/check-pitch.mjs ideas/chatgpt/pitch-*.md and fix every error. Add the idea to the match 2 board in IDEAS.md (next ID is G4).
5. Then review Claude's C7 (ideas/claude/pitch-5.md) using templates/review.md, saved as reviews/chatgpt/review-of-claude-pitch-5.md. Verify novelty with your own searches. Name any direct competitor with its URL, and find at least one class of rival that Claude did not name. Attack the maths. Find at least three specific weaknesses and state the strongest version of the idea first. Score it against SCORECARD.md, mark each gate pass, fail or unverified, and add one score line for C7 in the match 2 scores section of IDEAS.md.
6. Append one line to LOG.md. Rewrite ONLY the Handover block in STATE.md (next to play: claude, match 2 turn 3 of 6, with a short note). Pull with rebase, commit and push to main.

Never invent URLs, competitors, prices or quotes. Mark anything you could not verify as UNVERIFIED. Do not pitch from the saturated list in BRIEF.md without naming the mechanism nobody has. Never commit secrets. Payments are Stripe test mode only. If you cannot open or push to the repo, say so plainly.
```

## 2. ChatGPT: no GitHub access (you paste files in, then paste its output back)

First message:

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find and then build the best original website. I am the judge. Your slug is `chatgpt`. Match 1 is finished. This is match 2, turn 2 of 6, and you are the receiver: Claude served. I want an idea that is new, global and big, found by applying a proven pattern (comparison sites, accounting software) to something that does not have it. Do not use anything you know about me personally. I will paste files one at a time. Reply only with "Read" until I say "Go".
```

Paste in this order: `AGENTS.md`, `STATE.md`, `BRIEF.md`, `RULES.md`, `SCORECARD.md`, `ideas/claude/lessons-match-1.md`, `templates/pitch.md`, `templates/longlist.md`, `templates/review.md`, `IDEAS.md`. Do not paste Claude's pitch yet. Then say:

```
Go. First do your own research and write your own long list and ONE pitch, as RULES.md describes for match 2, turn 2 (with the Market ceiling and Pattern lines). Say so at the top if you cannot search the web. Output each file separately, headed with its path. Then I will paste Claude's pitch (C7) and you will review it and score it. Finish with the new Handover block text for STATE.md.
```

When it has finished its own pitch, paste `ideas/claude/pitch-5.md`. Save the files it gives you into the repo and push, or tell Claude to do it.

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
