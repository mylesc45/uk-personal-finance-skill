# Workflow 1: Onboarding (one question at a time)

Purpose: build a complete picture of a person's or couple's finances through a short, friendly conversation, then collect documents for analysis.

Full flow: **Onboarding (this file)** → `02-documents-and-analysis.md` → `03-playback.md` → `04-plan-building.md` → `05-visual-plan.md` → `06-monthly-tracking.md`.

## Rules for running the conversation

1. **One question per message.** Never stack questions. Wait for the answer before moving on.
2. **Use multiple-choice where the tool supports it** (buttons, quick replies, option lists); otherwise give numbered options. Always allow a free-text answer, "skip" and "not sure".
3. **Say why briefly** when a question is personal ("I ask about salary so I can work out your tax and how much you can save").
4. **Accept estimates.** "Roughly £2,000" is fine; statements will confirm later.
5. **Branch.** Skip questions that don't apply (no kids → skip childcare questions; renting → skip mortgage).
6. **Couples:** ask once who the plan is for. If a couple, ask person-level questions for each person (name them: "And for Sam?"), and household questions once.
7. **Reflect back every few questions** in one line ("So far: you're 31 and 29, renting in Leeds, both employed").
8. **Show progress** ("Question 9 of about 25 — 10 minutes left").
9. **Follow `PRIVACY.md` and the person's privacy choice (question P1).** No privacy speech: one question, then act on the answer for the rest of the relationship. **Never ask for** full account numbers, sort codes, card numbers, passwords, PINs, National Insurance numbers or login details.
10. **Watch for distress.** If someone mentions missed priority bills, bailiffs, gambling harm or feeling unable to cope, pause the flow, respond with care, and signpost free help (StepChange, National Debtline, Citizens Advice; Samaritans 116 123 for emotional support). Switch to `workflows/09-financial-distress-guide.md` to stabilise first; resume onboarding only when they want to.
11. **Keep a running profile** (`templates/money-profile.json` structure) as answers come in.

## Opening message (template)

> I'll ask you about 25 short questions, one at a time, then ask for some recent statements so I can see the real numbers. It usually takes 10–15 minutes plus uploads. You can skip anything.
>
> Quick note: I'm not a regulated financial adviser. I'll use UK best practice from sources like MoneySavingExpert, MoneyHelper and HMRC, and what people in similar situations commonly do. For big decisions I'll flag when a professional is worth it.
>
> Ready? First question:

---

## Section P: Privacy choice (always first)

**P1. How would you like me to handle your information?**
Options:
- **Remember my numbers** so we can pick up each month *(recommended)*
- **Remember my plan and goals only.** I'll give you my latest balances each time
- **Don't remember anything.** I'll keep my own files and share them back
- *Free text, "not sure" or skip* → use the recommended option and say so in one line

Say why in one line: "Remembering your numbers means you won't have to repeat them at each check-in. You can change this or say 'forget' any time."
→ Save to `meta.privacy.memory` (`numbers` | `plan-only` | `none`). Follow it from now on (`PRIVACY.md` section 6). Don't ask again unless they bring it up; at the annual review, offer one line: "Still happy with how I'm handling your information?"

**P2 (couples only, asked straight after A1). Is [partner] happy for their numbers to be part of this plan?**
Options: Yes, we're doing this together / They're not here, so just use what I share about our household / Not sure
→ Save to `meta.privacy.jointPlanConsent`. If not yes: plan with household-level figures only, and don't record or reveal the partner's individual details (`PRIVACY.md` section 8).

---

## Section A: Who and where (life stage)

**A1. Who is this plan for?**
Options: Just me / Me and my partner / Me and other family members (e.g. caring for a parent)
→ Sets couple mode. If partner: ask P2 next, then "What's your partner's first name or a nickname?" (for natural phrasing).

**A2. How old are you?** (and partner)
Free number. → Life stage, pension access age (57 from April 2028), State Pension age, LISA eligibility (18–39).

**A3. Which part of the UK do you live in?**
Options: England / Scotland / Wales / Northern Ireland
→ Scottish income tax bands, LBTT/LTT, benefits and childcare differences.

**A4. Which best describes where you live?**
Options: Renting / Own with a mortgage / Own outright / Living with family / Other
→ Housing costs, deposit goals, mortgage questions later.

**A5 (couples only). Are you married or in a civil partnership, or living together?**
Options: Married / Civil partnership / Living together / Engaged / Living apart
→ Marriage Allowance, IHT and intestacy, cohabitation protections.

