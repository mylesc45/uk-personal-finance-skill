# Formula checks (known-answer tests)

Run these after updating `references/00-figures.md`, or whenever an assistant's arithmetic looks off. Each test lists inputs, the method, and the expected answer using **2026/27 figures** (2027/28 where stated). All expected answers were calculated in code on 19 December 2026.

When figures change at a new tax year, recompute and update the expected answers here, then record the change in `CHANGELOG.md`.

Tests 26–28 assume the rate is unchanged for the whole term.

**How to use:** ask the assistant each question cold. If any answer differs by more than £1 (rounding), the figures file or the reasoning is wrong.

| # | Test | Inputs | Expected answer |
|---|---|---|---|
| 1 | Take-home pay, England | £50,000 salary, employee, no pension, no student loan | Income tax £7,486.00; NI £2,994.40; take-home **£39,519.60** |
| 2 | 60% band | £110,000 salary, England | Personal allowance £7,570; income tax **£33,432.00**; NI **£4,210.60** |
| 3 | Scottish income tax | £50,000 salary, Scottish taxpayer, 2026/27 | Income tax **£8,982.05** |
| 4 | Marriage Allowance | Eligible couple | Saving **£252** a year |
| 5 | HICBC | Higher earner £70,000; two children | Child Benefit £2,337.40/yr; charge 50% = **£1,168.70** |
| 6 | Savings tax (2027/28) | Higher-rate taxpayer; £20,000 at 5%; no other interest | Interest £1,000; PSA £500; tax at 44% = **£220** |
| 7 | Pension relief at source | £8,000 net personal contribution, higher-rate taxpayer (all within higher band) | Gross **£10,000**; extra relief to claim **£2,000** |
| 8 | SDLT first-time buyer | £350,000, England | **£2,500** |
| 9 | SDLT mover | £350,000, England | **£7,500** |
| 10 | SDLT additional property | £350,000, England | **£25,000** |
| 11 | SDLT over FTB cap | £550,000, first-time buyer | **£17,500** (no relief) |
| 12 | LBTT | £225,000, Scotland | Standard **£1,600**; first-time buyer **£1,000** |
| 13 | SMP | Average weekly earnings £800 | 6 × £720 + 33 × £194.32 = **£10,732.56** |
| 14 | State Pension (2027/28) | 20 qualifying years under the new system | 20/35 × £13,036.40 = **£7,449.37/yr** |
| 15 | Retirement pot | Couple, Moderate (£45,400), two full State Pensions 2027/28, 4% withdrawal | Gap £19,327.20; pot **£483,180** |
| 16 | FIRE bridge pot | £30,000 spend, 12 years, 3% real, paid at start of year | **≈ £307,579** |
| 17 | Coast FIRE | £750,000 target, 25 years, 4% real | **≈ £281,338** |
| 18 | LISA unauthorised withdrawal | £10,000 paid in + £2,500 bonus | Charge 25% → receive **£9,375** (6.25% loss of own money) |
| 19 | Student loan Plan 2 | £40,000 salary | (£40,000 − £29,385) × 9% = **£955.35/yr** |
| 20 | Director extraction | Sole director, £80,000 profit before salary, £12,570 salary, rest as dividends | CT **£13,818.04**; dividends **£52,476.46**; dividend tax **£9,281.58**; net ≈ **£55,764.87** |
| 21 | EV BIK | £45,000 P11D EV, higher-rate taxpayer, 2026/27 | £45,000 × 4% × 40% = **£720** |
| 22 | Balance transfer comparison | £3,000 at 24.9% APR, £100/month | ≈ **45 months**, ≈ **£1,444** interest |
| 23 | Amex Platinum Cashback | £15,000 annual spend, ongoing rates | £75 + £62.50 = £137.50 − £25 fee = **£112.50** |
| 24 | Redundancy tax | £45,000 non-contractual redundancy payment | First £30,000 tax-free; **£15,000** taxable |
| 25 | Universal Credit taper | Earn an extra £500/month above work allowance | UC falls by **£275** (keep £225) |
| 26 | Mortgage payment | £250,000 repayment, 5.97%, 25 years | **£1,606.17/month**; total interest **£231,852** |
| 27 | Mortgage term stretch | Same loan at 40 years | **£1,370.31/month**; total interest **£407,749** |
| 28 | Mortgage overpayment | Test 26 + £200/month overpayment | Cleared in **236 months**; interest **£174,628** (saves ~£57,224) |
| 29 | LTV | £225,000 loan on £250,000 home | **90%** |
| 31 | Statutory redundancy pay | Age 45, 10 complete years, salary £60,000 (GB) | 6 × 1 + 4 × 1.5 = 12 weeks × £751 = **£9,012** |
| 32 | Redundancy tax split | £40,000 enhanced redundancy + £5,000 PILON | £30,000 tax-free; £10,000 redundancy taxable (income tax only); £5,000 PILON taxable + NI |
| 33 | Stamp duty FTB £400k | England | **£5,000** |
| 34 | LBTT FTB £320k | Scotland | **£5,000** |
| 30 | Net worth views | Cash £8k, ISA £20k, pensions £60k, home £300k, mortgage £220k, card £2k | Net worth **£166,000**; ex-home **£86,000**; liquid **£26,000**; investable (EF £8k excluded) **£80,000** |

## Method notes for tricky tests
- **Test 2:** PA reduces by £1 per £2 over £100,000 → £12,570 − £5,000 = £7,570. Taxable £102,430: £37,700 × 20% + £64,730 × 40%.
- **Test 3:** starter £3,967 × 19% + basic £12,989 × 20% + intermediate £14,136 × 21% + higher £6,338 × 42%.
- **Test 16:** annuity-due present value: S × [1 − (1 + r)^−n] ÷ r × (1 + r).
- **Test 20:** employer NI = (£12,570 − £5,000) × 15% = £1,135.50; CT = £50,000 × 19% + £16,294.50 × 26.5%; dividends use £500 allowance, £37,200 at 10.75%, remainder at 35.75%.
- **Test 22:** monthly rate = 1.249^(1/12) − 1 ≈ 1.87%.
