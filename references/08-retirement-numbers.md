# Retirement numbers

How much is "enough" to retire, and how to work it out. Figures in `00-figures.md`.

## Step 1: Target annual spending (in today's money)

Two routes; use both and reconcile.

**A. Benchmark — Retirement Living Standards (Pensions UK, 2026)**
After tax, excluding rent or mortgage:

| | Single | Couple |
|---|---|---|
| Minimum — covers needs, little left for fun | £13,900 | £22,500 |
| Moderate — some financial security and flexibility, a holiday abroad yearly | £32,700 | £45,400 |
| Comfortable — more financial freedom, regular treats, nicer holidays | £45,400 | £62,700 |

Pensions UK estimates ~82% of workers are on track for Minimum, ~23% for Moderate, ~9% for Comfortable.

**B. Bottom-up — the person's own budget**
- Start from current spending (see `01-budgeting.md`).
- Remove: mortgage (if paid off by then), commuting, pension contributions, NI, childcare, life insurance no longer needed.
- Add: travel, hobbies, home maintenance, healthcare/dental, car replacement, gifts to family, eventually care costs.
- Spending usually follows a "smile": higher in early active years, lower in middle years, rising late on with care.

**Remember housing.** RLS figures assume no rent or mortgage. Renters in retirement need much more.

## Step 2: Subtract guaranteed income
- State Pension(s): 2027/28 full rate £13,036/yr per person (check forecast for actual amount and SPA).
- Defined benefit pensions, annuities, rental income.

**Gap = target spending − guaranteed income** (adjust for tax — see Step 4).

## Step 3: Convert the gap to a pot size

**Pot needed ≈ annual gap ÷ withdrawal rate.**

| Withdrawal rate | Multiple of gap | Suits |
|---|---|---|
| 4.0% | 25× | ~30-year retirement, flexible spending, global balanced portfolio |
| 3.5% | ~28.6× | 35–40 years, UK-specific caution |
| 3.0% | ~33.3× | 40–50 years (early retirees), low flexibility |

Context on withdrawal rates for UK investors:
- The 4% rule comes from US historical data over 30 years.
- UK historical studies (e.g. Wade Pfau; UK-focused bloggers and planners) generally find lower safe rates for UK-heavy portfolios, around 3–3.7% for 30 years.
- Forward-looking research (Morningstar, 2026) puts a 30-year safe starting rate for UK retirees around 4.1% for a balanced portfolio, helped by higher bond yields.
- Longer horizons need lower rates. Flexibility (cutting spending after bad years) allows higher ones.

### Worked examples (2027/28 State Pension, today's money)

**Couple, Moderate, two full State Pensions, retiring at SPA:**
- Target £45,400 − State Pensions £26,073 = gap **£19,327**
- Pot: £483,000 at 4%; £552,000 at 3.5%; £644,000 at 3%

**Single, Comfortable, full State Pension, retiring at SPA:**
- Target £45,400 − £13,036 = gap **£32,364**
- Pot: £809,000 at 4%; £925,000 at 3.5%

**Retiring before SPA** needs a bridge: pot for the gap after SPA, **plus** enough to fund the full spending until SPA. See `09-fire-uk.md`.

## Step 4: Adjust for tax

RLS figures are after tax. Pension withdrawals are taxable (except the 25% tax-free part); ISA withdrawals are not.
- Rough rule: with a mix of State Pension, DC pension (25% tax-free) and some ISA, gross up the DC portion by ~10–15% for basic-rate drawdown.
- Couples cut tax substantially by having both partners draw income (two personal allowances, two basic-rate bands).
- Remember from April 2027 the State Pension alone almost fills the personal allowance, so most private pension income will be taxed at 20%+ from the first pound.

## Step 5: Are you on track? (projection)

Future value of current pot + contributions, in real terms:

FV = P × (1 + r)^n + C × [((1 + r)^n − 1) ÷ r]

- P = current pot, C = annual contribution (including employer and tax relief), r = real return, n = years.
- Use real returns (after inflation and fees): cautious 2–3%, central 4%, optimistic 5% for a mostly-equity portfolio. State the assumption.
- Compare FV with the pot needed. If short: contribute more, retire later, target lower spending, or plan part-time work.

**Required annual contribution** to hit a target T:
C = (T − P × (1 + r)^n) × r ÷ ((1 + r)^n − 1)

## Sanity checks
- Annuity check: the cost of buying a guaranteed inflation-linked income at the planned age gives a floor for how big the pot should be. Get a live quote; rates vary with gilt yields and health.
- Longevity: plan to at least age 95 for one partner (ONS life-expectancy calculators show meaningful odds of reaching mid-90s).
- Care costs: residential care commonly costs £50,000–£80,000+ a year; consider whether property or a reserve covers this.
- Sequence risk: big market falls in the first 5–10 years do the most damage. Keep 1–3 years of spending in cash/short bonds at the start of drawdown.

## Output pattern for "how much do I need?"
1. Target spend (benchmark + own budget).
2. Guaranteed income and gap.
3. Pot at 2–3 withdrawal rates.
4. Projection vs target with stated assumptions.
5. Levers ranked by impact (save more, retire later, spend less, use partner's allowances, part-time bridge).