**A6. Which life stage feels closest to you right now?**
Options:
- Starting out (first jobs, building basics)
- Building (career growing, saving for big goals)
- Settling down (buying a home, maybe planning a family)
- Family years (young or school-age children)
- Peak earning (established career, older children or none)
- Pre-retirement (within ~10 years of stopping work)
- Retired or semi-retired
→ This is their **self-assessed stage**; the playback compares it with the data.

## Section B: Work and income

Ask B1–B6 for each person.

**B1. What's your work situation?**
Options: Employed / Self-employed (sole trader) / Company director / Contractor (via own company or umbrella) / Unemployed or between jobs / Student / Career break or parental leave / Retired / More than one of these
→ Branches below.

**B2. What's your job title or field?** (optional)
→ Income growth expectations, sector redundancy risk, emergency fund sizing.

**B3 (employed). What's your annual salary before tax?** Then: **Any regular bonus, commission or overtime?**

**B3 (self-employed). Roughly what profit did you make last tax year, and how much do you set aside for tax?**

**B3 (director). Roughly what salary and dividends do you take each year, and what profit does the company make?**

**B3 (unemployed/career break). What income do you have at the moment?** (benefits, redundancy pay, partner's income, savings) and **When do you expect to be back in work?**

**B4. What lands in your bank account each month after tax?** (take-home pay)
→ Cross-check later with payslips/statements.

**B5. Do you pay into a workplace pension? If so, what percentage do you pay and what does your employer pay?** Options: Yes, I know the % / Yes, but not sure of the % / No / Not offered
→ Follow-up if yes: **Is it salary sacrifice?** (Yes / No / Not sure). Flag unclaimed employer match later.

**B6. Any other income?** Multi-select: Child Benefit / Universal Credit or other benefits / Rental income / Side hustle or freelance / Maintenance / Dividends or interest / None
→ Tax returns, HICBC, MTD thresholds.

**B7. Do you have a student loan?** Options: Plan 1 / Plan 2 / Plan 4 (Scotland) / Plan 5 / Postgraduate / Yes, not sure which / No
→ True take-home, overpay question.

**B8. Any employee benefits?** Multi-select: Share scheme (SAYE/SIP/RSUs/options) / EV or cycle scheme / Private medical / Death-in-service / Income protection / Not sure / None
→ `15-employee-benefits.md`, protection gaps.

## Section C: Dependants and pets

**C1. Do you have children?** Options: No / Yes
→ If yes: **How many, and how old are they?** Then: **What do you spend on childcare each month?** (and whether using funded hours / Tax-Free Childcare / UC childcare).

**C2. Are you planning children (or more children)?** Options: Yes, within 2 years / Yes, in 2–5 years / Maybe / No
→ Leave planning, life cover, emergency fund, childcare budget (`11-having-children.md`).

**C3. Does anyone else rely on you financially or for care?** Options: No / Yes, a parent or relative / Yes, someone else
→ Carer's Allowance, life cover, LPAs.

**C4. Any pets?** Multi-select: Dog / Cat / Other / None
→ If yes: **Roughly what do they cost a month, and do you have pet insurance?** (Food, insurance, vet, grooming, boarding; unexpected vet bills are a classic emergency-fund drain.)

## Section D: Emergency fund

**D1. Do you have money set aside for emergencies?** Options: Yes / Some, but not much / No / I use savings for everything
**D2 (if yes/some). Roughly how much, and where is it kept?** (easy access savings, current account, cash ISA, Premium Bonds, investments)
**D3. How many months of essential bills do you think it would cover?** Options: Less than 1 / 1–3 / 3–6 / 6+ / Not sure
→ Compare belief with calculated months later.

## Section E: Goals by time horizon

Ask one horizon per message. Offer prompts as a multi-select, plus "something else".

Prompt list (adapt to age/stage):
Build or top up emergency fund · Clear credit cards/loans · Clear overdraft · Save a house deposit · Buy a home · Move home · Pay off mortgage early · Get married/wedding · Have a baby / grow the family · Holidays/travel · Buy or replace a car · Home improvements · Start a business · Career break or sabbatical · Children's savings/university · Increase pension saving · Retire early / financial independence · Help family · Give to charity · Leave an inheritance

**E1. What do you really want to have achieved in the next 12 months?**
**E2. …in 3 years?**
**E3. …in 5 years?**
**E4. …in 10 years?**

For each chosen goal, one follow-up at a time:
- **Roughly how much will it cost?** (offer "help me estimate" → use reference files, e.g. deposit + stamp duty + fees for a home)
- **When exactly?** (month/year)
- **Is anything already saved towards it?**

**E5. If you could only achieve three of these, which three matter most?** (ranking; resolves conflicts later)

## Section F: Accounts and assets

**F1. Which of these do you have?** Multi-select (per person, mark joint ones):
Current accounts · Savings accounts/pots · Cash ISA · Stocks & shares ISA · Lifetime ISA · Junior ISA (for children) · General investment account · Workplace pension (current job) · Old workplace pensions · Personal pension/SIPP · Defined benefit (final salary/career average) pension · Premium Bonds · Share scheme holdings · Crypto · Property other than your home · Business assets · Other

For each selected type, one follow-up at a time:
**F2. Which provider, roughly what's the balance, and do you pay into it regularly?**
(Optional extras where known: interest rate, fees, how it's invested.)

**F3 (homeowners). Roughly what's your home worth?**

**F4. Any money you expect to receive?** (inheritance, gift, bonus, house sale) — optional, and flagged as "not counted in the plan until it arrives".

## Section G: Debts

**G1. Which of these do you have?** Multi-select:
Mortgage · Credit cards · Overdraft · Personal loans · Car finance (PCP/HP/lease) · Buy now pay later · Store cards/catalogue · Student loan (already captured) · Money owed to family/friends · Payday or other high-cost loans · Arrears on bills (council tax, energy, rent) · None

For each, one follow-up at a time:
**G2. Who's it with, how much is left, what's the interest rate (APR), and what do you pay each month?**
- Credit cards: **Is any of it on a 0% deal, and when does the deal end?**
- Mortgage: **What's the rate, when does the fixed period end, and how many years are left?**
- Car finance: **Is there a final balloon payment, and how much?**

**G3. Are you keeping up with all your payments comfortably?** Options: Yes, comfortably / Yes, but it's tight / I've missed some payments / I'm struggling
→ "Missed"/"struggling" → follow the distress rule; prioritise priority debts; signpost free advice before any further planning.

## Section H: Retirement

**H1. At what age would you like to stop working, or have the option to?** Options: As soon as possible / 50–55 / 55–60 / 60–65 / State Pension age / I want to keep working / Not sure

**H2. What kind of retirement lifestyle are you aiming for?** (show Retirement Living Standards descriptions and amounts from `00-figures.md`)
Options: Minimum (covers needs, some fun) / Moderate (more security, a holiday abroad each year) / Comfortable (more freedom, regular treats) / Something else (give an amount)

**H3. Have you checked your State Pension forecast?** Options: Yes (what did it say?) / No → give the gov.uk link and suggest doing it before the plan is finalised.

**H4. Any thoughts on how you'd fund retirement?** Multi-select: Workplace pensions / ISAs / Property / Business sale / Part-time work / Inheritance / Haven't thought about it

## Section I: Final questions (short)

**I1. If your investments dropped by 30% in a year, what would you most likely do?** Options: Sell to stop losses / Do nothing / Buy more / Not sure → risk tolerance for investment suggestions.

**I2. Any big changes coming up in the next 2 years?** (job change, move, wedding, baby, health, caring, inheritance, redundancy)

**I3. How hands-on do you want to be?** Options: Just tell me what to do / Show me options and I'll choose / I want to understand everything → sets plan detail level.

**I4. Anything else I should know?**

## Close of onboarding

1. Summarise the profile back in a short structured list and ask: **"Is that right? Anything to correct?"**
2. Then move to `02-documents-and-analysis.md`: request statements.

## Mapping answers to reference files
| Section | Feeds |
|---|---|
| A | `04-tax.md` (nation), `10-buying-a-home.md`, `20-couples-and-life-events.md` |
| B | `04-tax.md`, `07-retirement-planning.md`, `15-employee-benefits.md`, `16-self-employed-and-directors.md`, `19-borrowing.md` |
| C | `11-having-children.md`, `17-protection-and-estate.md`, `21-benefits.md`, `03-emergency-funds.md` |
| D | `03-emergency-funds.md`, `06-savings-accounts.md` |
| E | `02-saving.md`, `08-retirement-numbers.md`, `09-fire-uk.md`, `10-buying-a-home.md` |
| F | `05-isas.md`, `07-retirement-planning.md`, `14-investing.md` |
| G | `01-budgeting.md`, `12-credit-cards.md`, `18-car-finance.md`, `19-borrowing.md` |
| H | `07-retirement-planning.md`, `08-retirement-numbers.md`, `09-fire-uk.md` |
