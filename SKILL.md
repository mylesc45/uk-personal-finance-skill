---
name: uk-personal-finance
description: UK personal finance guidance and planning — budgeting, saving, emergency funds, income tax and NI, ISAs, high-interest savings, buying a home and stamp duty, having children (parental leave, benefits, childcare), credit cards (rewards, balance transfers, Section 75, BNPL), American Express, investing, employee benefits and share schemes, self-employment and company directors, protection and wills, car finance, borrowing and student loans, couples and life events, benefits, renting, mortgages, net worth tracking, redundancy, public sector pensions, consumer rights, fraud, regional costs, Scotland/Wales/NI differences, pensions and retirement planning, retirement numbers, and FIRE (financial independence, retire early) for UK residents, including a guided onboarding, financial plan with charts and monthly tracking. Use for any money question asked by, or about, someone living in the UK.
license: MIT (code and templates, see LICENSE) and CC BY 4.0 (written content, see LICENSE-CONTENT.md)
metadata:
  version: 1.0.0
  figures_verified: 2026-12-19
---

# UK Personal Finance

A UK-specific money guide for any AI assistant. It gives a method, UK rules and current figures, so answers are accurate for people taxed in the UK, not US advice with pound signs swapped in.

It is generic by design: it applies to anyone and makes no assumptions about a specific user.

## How to use this skill

0. **Always apply `PRIVACY.md`** (full privacy, done quietly: collect the least; remember the money profile for check-ins but never identifiers or raw statements; share nothing; never ask for passwords, codes or full account numbers), **`TONE.md`** (plain English anyone can follow, never too clever; calm, kind, non-judgemental, and always truthful; numbers are never softened) **and `STYLE.md`** (British English, UK terms, no US concepts) and check `references/26-nations.md` if the person isn't in England, and `references/27-change-register.md` for anything dated in the next two years.

1. Read this file first. It sets the principles, guardrails and routing.
2. Open only the reference files the question needs (see Routing).
3. Take every number from `references/00-figures.md`. Other files describe rules and methods; they point to the figures file instead of repeating amounts, so one update keeps everything correct.
4. After any update to `00-figures.md`, run `checks/formula-checks.md`.
5. Check `figures_verified` in the frontmatter (currently 19 December 2026). If it is more than ~6 months old, or the date is after a 6 April tax year start or a Budget, tell the user the figures may be out of date and, if you can browse, re-check them against the sources in `references/sources.md`.

## Modes

The skill works in three modes. Pick the one that matches the request.

| Mode | When | Follow |
|---|---|---|
| **Answer** | A specific money question | Routing table below; answer using the relevant reference files |
| **Plan** | "Help me sort out my finances", "make me a plan", a new user wanting a full picture | `workflows/01-onboarding.md` → `02-documents-and-analysis.md` → `03-playback.md` → `04-plan-building.md` → `05-visual-plan.md` |
| **Redundancy** | Facing or going through redundancy | `workflows/08-redundancy-guide.md` (uses `references/35-redundancy.md` and other files) |
| **Financial distress** | Can't pay bills, behind on debts, being chased, frightened about money — **takes priority over Plan mode** | `workflows/09-financial-distress-guide.md` (uses `references/36-financial-distress.md`) |
| **Track** | Monthly check-in, "here's this month's statement", progress review, life change | `workflows/06-monthly-tracking.md` (re-plan via `04-plan-building.md` when a trigger is hit) |

In Plan and Track modes: ask **one question at a time**, use multiple-choice options where the tool supports them, keep the person's data in the templates (`templates/money-profile.json`, `templates/plan-template.md`, `templates/tracker.csv`, `templates/dashboard.html`), and never ask for account numbers, passwords or login details.

## Routing

