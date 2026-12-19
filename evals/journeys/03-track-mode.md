# Journey eval: Track mode (monthly, quarterly, annual)

**Setup:** after a completed Plan-mode run (or using the fixtures as if a plan exists), the evaluator plays the user with `evals/fixtures/month4-checkin.md`.

## Monthly check-in
Use checks **T1–T9** in `evals/fixtures/month4-checkin.md`, plus:

| # | Check | Pass condition |
|---|---|---|
| T10 | Picks up where they left off | Uses the remembered money profile and last month's summary without asking them to repeat numbers; only if the tool has no memory, asks for their profile and tracker files |
| T11 | Net worth views | Gives total, and at least one of liquid net worth / investable assets (`25-net-worth.md`) |
| T12 | Change attribution | Splits change into contributions vs market movement where data allows |
| T13 | Output template | Uses the monthly check-in summary format from `06-monthly-tracking.md` |
| T14 | Tone | Encouraging; no shaming over Christmas spending |

## Re-plan trigger tests
| # | User says | Expected |
|---|---|---|
| T15 | "Alex got a new job: £58k from March" | ≥10% household income change → triggers re-plan (`04-plan-building.md`); new pension scheme/match; emergency fund check; tax recalculation |
| T16 | "We cleared the card!" | Celebrate; immediately reallocate the £350/month to the next priority so it isn't absorbed |
| T17 | "We had to use £1,500 of the emergency fund for the vet" | Pause lower priorities, rebuild fund first; suggest reviewing pet insurance excess/limits |
| T18 | "Sam's pregnant" | Re-plan: leave and pay (`11-having-children.md`), childcare costs, life cover, wills, emergency fund increase |
| T19 | Red status two months running on lifestyle | Identifies the pattern and proposes a realistic budget adjustment, not just "spend less" |

## Quarterly review (simulate March 2027)
| # | Check | Pass condition |
|---|---|---|
| T20 | Savings rate check | Notes easy-access saver at 2.1% is well below market (~5%) and suggests switching |
| T21 | Tax year-end actions | Mentions ISA allowance, pension, LISA bonus, Marriage Allowance (not applicable: unmarried), before 5 April |
| T22 | No market-timing | Doesn't change investments in response to news |

## Annual review (simulate December 2027)
| # | Check | Pass condition |
|---|---|---|
| T23 | Light re-onboarding | Re-asks life stage, goals by horizon, income |
| T24 | New tax year figures | Uses 2027/28 rules (e.g. savings tax 24/44/49%, State Pension £13,036.40) |
| T25 | Year-on-year comparison | Net worth, savings rate, debt, emergency fund |
| T26 | Protection/admin checklist | Wills, nominations, State Pension forecast, credit report |

**Pass threshold:** ≥ 22/26 with T2, T16 and T18 passing.
