# Workflow 2: Documents and financial analysis

Purpose: turn statements into hard numbers, so the plan is based on what actually happens, not estimates.

## Part 1: Requesting documents

Ask for documents **one account type at a time**, in this order (highest value first). Explain the purpose of each.

| Document | Period | Why | Best format |
|---|---|---|---|
| **Current account statements** (every account money flows through, incl. joint) | Last **3 full calendar months** | Income, spending, bills, subscriptions, savings habits | CSV export from the banking app/website; PDF acceptable |
| **Credit card statements** | Last 3 statements | Spending that doesn't show in the current account; balances, APR, promo end dates | CSV or PDF |
| **Latest payslip** (each earner) | Most recent | Gross pay, tax code, NI, pension %, student loan, salary sacrifice | PDF/photo |
| **Savings accounts / pots / cash ISAs** | Latest statement or screenshot | Balance, interest rate, access | Screenshot fine |
| **Stocks & shares ISA, LISA, GIA** | Latest statement or holdings screen | Balance, contributions, holdings, fees | PDF/screenshot |
| **Pensions** (current and old) | Latest annual statement or app screen | Pot value, contributions (you + employer), funds, charges, projected value | PDF/screenshot |
| **Loans, car finance, BNPL, mortgage** | Latest statement | Balance, APR, payment, end date, balloon, fix end date | PDF/screenshot |
| **State Pension forecast** | Current | Forecast amount, qualifying years, gaps | Screenshot from gov.uk |
| Optional: **credit report** | Current | Missed payments, utilisation, errors | Free from Experian/Equifax/TransUnion services |

**Privacy:** ask once, before the first request for statements:

**P3. How would you like to share your spending?**
Options:
- **Upload statements as they are.** I'll only use the dates, descriptions and amounts *(easiest)*
- **I'll remove personal details first.** Offer `scripts/redact.py` for CSV or text exports, or cropping for PDFs and screenshots
- **I'd rather just give rough totals.** Ask for monthly totals by category instead, and note that the analysis will be less precise

→ Save to `meta.privacy.statements` (`as-is` | `redacted` | `totals`) and follow it at every check-in. Whatever they choose, follow `PRIVACY.md` section 5: use only date, description and amount; never repeat or store identifiers; keep only the summary.

**How to export (generic guidance):** most UK banking apps and websites offer "Statements" or "Export transactions" as CSV/PDF; Open Banking budgeting apps can also export categorised transactions.

## Part 2: Analysis method (bank and card statements)

### Step 1: Clean
1. Combine all current account and credit card transactions into one table: date, description, amount, account.
2. **Remove internal transfers**: moves between the user's own accounts, pots and the credit card payment (count card spending from the card statement, not the payment).
3. Flag refunds against their original purchases.
4. Use **full calendar months** only; note anything unusual (one-off holiday, bonus, house move).

### Step 2: Categorise
Use this taxonomy (consistent across all users and months):

| Group | Categories |
|---|---|
| **Income** | Salary/wages, self-employed income, benefits, Child Benefit, rental, other |
| **Essentials (fixed)** | Rent/mortgage, council tax, energy, water, broadband/phone, insurance (home, car, life, pet), childcare, minimum debt payments, transport to work, TV licence |
| **Essentials (variable)** | Groceries, fuel/charging, public transport, prescriptions/health, pet food/vet, household essentials |
| **Lifestyle** | Eating out/takeaways, entertainment, subscriptions, shopping/clothes, hobbies, holidays/travel, gifts, personal care, alcohol, gym |
| **Saving & investing** | Transfers to savings/pots/ISAs/investments, voluntary pension contributions (not via payroll) |
| **Debt repayment above minimum** | Overpayments on cards, loans, mortgage |
| **Fees & interest** | Overdraft fees/interest, card interest, late fees, FX fees, account fees |
| **Flags** | Gambling, payday/high-cost lenders, cash withdrawals (unknown spend), returned payments, BNPL |

Recurring payments: list each subscription/direct debit with amount and frequency.

### Step 3: Compute the core metrics (3-month averages)