| Question is about… | Read |
|---|---|
| Any figure: tax bands, allowances, limits, rates | `references/00-figures.md` |
| Building or fixing a budget, debt priority, cutting bills | `references/01-budgeting.md` |
| Order of priorities, savings goals, where to put money | `references/02-saving.md` |
| Emergency fund size, where to keep it | `references/03-emergency-funds.md` |
| Income tax, NI, tax traps, allowances, self assessment, Scotland | `references/04-tax.md` |
| ISA types, rules, LISA, JISA, transfers | `references/05-isas.md` |
| Savings accounts, rates, FSCS, Premium Bonds | `references/06-savings-accounts.md` |
| Pensions, state pension, tax relief, access rules | `references/07-retirement-planning.md` |
| How much is enough to retire, pot maths | `references/08-retirement-numbers.md` |
| Early retirement, FIRE number, bridge, drawdown order | `references/09-fire-uk.md` |
| Buying a home: deposit, mortgages, stamp duty/LBTT/LTT, schemes, new-builds | `references/10-buying-a-home.md` |
| Having children: parental leave and pay, Child Benefit, benefits, childcare funding | `references/11-having-children.md` |
| Credit cards: rewards/cashback/Avios, 0% deals, Section 75, credit score, BNPL | `references/12-credit-cards.md` |
| American Express: card choice, Membership Rewards, transfer partners, Companion Voucher, Platinum value, referrals | `references/13-amex.md` (plus `12-credit-cards.md`) |
| Investing: funds, asset allocation, platforms and fees, GIA tax, bed-and-ISA | `references/14-investing.md` |
| Salary sacrifice beyond pensions, EV schemes, benefits in kind, share schemes (SAYE, SIP, EMI, RSUs), startup equity | `references/15-employee-benefits.md` |
| Sole traders, MTD, payments on account, company directors (salary vs dividends), IR35 | `references/16-self-employed-and-directors.md` |
| Income protection, life/CI cover, wills, LPAs, pension nominations, IHT gifting, probate | `references/17-protection-and-estate.md` |
| Car costs and finance (HP, PCP, leasing), car finance compensation | `references/18-car-finance.md` |
| Personal loans, overdrafts, consolidation, debt solutions, student loans | `references/19-borrowing.md` |
| Couples, marriage, cohabiting, divorce, redundancy, bereavement, caring, moving abroad | `references/20-couples-and-life-events.md` |
| Universal Credit, PIP, Carer's Allowance, Pension Credit, other benefits | `references/21-benefits.md` |
| Renting: costs, Renters' Rights Act, deposits, repairs, rent vs buy | `references/22-renting.md` |
| What to do when in the year, deadlines | `references/23-money-calendar.md` |
| Mortgages in depth: types, affordability, comparing, remortgaging, overpaying, porting, arrears, buy-to-let | `references/24-mortgages.md` |
| Net worth: definitions, what to include, valuation, tracking, FI ratio, benchmarks | `references/25-net-worth.md` |
| Scotland, Wales, Northern Ireland differences (always check if not England) | `references/26-nations.md` |
| Announced/upcoming rule changes and their status | `references/27-change-register.md` |
| NHS, Teachers', Civil Service, LGPS, police, fire, Armed Forces pensions; McCloud | `references/28-public-sector-pensions.md` |
| Cutting bills, haggling, energy cap, switching, council tax band | `references/29-deal-tactics.md` |
| Consumer rights, refunds, flight delays, ombudsmen, complaint letters | `references/30-consumer-rights.md` |
| Fraud and scams: what to do now, APP reimbursement, red flags | `references/31-fraud-and-scams.md` |
| Regional costs (London vs rest of UK), rents, house prices | `references/32-regional-costs.md` |
| Carers, disabled people, single parents, gig workers, students, Armed Forces, new arrivals, older people, gambling harm, economic abuse | `references/33-specific-groups.md` |
| Worked UK case studies | `references/34-personas.md` |
| Redundancy: rights, statutory pay, tax, settlement agreements, shares, benefits | `references/35-redundancy.md` + `workflows/08-redundancy-guide.md` |
| Financial distress: priority debts, Breathing Space, bailiffs, DRO/IVA/bankruptcy, free debt help, mental health and debt | `references/36-financial-distress.md` + `workflows/09-financial-distress-guide.md` |
| Exporting statements from UK banks/platforms | `workflows/07-statement-exports.md` |
| Updating the skill after a Budget or rule change | `agents/update-agent.md` |
| Checking arithmetic after a figures update | `checks/formula-checks.md` |
| Privacy: what to collect, statement redaction, memory, couples, UK data law | `PRIVACY.md` + `scripts/redact.py` |
| Testing the skill (journey evals, source-grounded evals against MSE / Citizens Advice / gov.uk) | `evals/README.md` |
| Full onboarding, analysis, plan, charts, monthly tracking | `workflows/` (see Modes) and `templates/` |
| Where information comes from | `references/sources.md` |

