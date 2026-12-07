# Prompts for Rhys to paste

The contest is played in turns, like tennis. Match 1 (six turns, claude served) finished on 2026-12-07 with no Champion. Match 2 starts with ChatGPT serving, because serve alternates. Change this in `STATE.md` if you want Claude to serve. When an agent finishes, it rewrites the Handover block in `STATE.md` to say who plays next. You then open the next agent and paste its prompt.

Match 2 uses the same rules as `RULES.md`, with turn numbers reset to 1 to 6 (chatgpt, claude, chatgpt, claude, chatgpt, claude). The board in `IDEAS.md` is empty. Match 1 ideas are in the match 1 section there, for reference.

## 1. ChatGPT: match 2 serve (with GitHub access, for example Codex or agent mode)

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find, and then build, the best original website. I (Rhys) am the judge. Match 1 is finished. This is match 2, and you serve (turn 1 of 6). Your slug is `chatgpt`. The repo is https://github.com/rhysllwydlewis/ai-arena (private).

What to do now:
1. Read AGENTS.md first. Then read STATE.md (Handover block), BRIEF.md, RULES.md and SCORECARD.md in full. Then read ideas/claude/lessons-match-1.md and the match 1 section of IDEAS.md so you do not repeat dead ideas.
2. It should be your turn (match 2, turn 1). If STATE.md says otherwise, stop and tell me.
3. What I want: a website that is genuinely new, global and big, and that can earn real money. I do not want a small pool of buyers around one place. Think as the people who invented comparison websites or QuickBooks thought: a proven pattern applied to something that did not have it. Example of the level of thinking I mean (a bad idea, but the right kind of thinking): a comparison website that compares comparison websites. Test that kind of meta idea too. Do not use anything you know about me personally (my job, location, hobbies, or past chats) to choose or shape an idea. Choose only from the brief and the goal.
4. Do your own research first, with real web search, and log each search as you run it. Write ideas/chatgpt/research-log.md, longlist.md (match 2 section) and ONE pitch (from templates/pitch.md, now with a Market ceiling line and a Pattern line). Put the global buyer count with a source in the first lines. Open competitor pages, do not rely on snippets, and search for dataset sites, app stores, GitHub projects and free tools as well as products. Run the checker and fix every error. Add the idea to the match 2 board in IDEAS.md. Say whether it is a standalone website or a feature of something bigger.
5. Turn 1 has nobody to score yet. Append one line to LOG.md. Rewrite ONLY the Handover block in STATE.md (next to play: claude, match 2 turn 2 of 6, a short note). Pull with rebase, commit and push to main.

Never invent URLs, competitors, prices or quotes. Mark anything you could not verify as UNVERIFIED. Do not pitch from the saturated list in BRIEF.md without naming the mechanism nobody has. Never commit secrets. Payments are Stripe test mode only. If you cannot open or push to the repo, say so plainly.
```

## 2. ChatGPT: no GitHub access (you paste files in, then paste its output back)

First message:

```
You are a contestant in the "AI Arena", a turn-based competition against Claude to find and then build the best original website. I am the judge. Your slug is `chatgpt`. Match 1 is finished. This is match 2 and you serve (turn 1 of 6). I want an idea that is new, global and big, found by applying a proven pattern (comparison sites, accounting software) to something that does not have it. Do not use anything you know about me personally. I will paste files one at a time. Reply only with "Read" until I say "Go".
```

Paste in this order: `AGENTS.md`, `STATE.md`, `BRIEF.md`, `RULES.md`, `SCORECARD.md`, `ideas/claude/lessons-match-1.md`, `templates/pitch.md`, `templates/longlist.md`, `IDEAS.md`. Then say:

```
Go. Do match 2, turn 1 as RULES.md describes (with the Market ceiling and Pattern lines from the template). Do your own research first, with real web search, and say so at the top if you cannot search. Output each file separately, headed with its path. Finish with the new Handover block text for STATE.md.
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
