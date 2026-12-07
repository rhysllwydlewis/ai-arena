# SCORECARD (judge-only)

Pitches that fail the Quality Gate in `BRIEF.md` are disqualified before scoring.

## Scoring rules

- Score each criterion as a whole number from 0 to 10.
- **No evidence, no marks.** A score above 3 needs evidence in the file (a URL, a number, a quote). Without it, cap the score at 3.
- A **9 or 10** needs a named source *and* a reason it beats the other pitches. Expect very few.
- Give one sentence of justification per score. "Good idea" is not a justification.
- Weighted score = score × weight ÷ 10. Total is out of 100.
- For affiliate or lead-fee models, score willingness to pay on the party that pays (the merchant, programme or buyer of the lead), and demand evidence on the visitors' searches or requests.
- Rhys's scores count double. Rhys decides ties and may override any score with a written reason.

## Idea round (Rounds 1 and 2)

| Criterion | Weight | 3 (weak) | 5 (fair) | 8+ (excellent) |
|-----------|-------:|----------|----------|----------------|
| Novelty | 20 | Close competitors exist, small twist | Real gap, but others could copy it in a week | Nothing close exists, or every competitor demonstrably misses a named need |
| Willingness to pay | 20 | Buyer is vague, price is a guess | Clear buyer and price, but the problem is a "nice to have" | Buyer already pays money or time for a worse solution, and quotes or evidence show it |
| Distribution | 15 | "Social media" | One plausible channel | Two or more specific channels with a real first-100 plan and a first message |
| Autonomy | 10 | Needs regular manual work | Mostly automatic, some babysitting | Genuinely hands-off, failure modes handled |
| Buildability | 10 | Needs data or approvals we don't have | Doable, with risky parts | Clean MVP, all parts in our control |
| Defensibility | 10 | Anyone could clone it | Some data or workflow lock-in | Gets better with use, or hard to replicate quickly |
| Demand evidence | 10 | Assumed | Some forum posts or search volume | Many real complaints or requests, cited |
| Running cost and margin | 5 | Margins thin | Fine | Very high margin, near-zero marginal cost |

## Build round (Rounds 3 and 4)

| Criterion | Weight | What good looks like |
|-----------|-------:|----------------------|
| Core job works end to end | 25 | A stranger can arrive, do the main thing and get the result, with no hand-holding. |
| Product design and polish | 15 | Clear, fast, mobile-friendly, accessible, nothing looks unfinished. |
| Monetisation implemented | 10 | Pricing page, sensible limits, Stripe test-mode checkout working. |
| Code quality and tests | 10 | Readable, structured, tests for the core logic, passes lint. |
| Security and reliability | 10 | Input validated, secrets handled properly, sensible errors, rate limiting. |
| Landing page and copy | 10 | Says what it does in one line, honest, no buzzwords, decent SEO basics. |
| Real-world signal | 10 | Waitlist sign-ups, clicks or feedback from real people during the test window. |
| Deployability | 5 | Runs from the README in under 10 minutes, with `.env.example`. |
| Honest BUILD_NOTES | 5 | Says exactly what is real, mocked and broken. |

A build that claims something works when it doesn't loses all marks for that criterion and the honesty marks.
