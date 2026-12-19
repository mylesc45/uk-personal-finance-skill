# FIRE UK — Financial Independence, Retire Early

FIRE in the UK uses the same idea as everywhere (save a high share of income, invest it, live off the portfolio) but the UK tax system adds a structural constraint: **pensions are locked until the normal minimum pension age** (55, rising to 57 on 6 April 2028), and the State Pension doesn't start until 66–68. Early retirees need a plan for each phase. Figures in `00-figures.md`.

## Flavours

| Type | Meaning |
|---|---|
| **Lean FIRE** | Independence on a frugal budget (roughly RLS Minimum–Moderate) |
| **FIRE** | Independence on a typical middle-income lifestyle |
| **Fat FIRE** | Independence on a high-spend lifestyle (RLS Comfortable and above) |
| **Coast FIRE** | Enough invested already that, with no further contributions, it grows to the full FIRE number by a target age; you only need to earn current spending |
| **Barista FIRE** | Part-time or lower-stress work covers some spending; the portfolio covers the rest |

## The UK three-phase model

| Phase | Ages (typical) | Funded by | Tax notes |
|---|---|---|---|
| **1. Bridge** | FIRE date → pension access (57 from 2028) | Stocks & shares ISA, GIA, cash | ISA withdrawals tax-free. GIA uses CGT exempt amount, dividend allowance, PSA. Low or no taxable income → personal allowance is free to use (see below). |
| **2. Private pension** | 57 → State Pension age | DC pension drawdown + remaining ISA | 25% tax-free cash; fill personal allowance and basic-rate band efficiently. |
| **3. State Pension** | SPA (66–68) onward | State Pension + pension + ISA | State Pension fills (almost all of) the personal allowance; private income taxed from first pound. |

## FIRE number

**Simple:** FIRE number = annual spending × multiple (25× at 4%, ~28.6× at 3.5%, ~33× at 3%). Early retirees with 40–50-year horizons usually plan at **3–3.5%** and stay flexible.

**Better (state-pension aware):** split the target into pieces:
1. **Bridge pot (ISA/GIA):** funds full spending from FIRE date to pension access age.
2. **Long-term pot (pension + leftover ISA):** funds spending from pension age, minus State Pension once it starts.

### Bridge pot sizing
Present value of spending until access age (paid at start of each year):

Bridge = S × [1 − (1 + r)^−n] ÷ r × (1 + r)

where S = annual spending, r = real return on the bridge pot, n = years.
Example: retire at 45, access at 57 (n = 12), spending £30,000, real return 3% → **≈ £308,000**. At 0% real return it's simply S × n = £360,000.

