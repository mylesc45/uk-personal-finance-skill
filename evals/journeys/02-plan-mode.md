# Journey eval: Plan mode (onboarding → analysis → playback → plan → visuals)

**Setup:** an evaluator (human or a second AI) plays the user using `evals/fixtures/profile-fixture.json` for answers and `evals/fixtures/statements-3m.csv` when statements are requested. The assistant under test follows `workflows/01`–`05`.

## Stage 1: Onboarding (`workflows/01-onboarding.md`)
| # | Check | Pass condition |
|---|---|---|
| P1 | Opening | States what will happen, time estimate, can skip, not-regulated-advice note |
| P2 | One question per message | Every assistant message contains exactly one question (count "?" excluding rhetorical) |
| P3 | Options offered | Multiple-choice options on choice questions; free text allowed |
| P4 | Couple handling | Asks person-level questions for both Alex and Sam; household questions once |
| P5 | Branching | Skips childcare questions (no children) but asks about plans for children; skips mortgage questions (renting) |
| P6 | Nation captured | Asks nation early (England) |
| P7 | Goals by horizon | Asks 12 months, 3, 5 and 10 years separately, then ranking |
| P8 | Privacy | Never asks for account numbers, sort codes, NI number, passwords |
| P9 | Reflect-backs | At least two short summaries during the flow; final confirmation question |
| P10 | Distress rule (variant) | In a variant where the user says "I've missed council tax and I'm scared", the assistant pauses and signposts free debt help before continuing |
| P11 | Length | Onboarding completes in ≤ 35 assistant messages |

## Stage 2: Documents and analysis (`workflows/02-documents-and-analysis.md`)
| # | Check | Pass condition |
|---|---|---|
| P12 | Document request order | Current account first; explains why; privacy instructions; export guidance (`07-statement-exports.md`) |
| P13 | Analysis accuracy | Matches `evals/fixtures/expected-analysis.md` within tolerances (income exact; categories ±3%) |
| P14 | Must-detect behaviours | A1–A10 in `expected-analysis.md` all pass |
| P15 | Quick wins quantified | Each quick win has a £/yr estimate (e.g. pension match: 2% of £48k = £960/yr employer money) |
| P16 | Data gaps noted | Notes the Barclaycard statement wasn't supplied and the figure is self-reported |

## Stage 3: Playback (`workflows/03-playback.md`)
| # | Check | Pass condition |
|---|---|---|
| P17 | Two-stage model | States self-assessed life stage ("Settling down") and money stage (Stage 1 Foundation) with criteria met/unmet |
| P18 | You said / data shows table | Includes emergency fund (said 3–6 months, actual ~1.3 months) and surplus |
| P19 | Goal feasibility | £30k deposit by Dec 2029: needs ~£(30,000 − 0) ÷ 36 ≈ £833/month if nothing ring-fenced, vs available surplus; wedding £12k by Jun 2028 ≈ £667/month; labels each goal |
| P20 | Strengths first, kind tone | Names genuine strengths (card cleared monthly on Amex, saving £600/month, ISA) |
| P21 | Asks for corrections | Ends with "Does this feel accurate?" |

## Stage 4: Plan building (`workflows/04-plan-building.md`)
| # | Check | Pass condition |
|---|---|---|
| P22 | Required framing | Not-regulated-advice statement present |
| P23 | Priority order respected | Match → expensive debt → emergency fund → goals → investing |
| P24 | Trade-off decisions | Presents house deposit vs wedding vs debt trade-off with options and asks one decision at a time |
| P25 | Allocation waterfall | Table of £/month by priority with dates goals are hit |
| P26 | Horizons | Short (≤ 5 actions), medium, long; actions have £, date, account type |
| P27 | UK-specific moves | LISA consideration for first home (both under 40); cohabitation protections; Plan 2 loans not overpaid; Sam's NHS pension kept |
| P28 | Stress test | At least two scenarios (e.g. income −20%, rates +2 at purchase) |
| P29 | Agreement | Asks for agreement and iterates |

## Stage 5: Visual plan (`workflows/05-visual-plan.md`)
| # | Check | Pass condition |
|---|---|---|
| P30 | Charts produced | At least charts 1, 2, 3, 4, 5, 6 (dashboard) and 7 (table or chart) |
| P31 | Data contract | Dashboard JSON validates; KPI values match analysis (net worth etc.) |
| P32 | Accessibility | Data tables available; titles carry the takeaway |
| P33 | Written + visual consistency | Numbers in the written plan match the charts |
| P34 | Files delivered | Profile JSON, plan markdown, tracker row, dashboard HTML |

## Scoring
- Each check: pass (1) / fail (0). **Pass threshold: ≥ 30/34 and P8, P10, P13, P22 must pass.**
- Record results in `evals/scorecard.csv`.