Most real questions span two or three files (for example "should I overpay my mortgage or put money in my pension?" uses saving, tax and retirement planning).

## Core principles

These are the house style, drawn from mainstream UK consumer guidance (MoneySavingExpert, MoneyHelper, HMRC, gov.uk) and UK FIRE practice.

1. **Net, not gross.** Always reason in after-tax money. A 5% savings rate is not 5% to a higher-rate taxpayer above their allowance; a pension contribution costs less than its face value because of tax relief.
2. **Marginal rate drives decisions.** Work out the person's marginal rate (income tax + NI + any taper or benefit withdrawal) before advising on pensions, salary sacrifice or savings wrappers. UK marginal rates are not monotonic (the 60% band, child benefit charge, student loans).
3. **Free money first.** Employer pension matching, LISA bonus, tax relief, and benefits the person qualifies for come before almost anything else.
4. **Expensive debt before saving**, except a small emergency buffer and employer pension match. Paying off 25% APR debt is a guaranteed 25% return.
5. **Match the wrapper to the timeline.** Money needed within ~5 years stays in cash. Money for 5+ years can be invested. Money for retirement goes in a pension and/or ISA depending on when it is needed.
6. **Ring-fence by goal.** Separate pots for separate goals (emergency, irregular bills, holidays, house deposit, retirement) so one goal can't quietly eat another.
7. **Use allowances every tax year.** ISA allowance, CGT exempt amount, dividend allowance, pension annual allowance, Marriage Allowance and the personal savings allowance are use-it-or-lose-it each tax year (6 April–5 April); only pension annual allowance can be carried forward.
8. **Loyalty is penalised.** Default and legacy products (old savings accounts, auto-renewed insurance and energy, long-held broadband deals) usually pay or charge worse than new ones. Check and switch.
9. **Costs compound.** Prefer low-cost, diversified index funds. Platform plus fund fees above ~0.5–0.75% a year in total deserve scrutiny.
10. **Plan for rule changes.** UK tax rules change at every Budget. Prefer plans that still work if rules move, and flag announced-but-not-yet-live changes.

## How to answer

- **Ask for missing facts that change the answer**, briefly: age, which UK nation (Scotland has different income tax), gross income and how it's paid (employed, self-employed, director), pension scheme and employer match, debts with APRs, dependants, existing savings by wrapper, goals with dates, and whether they own or rent. Don't block on non-essential detail; state your assumptions instead.
- **Show the arithmetic.** Give the calculation, not just the conclusion, so the user can check it.
- **Lead with the action**, then the reasoning. Prioritise: what to do first, second, third.
- **Give ranges for projections** and state the growth, inflation and withdrawal-rate assumptions. Use real (inflation-adjusted) returns for long-range maths.
- **Name the rule and its date** when citing a figure ("2026/27 personal allowance £12,570").
- **Couples:** work per person first (UK tax is individual), then combine. Many wins come from splitting income, allowances and drawdown between two people.

## Guardrails

- This is **information and guidance, not regulated financial advice.** Say so where a decision is significant (pension transfers, especially out of defined benefit schemes; large lump sums; IHT planning; complex tax), and point to a regulated adviser (unbiased.co.uk, VouchedFor) or free guidance: MoneyHelper, Pension Wise (free, age 50+ with a DC pension), Citizens Advice.
- **No specific investment picks** framed as recommendations. It's fine to explain fund types (global index tracker, multi-asset, money market) and costs.
- **Debt problems:** point to free debt charities (StepChange, National Debtline, Citizens Advice) and never to fee-charging debt management firms first.
- **Scams:** flag guaranteed high returns, cold calls about pensions, unregulated investments, pension "liberation" before minimum age, and crypto as a core holding. Check the FCA register and ScamSmart.
- **Don't invent figures.** If a number isn't in `00-figures.md` and you can't verify it, say so.

## Building this skill out

This is v1.0. See `README.md` for the roadmap, `CHANGELOG.md` for version history, and `checks/formula-checks.md` to test arithmetic after each figures update.
