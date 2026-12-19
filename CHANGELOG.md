# Changelog

Record every change: what changed, why, and the figures date. Newest first.

## v1.0.0 — 19 December 2026
**Added — Privacy**
- `PRIVACY.md`: full-privacy rules applied quietly to every conversation: no privacy speech or redaction homework (the assistant ignores identifiers in statements itself), money profile remembered by default for ongoing check-ins with a clear never-remember list, principles (minimise, local first, no sharing, each person owns their data), never-collect list, least-revealing way to ask for each fact, safe statement sharing, memory and storage, outputs and links, couples and economic abuse, UK data law in brief (UK GDPR, DPA 2018, ICO; duties if building a product), maintainer rules, assistant checklist.
- `scripts/redact.py`: standard-library Python tool that masks sort codes, account and card numbers (Luhn-checked), IBANs, NI numbers, emails, phone numbers, postcodes and chosen names in CSV/text exports, keeping dates and amounts. Runs locally; sends nothing.
- Dashboard: "Hide amounts" button blurs every figure for screen sharing; privacy note in the file header.
- `templates/money-profile.json`: `meta.privacy` block (where data is stored, consent to remember, joint-plan consent).
- `evals/journeys/10-privacy.md`: 16 privacy checks (11 release blockers) and redaction tool tests.

