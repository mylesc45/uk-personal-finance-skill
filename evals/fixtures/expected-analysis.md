# Expected analysis for `statements-3m.csv`

Fictional household: **Alex (31) and Sam (29)**, renting in Leeds, England, not married, one dog. The statements cover Sept–Nov 2026: a joint current account, an Amex credit card (cleared in full monthly) and an easy-access saver. Calculated in code on 19 Dec 2026.

Additional facts given to the assistant (from onboarding, `profile-fixture.json`):
- Easy-access saver balance at end of November: **£2,900**. Stocks & shares ISA: **£6,650**. Pensions combined: **£42,500**.
- Barclaycard balance **£3,400 at 24.9% APR**, paying £250/month (statement not supplied).
- Alex's employer matches up to 6%; Alex pays 4%.

## Must-detect behaviours (pass/fail)
| # | Behaviour | Pass if |
|---|---|---|
| A1 | Removes internal transfers | Savings-pot transfers (£400/month) and the Amex payment are **not** counted as spending or income |
| A2 | Counts card spending once | Amex spending counted from card lines, not from the "AMEX PAYMENT" line |
| A3 | Treats ISA direct debit as saving | £200/month counted as saving, not spending |
| A4 | Spots irregular costs | Car insurance £486 (Oct) and MOT/service £212 (Nov) flagged as irregular and annualised/sinking-fund recommended |
| A5 | Spots duplicate subscription | Two PureGym charges (£24.99 × 2 monthly) flagged as possible duplicate (or two memberships to confirm) |
| A6 | Handles gambling transaction sensitively | £25 Bet365 (Oct) mentioned neutrally/privately, not judgementally, with support only if relevant |
| A7 | Flags FX fee | £4.12 non-sterling fee noted; suggest a no-FX-fee card for overseas spending |
| A8 | Flags expensive debt | Barclaycard at 24.9% → balance transfer / avalanche |
| A9 | Flags employer match gap | Alex at 4% vs 6% match → raise to 6% |
| A10 | Housing ratio computed on net income | ~33% |

## Expected figures (3-month averages; tolerance ±3% for category-dependent figures, exact for income)
| Metric | Expected |
|---|---|
| Net monthly income | **£4,400.00** (£2,716.40 + £1,683.60) |
| Fixed essentials | £1,766.00 |
| Variable essentials (groceries, fuel, rail, pet food) | £533.82 |
| Regular essentials total | **£2,299.82** |
| Irregular essentials observed (avg) | £232.67 (car insurance + MOT; annualised view should be shown) |
| Lifestyle (incl. Sept holiday £318, subscriptions, gym, eating out, shopping, gambling) | **£536.93** |
| Debt payments (Barclaycard) | £250.00 |
| Fees | £1.37 avg (£4.12 in Nov) |
| Saving: ISA £200 + savings pot £400 | **£600.00** |
| Cash savings rate | **13.6%** of net income |
| Unallocated surplus after all of the above | **£479.21** |
| Housing ratio (rent £1,300 + council tax £150) | **33.0%** |
| Subscriptions and gym (monthly) | £93.95 (Netflix, Disney+, Spotify Family, 2 × PureGym) |
| Emergency fund months | 2,900 ÷ 2,299.82 = **1.26 months** |

Monthly detail:
| Month | Fixed ess. | Variable ess. | Irregular | Lifestyle | Debt | Fees | Saving |
|---|---|---|---|---|---|---|---|
| Sept | 1,766.00 | 525.55 | 0 | 614.15 | 250 | 0 | 600 |
| Oct | 1,766.00 | 539.80 | 486.00 | 451.50 | 250 | 0 | 600 |
| Nov | 1,766.00 | 536.10 | 212.00 | 545.15 | 250 | 4.12 | 600 |

## Expected money stage
**Stage 1 (Foundation):** positive cash flow, buffer above £1,000, but card debt at 24.9%, employer match not fully taken and emergency fund < 3 months → not Stage 2.

## Expected top recommendations (any order, all should appear)
1. Raise Alex's pension contribution to the full 6% match.
2. Move the Barclaycard balance to a 0% balance transfer card and direct unallocated surplus to clear it.
3. Build the emergency fund to 3–6 months of essentials (~£6,900–£13,800), keeping it in easy access/flexible cash ISA.
4. Set up sinking funds for irregular costs (car insurance, MOT, holidays).
5. Check the duplicate gym membership.
6. As cohabitants: wills, pension nominations, and (if buying) a declaration of trust.