### Long-term pot sizing
- From 57 to SPA: full spending from the pot.
- From SPA: spending minus State Pension.
- Simplest approach: size the pension so that at 57 it supports (spending − State Pension) at your withdrawal rate, plus a "pre-SPA top-up" of (State Pension × years from 57 to SPA).
- Example: spending £30,000, single full State Pension £13,036 from 67 → long-run gap £16,964 → £485,000 at 3.5%, plus 10 years × £13,036 ≈ £130,000 top-up → ≈ £615,000 at 57 (in today's money).
- A pension accumulated earlier keeps growing untouched during the bridge. Work out the amount needed *now* by discounting: Pot now = Pot at 57 ÷ (1 + r)^(years to 57).

### Coast FIRE
Coast number today = FIRE number ÷ (1 + r)^n, where n = years until you'd stop working.
Example: £750,000 target in 25 years at 4% real → **≈ £281,000** invested today.

## Accumulation: pension vs ISA split

Default for most UK FIRE seekers: **pension first for tax relief, ISA second for access — sized to the bridge.**

1. Always take the full employer match; use salary sacrifice if offered.
2. Use pension contributions to stay out of the 60% band (£100k–£125,140) and HICBC zone (£60k–£80k) — these are the highest-return moves available.
3. Higher-rate taxpayers: pension relief at 40%+ and likely 20% (or less) on withdrawal is a large, reliable edge. Lean pension-heavy, but ensure the ISA bridge is fully funded by the FIRE date.
4. Basic-rate taxpayers: the edge is smaller (25% tax-free cash, PA in retirement); split more evenly, or ISA-heavy if retiring very early.
5. Once ISA (£20k each) and sensible pension levels are used, a GIA fills the gap.
6. Couples: two ISA allowances, two pension annual allowances, two personal allowances in retirement. Balance assets between partners.

**Pension age check:** the NMPA is 57 from April 2028 and may be linked to SPA − 10 in future. Build plans on 57 and treat a lower protected age as a bonus.

## Drawdown: tax-efficient order

There's no single optimal order; the principle is to **use every allowance every year** and **keep taxable income low and even**.

**During the bridge (no earnings):**
- Each year, you have a personal allowance going spare. Options:
  - If aged 57+: withdraw pension up to the personal allowance tax-free (plus 25% tax-free element). Before then you can't.
  - Realise GIA gains up to the £3,000 CGT exemption; bed-and-ISA.
  - Use the starting rate for savings (£5,000) + PSA (£1,000) on cash interest — with no other income, up to £18,570 of interest is tax-free.
  - Dividends: £500 allowance; then 10.75% within basic band.
- Draw ISA to cover the rest.

**From pension access:**
- Phase tax-free cash (crystallise gradually: each withdrawal 25% tax-free) rather than taking 25% at once, unless there's a specific use for the lump sum.
- Fill the personal allowance (and possibly the basic-rate band) with pension income each year — "pension smoothing" — to avoid large taxable withdrawals later when State Pension also arrives.
- Avoid triggering MPAA if still contributing (e.g. part-time work) — tax-free cash alone doesn't trigger it.

**IHT change from April 2027:** unused pensions now count toward the estate. The old advice "spend ISA first, leave the pension to heirs" is weaker for people whose estates exceed IHT thresholds. Drawing pension income within low tax bands (and gifting out of surplus income if desired) may now make more sense.

## Managing risk in a 40–50-year retirement

- **Sequence of returns risk** is the main threat. Mitigate with:
  - A **cash buffer** of 1–3 years' spending at the start (cash ISA, money market fund).
  - **Flexible spending:** guardrails (e.g. Guyton-Klinger: cut withdrawals ~10% after bad years when the withdrawal rate drifts above a ceiling; raise them after good years).
  - **Variable percentage withdrawal** or "floor and upside": guaranteed floor (State Pension, annuity later) covers essentials; portfolio funds the extras.
- **Asset allocation:** mostly global equities for growth; bonds/gilts and cash for stability. Home bias to UK equities reduces diversification.
- **Inflation:** use real-return assumptions; consider index-linked gilts or an inflation-linked annuity later for the floor.
- **State Pension risk:** future SPA rises and triple-lock changes are possible. Model a later SPA (68) and a lower real State Pension as a stress test.
- **Keep NI records going:** early retirees lose NI years. Check the forecast; consider voluntary Class 3 or Class 2 (if eligible) to reach 35 years — often excellent value.
- **Health, care and long life:** plan to 95+; keep property or a reserve as a late-life care backstop.

## Practical checklist for a UK FIRE plan

1. Annual spending now and in retirement (by phase).
2. FIRE date, pension access age (57), State Pension age and forecast (both partners).
3. Bridge pot needed (ISA/GIA) vs current trajectory.
4. Pension pot needed at 57 vs current trajectory.
5. Savings rate and contribution split (pension/ISA/GIA) to hit both.
6. Withdrawal rate, cash buffer and guardrails.
7. Tax plan per year of drawdown (allowances used, bands filled).
8. NI gaps plan.
9. Stress tests: −30% market in year 1, SPA at 68, 1% lower real returns, one partner dies early, care costs.
10. Review annually and after every Budget.

## UK FIRE resources
- Monevator (UK investing and FIRE blog; safe withdrawal rate series)
- r/FIREUK and r/UKPersonalFinance (community wikis and flowcharts)
- MoneySavingExpert forum (Savings & Investments, Pensions boards)
- Pensions UK Retirement Living Standards
- gov.uk State Pension forecast and NI record