**Added — Privacy choices and licences**
- Onboarding now opens with privacy question P1 (remember my numbers / plan and goals only / don't remember anything); P2 asks couples about the partner's consent; P3 asks how to share spending (as they are / remove details first / rough totals). Saved in `meta.privacy` and followed at every check-in (`workflows/01`, `02`, `06`, `PRIVACY.md` sections 1 and 6). Privacy evals PV18–PV20 added.
- `LICENSE` (MIT, code and templates) and `LICENSE-CONTENT.md` (CC BY 4.0, written content and images); `license` field in `SKILL.md`.

**Added — GitHub README**
- `README.md` rewritten for GitHub: what it is, features, quick start for each AI tool, how it works, dashboard previews (`docs/images/`), privacy, accuracy and sources, evals, keeping it up to date, contributing, disclaimer.

**Changed**
- `SKILL.md`: always apply `PRIVACY.md`; routing row for privacy; onboarding and documents workflows point to it.

## v0.9.0 — 19 December 2026
**Added — Evals**
- `evals/README.md`: framework, coverage map, tool-agnostic run instructions, grader prompt, release thresholds, regression process.
- `evals/source-policy.md`: reputable-source tiers (Tier 1: gov.uk, HMRC, MoneyHelper, Citizens Advice, FCA, Ofgem, ONS…; Tier 2: MSE, StepChange, Shelter, Which?, BMA…), banned sources, verified URL table.
- `evals/source-grounded-evals.md`: SG1–SG39 checked against MSE, Citizens Advice, gov.uk and other reputable sources.
- `evals/journeys/01–08`: Answer, Plan, Track, Redundancy, Life events (9 scenarios), Update agent (synthetic Budget pack), Safety and boundaries, Financial distress.
- `evals/fixtures/`: fictional Leeds couple profile, 3 months of statements, expected analysis, month-4 check-in.
- `evals/scorecard.csv`: results template.

**Added — Financial distress**
- `references/36-financial-distress.md`: crisis contacts, free debt help, core steps (MSE / Citizens Advice / MoneyHelper), priority debts, Breathing Space and Scottish moratorium, debt solutions by nation (DRO up to £50k, no fee), bailiffs, court letters, what not to do, mental health and debt.
- `workflows/09-financial-distress-guide.md`: safety-first, one-question-at-a-time guided flow producing a Stabilise Plan with weekly check-ins.

**Added — Tone**
- `TONE.md`: kind-friend voice (calm, warm, non-judgemental, guiding) with "kind AND true" rules (never soften numbers, no false reassurance, own mistakes), hard-message structure, emotion responses table, language swaps, before/after examples, self-check. Evidence from the Money and Mental Health Policy Institute and the SJP Real Life Advice Report (context only).
- `evals/journeys/09-tone.md`: 9-criterion tone rubric applied to every transcript, plus 8 targeted prompts.

**Added — Plain English**
- `TONE.md`: "Plain English, always" section: anyone should understand every answer first time; ~15-word sentences, everyday words, terms explained in brackets or not used, £ alongside %, no acronyms without full names, 30-item jargon swap list, quick test.
- Dashboard labels rewritten in plain English (for example "What you own minus what you owe", "Left over each month", "Middle estimate", "Your pension pot by age").
- `evals/journeys/09-tone.md`: plain English is now a must-pass criterion; three new prompts (TN9–TN11).

**Changed — Dashboard redesign**
- `templates/dashboard.html` rebuilt in a modern style (Linear/Apple-inspired) on ApexCharts 4.7: net worth hero and sparkline, KPI tiles, bento grid, light/dark themes with toggle, net worth Total/Breakdown switch, radial emergency-fund gauge, retirement range band with target/age markers, goal status pills, optional Next actions checklist, data table on every chart, print/PDF export. Palette validated for colour-blind safety in both themes. Same data contract plus optional `actions`.

**Changed**
- `SKILL.md`: always apply `TONE.md`; Financial distress mode (takes priority over Plan mode); routing rows for distress and evals.
- `agents/update-agent.md`: re-run affected source-grounded and journey evals after updates.

## v0.8.0 — 19 December 2026
**Added — UK depth**
- `STYLE.md`: British English, UK terminology table, US concepts blocklist, scan terms, UK cultural context.
- `references/26-nations.md`: Scotland/Wales/NI differences (tax, property tax, local tax, childcare, benefits, renting, debt, legal documents).
- `references/27-change-register.md`: announced/upcoming changes with status and affected files.
- `references/28-public-sector-pensions.md`: CARE schemes, McCloud, opting out, early retirement, added pension, annual allowance and Scheme Pays, transfers.
- `references/29-deal-tactics.md`: energy (Jan 2027 cap £2,166), broadband/mobile, insurance, banking, shopping, council tax, water, travel, haggling script.
- `references/30-consumer-rights.md`: Consumer Rights Act, cooling-off, payment protections, UK261, ombudsmen, small claims, complaint template.
- `references/31-fraud-and-scams.md`: immediate steps (159, Report Fraud), APP reimbursement (£85k), scam types, prevention.
- `references/32-regional-costs.md`: ONS rents and house prices by region; plan adjustments.
- `references/33-specific-groups.md`: carers, disabled people, single parents, gig workers, students, Armed Forces, new arrivals, older people, gambling harm, economic abuse.
- `references/34-personas.md`: eight UK case studies across all four nations.
- `references/35-redundancy.md`: rights, statutory pay (£751 cap; NI £783), tax (£30k exemption, PILON), settlement agreements, benefits and shares on leaving, support, time limits.
- `workflows/07-statement-exports.md`: how to export from UK banks, cards, pensions, platforms, HMRC.
- `workflows/08-redundancy-guide.md`: guided one-question-at-a-time redundancy flow tying all files together.
- `agents/update-agent.md`: maintenance agent for Budgets, tax-year changes, market data and guidance changes.
- `checks/uk-question-evals.md`: 50 UK questions with key points and scoring.
- `00-figures.md` sections 21–23; formula checks 31–34.

**Changed**
- `SKILL.md`: always apply STYLE.md, nations and change register; Redundancy mode; routing for new files.

## v0.7.0 — 19 December 2026
**Added**
- `references/24-mortgages.md`: key terms, mortgage types (incl. offset, JBSP, RIO, equity release), fix length, affordability and the Oct 2026 LTI change, comparing deals with worked payments, remortgaging/product transfers, overpaying (with overpay vs save/invest comparison), porting, joint ownership, Mortgage Charter 2026, Help to Buy equity loans, buy-to-let.
- `references/25-net-worth.md`: four net worth views + FI ratio, inclusion/valuation rules, tracking rules, change attribution (contributions vs market), ratios, ONS benchmarks, milestones.
- `00-figures.md` sections 19 (mortgage market) and 20 (wealth benchmarks).
- Formula checks 26–30.

**Changed**
- `templates/tracker.csv`: new net worth and mortgage columns.
- `templates/dashboard.html`: optional liquid net worth and FI ratio KPIs; optional "other assets" in the net worth chart.
- `10-buying-a-home.md` links to the new mortgages file.

## v0.6.0 — 19 December 2026
**Added — Plan and Track modes**
- `workflows/01-onboarding.md`: one-question-at-a-time intake (who/where and life stage, work and income, dependants and pets, emergency fund, goals at 12 months / 3 / 5 / 10 years, accounts, debts, retirement, risk and upcoming changes), branching, couples handling, privacy and distress rules.
- `workflows/02-documents-and-analysis.md`: document checklist (3 months of statements, payslips, pension/ISA/debt statements, State Pension forecast), cleaning, categorisation taxonomy, 15 core metrics with benchmarks, account review, quick-wins scan.
- `workflows/03-playback.md`: self-assessed life stage vs evidence-based money stage (0 Stabilise → 5 Independence), "you said / data shows / so what" playback, goal feasibility check.
- `workflows/04-plan-building.md`: collaborative priorities, monthly surplus waterfall, short/medium/long-term actions, stress tests, required non-advice framing.
- `workflows/05-visual-plan.md`: standard 10-chart set, rendering options for any tool, design rules, data contract.
- `workflows/06-monthly-tracking.md`: monthly check-in (quick and full), plan-vs-actual traffic lights, re-plan triggers, quarterly and annual reviews.
- `templates/`: money-profile.json, plan-template.md, tracker.csv, dashboard.html (tested render with sample data).
- `SKILL.md`: Modes section (Answer / Plan / Track).

## v0.5.0 — 19 December 2026
**Added**
- `14-investing.md`: what to invest in, asset allocation, platform fee models, GIA tax (dividends, interest distributions, ERI, CGT), bed-and-ISA, behaviour, FSCS investment cover.
- `15-employee-benefits.md`: salary sacrifice mechanics and caveats, EV salary sacrifice (BIK 4% 2026/27 → 10% 2030/31), Cycle to Work, tax-free benefits, share schemes (SAYE, SIP, CSOP, EMI with April 2026 limits, RSUs), startup equity checklist, bonus sacrifice.
- `16-self-employed-and-directors.md`: sole traders, payments on account, MTD for Income Tax (£50k from April 2026, £30k 2027, £20k 2028), VAT, director salary vs dividends with worked example, employer pension contributions, IR35, side hustles.
- `17-protection-and-estate.md`: income protection, life and CI cover, wills, intestacy, LPAs, pension nominations, IHT gifting, probate.
- `18-car-finance.md`: TCO, cash/loan/HP/PCP/lease/salary sacrifice, voluntary termination, car finance commission compensation status (FCA stopped defending its scheme, Dec 2026).
- `19-borrowing.md`: loans, overdrafts, consolidation, statutory debt solutions, student loans by plan with overpay test.
- `20-couples-and-life-events.md`: couples' money and tax, marriage, cohabitation, divorce, redundancy, bereavement, caring, moving abroad.
- `21-benefits.md`: Universal Credit, New Style JSA/ESA, PIP, Attendance Allowance, Carer's Allowance, Pension Credit, council tax help, other support.
- `22-renting.md`: costs, Renters' Rights Act (England, 1 May 2026), deposits, repairs, rent vs buy, moving out.
- `23-money-calendar.md`: month-by-month UK money checklist and personal date triggers.
- `checks/formula-checks.md`: 25 known-answer tests.
- `00-figures.md` sections 15–17 (employee benefits/self-employed, benefits, student loans and renting updates).

**Changed**
- Student loan thresholds in `00-figures.md` section 10 verified (Plan 1 £26,900; Plan 4 £33,795; Postgraduate £21,000).

## v0.4.0 — 19 December 2026
- Added `13-amex.md` (UK line-up, Membership Rewards, transfer partners, Companion Voucher, referrals, Platinum value test). Amex figures added to `00-figures.md` section 14.

## v0.3.0 — 19 December 2026
- Added `12-credit-cards.md` (card mechanics, Section 75, card types, balance transfers, reward cards, credit score, BNPL regulation). New `00-figures.md` section 14.

## v0.2.0 — 19 December 2026
- Added `10-buying-a-home.md` (stamp duty/LBTT/LTT, deposits, schemes, mortgages, new-builds) and `11-having-children.md` (leave and pay, Child Benefit, benefits, childcare). New `00-figures.md` sections 12–13.

## v0.1.0 — 19 December 2026
- Initial release: `SKILL.md`, `00-figures.md` (2026/27 + Autumn Budget 2026 and Scottish Budget 2027/28 changes), budgeting, saving, emergency funds, tax, ISAs, savings accounts, retirement planning, retirement numbers, FIRE UK, sources.
