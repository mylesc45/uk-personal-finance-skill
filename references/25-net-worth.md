# Tracking net worth

Net worth is the single best scorecard for long-term progress. It's built into the monthly tracker (`templates/tracker.csv`) and dashboard (`templates/dashboard.html`); see `workflows/06-monthly-tracking.md`.

## 1. Definition
**Net worth = everything you own − everything you owe.**

Track four views (each answers a different question):

| View | Formula | Answers |
|---|---|---|
| **Total net worth** | All assets − all liabilities | Overall wealth |
| **Net worth excluding home** | Total − (home value − mortgage) | Wealth that can fund goals/retirement without selling your home |
| **Liquid net worth** | Cash + ISAs + GIAs + other accessible investments − unsecured debt | What you could access within weeks |
| **Investable assets** | Pensions + ISAs + GIAs + cash beyond the emergency fund | What's working towards financial independence |

Plus the **FI ratio** (financial independence progress): investable assets ÷ FIRE number (`09-fire-uk.md`). E.g. £150k ÷ £750k = 20% of the way.

## 2. What to include, and how to value it

| Item | Include? | Valuation |
|---|---|---|
| Current and savings accounts, cash ISAs, Premium Bonds | Yes | Balance on the tracking date |
| Stocks & shares ISA, LISA, GIA | Yes | Market value on the tracking date |
| Workplace pensions and SIPPs (DC) | Yes | Pot value (record separately: it's locked until 57) |
| Defined benefit pensions | Optional, track separately | Use the transfer value (CETV) if known, or annual pension × ~20–25 as a rough equivalent; or exclude and note the guaranteed income |
| State Pension | No (track the forecast separately) | — |
| Home | Yes, but track separately | Conservative estimate: recent sold prices nearby or an online estimate minus ~5%. Update quarterly or annually, not monthly |
| Other property (buy-to-let) | Yes | Market value minus estimated selling costs and CGT if you want a "realisable" view |
| Share scheme holdings (vested) | Yes | Market value; unvested RSUs/options: exclude or track separately (they may never vest/pay out) |
| Business ownership | Optional | Conservative valuation; often excluded |
| Car | Optional (most trackers exclude) | If included, use realistic trade-in value and depreciate monthly; the finance owed must be included as a liability either way |
| Personal possessions | No | Not realistically saleable at meaningful value |
| Crypto | Yes, but flag | Market value; highly volatile |
| Money owed to you | Only if certain | — |
| Expected inheritance | **No** | Never count until received |

**Liabilities (always include):** mortgage balance, Help to Buy equity loan (the percentage × current home value), car finance (settlement figure, including any balloon), credit cards (statement balance), loans, overdraft, BNPL, money owed to family, tax owed (e.g. self-assessment due). **Student loans (Plans 2/5):** optional; many track them separately because they behave like a graduate tax and are often never fully repaid.

## 3. Tracking rules
- **Same day each month** (e.g. the check-in day, a few days after payday), same method every time.
- **Monthly** for cash, investments, pensions and debts; **quarterly/annually** for the home and other property.
- **Record, don't react:** investment values swing; focus on the 12-month trend and on what you control (contributions, debt reduction, spending).
- **Couples:** track individual and household views. Individual matters for tax (pensions, ISAs) and for unmarried couples' protection.
- Use **real (inflation-adjusted) terms** for long-term comparisons: a 3% rise in nominal net worth with 3.6% inflation is a small real fall.

## 4. Analysing the change
Break the monthly change into:
1. **Contributions** (money you saved/invested + debt principal repaid),
2. **Market movement** (investment/pension growth or falls, property revaluation),
3. **Other** (new debt, withdrawals, one-offs).

Change in net worth = contributions + market movement + other. Contributions are what you control; market movement averages out.

**Useful ratios:**
- **Savings rate** (from the tracker).
- **Debt-to-asset ratio** = liabilities ÷ assets.
- **Liquid months** = liquid net worth ÷ monthly essential spend.
- **Pension vs ISA split** (accessibility before pension age; important for FIRE).
- **Asset mix** (cash / investments / pensions / property): very cash-heavy for a long horizon or very property-heavy (illiquid) are both worth discussing.

## 5. Benchmarks (use gently)
UK household wealth data (ONS Wealth and Assets Survey) is household-level, includes pensions and property, and is several years old:
- Median household wealth in Great Britain: **£293,700** (April 2020 – March 2022).
- By age of household head (2016–2020 data): roughly £364,000 for 45–54 and £575,000 for 55–64; wealth peaks around 60–64 and then falls as people draw on it.

Comparisons can motivate or discourage; the most useful benchmark is **your own trend** and **your goals** (FI ratio, retirement pot projection, debt-free date).

Rough age-based pension pot rules of thumb (total pension wealth vs salary, for a moderate retirement target): ~1× salary by mid-30s, 3× by mid-40s, 5× by mid-50s. Use `08-retirement-numbers.md` for a proper projection.

## 6. Net worth milestones (examples to celebrate)
- Net worth turns positive (often after clearing graduate-era debt).
- £10k, £50k, £100k (the "first £100k" is usually the hardest; compounding helps more after).
- Liquid net worth covers 6 months of essentials.
- Unsecured debt-free.
- 25% / 50% / 100% FI ratio.
- Mortgage-free.

## 7. In the tracker and dashboard
`templates/tracker.csv` columns used: `cash_accessible`, `investments`, `pensions`, `property_value`, `other_assets`, `mortgage_balance`, `unsecured_debt`, `other_liabilities`, `net_worth`, `net_worth_ex_home`, `liquid_net_worth`, `investable_assets`, `fi_ratio_pct`, `nw_change_contributions`, `nw_change_market`.

Dashboard: KPI row (net worth, liquid net worth, FI ratio when provided) and Chart 3 (assets stacked vs liabilities with the net worth line).

## Output pattern for net worth questions
1. Build the balance sheet (assets and liabilities table, with valuation method).
2. Four views + FI ratio.
3. Change since last snapshot split into contributions vs market vs other.
4. Asset mix observations and one or two actions.