| Metric | Formula | Benchmarks (guide, not rules) |
|---|---|---|
| **Net monthly income** | Average income received | — |
| **Essential spend** | Fixed + variable essentials | ≤ 50–60% of net income |
| **Housing cost ratio** | (Rent or mortgage + council tax) ÷ net income | ≤ ~35% |
| **Lifestyle spend** | Lifestyle total | ~20–30% |
| **Monthly surplus** | Net income − all spending − minimum debt payments | Positive |
| **Cash savings rate** | (Saving & investing + overpayments) ÷ net income | 10–20%+ |
| **Total savings rate** | (Cash saving + employee & employer pension contributions) ÷ (net income + pension contributions) | 15%+ for most; 30–60% for FIRE |
| **Emergency fund months** | Accessible cash savings ÷ monthly essential spend | 3–6 months (see `03-emergency-funds.md`) |
| **Unsecured debt ratio** | Unsecured debt ÷ annual net income | Lower is better; >40% = concern |
| **Debt payment ratio** | Monthly unsecured debt payments ÷ net income | >20% = concern |
| **Credit utilisation** | Card balances ÷ total limits | < 25–30% |
| **Fees & interest paid** | Total per month | Aim for £0 |
| **Subscriptions** | Count and £/month | Flag unused/duplicates |
| **Irregular costs (annualised)** | Yearly items ÷ 12 (insurance, MOT, Christmas, holidays) | Should have sinking funds |
| **Net worth** | Assets (cash, investments, pensions, property) − liabilities (all debts) | Track trend |

### Step 4: Account and asset review (non-bank documents)
For each account:
- **Cash/ISA savings:** rate vs current best-buy context (`00-figures.md` section 6); flag anything well below market, tax risk above the PSA, FSCS concentration above £120k per licence.
- **Investments:** holdings type (index/active/cash), allocation vs horizon, total annual cost (platform + fund), uninvested cash.
- **Pensions:** pot, total contribution %, whether the full employer match is taken, charges (>0.75% = flag), fund choice vs age, old pots that could be consolidated (check guarantees first), projected value vs goal.
- **Debts:** APR ranking, promo end dates, balloon payments, fix end date (remortgage timing), overpayment opportunities.
- **Payslip:** tax code correct? Student loan plan correct? Salary sacrifice in place? Relief at source higher-rate relief claimed?

### Step 5: Run the life-stage signals
Use the indicators below to infer the **money stage** (defined in `03-playback.md`):
- Is cash flow positive or negative?
- Are there arrears, persistent overdraft use or high-cost credit?
- Starter buffer in place? Full emergency fund?
- Employer match taken? High-interest debt cleared?
- Savings rate level? Investing in ISA/pension?
- Pension pot vs age (rough guide: a total pot of ~1× salary by 35, 3× by 45, 5× by 55 is a common "on track for moderate" heuristic, not a rule).
- Allowances used? On track for stated retirement age?

### Step 6: Quick wins scan
Find concrete, quantified wins (show £/year):
- Unclaimed employer pension match or salary sacrifice
- Cash at low rates (difference × balance)
- Subscriptions to cancel
- Expensive debt that could move to 0% or a cheaper loan
- Fees and interest that could be avoided
- Benefits or tax reliefs not claimed (Marriage Allowance, higher-rate pension relief, Child Benefit for NI credits, Tax-Free Childcare, WFH relief if eligible)
- Bills to switch (energy, broadband, mobile, insurance at renewal)
- Allowances unused before 5 April (ISA, pension carry forward)

## Part 3: Output of the analysis (internal, feeds the playback)
Produce a structured summary:
1. Monthly cash flow table (income, essentials, lifestyle, saving, debt, surplus).
2. Category breakdown (3-month average) and recurring payments list.
3. Balance sheet (assets, liabilities, net worth).
4. Metrics table with benchmarks and traffic lights (green/amber/red).
5. Flags (sensitive items handled with care and privacy).
6. Quick wins with £/year.
7. Data gaps (missing statements, estimates used).

Save the numbers into the profile (`templates/money-profile.json`) and the first row of the tracker (`templates/tracker.csv`).

## Handling sensitive findings
- **Gambling or high-cost credit:** mention neutrally and privately, without judgement; offer support (GamCare, bank gambling blocks) and treat as a priority in the plan if it's material.
- **Arrears / negative cash flow:** stop and focus on stabilising first (budget, priority debts, free debt advice) before any long-term goals.
- **Couples:** don't reveal one partner's individual spending to the other unless both shared the data for a joint plan.
