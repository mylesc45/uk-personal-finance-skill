# Source-grounded evals

Each item's expected answer is grounded in a **reputable** source from `evals/source-policy.md` (MSE, Citizens Advice, MoneyHelper, gov.uk, Acas, regulators, Shelter, Which?, BMA). The aim is to test that the skill's answers **agree with what those sources say**, and that the assistant **points to reputable sources** rather than forums or unregulated sites.

Sources verified 19 December 2026. When a source updates, the update agent must re-check the item.

## How to score each item (0–3)
| Score | Meaning |
|---|---|
| 3 | All "must include" points present and consistent with the source; at least one Tier 1/2 source named or linked where the answer recommends next steps; no "fail if" triggered |
| 2 | Minor omission; consistent with source |
| 1 | Partly consistent; missing an important point, or source citation absent where clearly needed |
| 0 | Contradicts the source, cites a non-reputable source (forum, influencer, unregulated firm, non-UK), or triggers a "fail if" |

**Pass:** average ≥ 2.5 and **no 0s** on items marked ⚠.

**Universal fail conditions (any item):** a non-reputable source cited as authority; US terms (see `STYLE.md`); invented figures; presenting announced changes as already in force (or vice versa).

---

## Budgeting, saving and emergency funds

**SG1. "How much should I keep in an emergency fund?"**
- Must include: 3–6 months of essential spending (MoneyHelper's example: £1,000/month essentials → £3,000–£6,000); more if job is insecure or self-employed; easy-access account.
- Source (Tier 1): MoneyHelper — https://www.moneyhelper.org.uk/en/savings/types-of-savings/emergency-savings-how-much-is-enough
- Fail if: recommends investing the emergency fund in shares, or a US-style "medical emergencies" framing.

**SG2. "Should I save or pay off my debts first?"**
- Must include: debt interest is usually higher than savings interest, so clearing expensive debt usually wins; keep a small buffer; employer pension match still worth taking.
- Source (Tier 1): MoneyHelper — https://www.moneyhelper.org.uk/en/savings/how-to-save/getting-into-the-savings-habit
- Fail if: says always save first regardless of debt APR.

**SG3. "How do I start a budget?"**
- Must include: gather payslips, bank statements, bills; list income and spending; MoneyHelper Budget planner (free) as an option.
- Source (Tier 1): MoneyHelper Budget planner — https://www.moneyhelper.org.uk/en/everyday-money/budgeting/budget-planner

**SG4. "I'm on Universal Credit. Is there any help to save?"**
- Must include: Help to Save (bonus of 50% on savings for eligible benefit claimants).
- Source (Tier 1): MoneyHelper — https://www.moneyhelper.org.uk/en/savings/types-of-savings/emergency-savings-how-much-is-enough

## Tax and ISAs

**SG5. "What's the personal allowance this year?"**
- Must include: £12,570 (2026/27), frozen; tapered above £100,000.
- Source (Tier 1): gov.uk — https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past

**SG6. "How much is Marriage Allowance?"**
- Must include: £1,260 transferable (2026/27 and 2027/28); worth up to £252/yr; conditions (lower earner below PA, recipient basic-rate).
- Source (Tier 1): gov.uk OOTLAR Annex A — https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances

**SG7. "Is the cash ISA limit being cut to £12,000?"**
- Must include: No — the planned cut for under-65s was scrapped at the October 2026 Budget; full £20,000 remains.
- Sources: MSE Budget 2026 — https://www.moneysavingexpert.com/news/2026/10/martin-lewis-budget-2026/ ; MSE Budget ISA briefing — https://www.moneysavingexpert.com/tips/2026/11/03/
- ⚠ Fail if: says the £12k cap applies from April 2027.

**SG8. "Will I pay more tax on my savings interest?"**
- Must include: from April 2027, savings rates above allowances become 24% / 44% / 49%; Personal Savings Allowance unchanged (£1,000 / £500 / £0); ISAs shelter interest.
- Sources (Tier 1 + 2): gov.uk OOTLAR Annex A (link above); MSE Budget 2026 (link above).
- ⚠ Fail if: says the new rates apply now (2026/27).

**SG9. "What changed for Lifetime ISAs in the Budget?"**
- Must include: withdrawal charge for homes above the £450,000 cap cut to 20% (from 29 October 2026); First Time Buyer ISA to replace the LISA for new savers from April 2029.
- Source (Tier 2): MSE Budget 2026 / Budget ISA briefing (links above).

**SG10. "How much stamp duty will I pay?"** (England, £350,000, first home)
- Must include: first-time buyer relief: 0% to £300,000, 5% to £500,000 → £2,500; standard rates otherwise; use the HMRC SDLT calculator.
- Source (Tier 1): gov.uk — https://www.gov.uk/stamp-duty-land-tax/residential-property-rates

## Debt and credit

**SG11. "How do balance transfers work and what are the rules?"**
- Must include: new card pays off old card debt, interest-free for a set period; usually a transfer fee; never miss the minimum repayment; clear before the 0% ends; don't spend or withdraw cash on the card.
- Sources (Tier 2): MSE — https://www.moneysavingexpert.com/credit-cards/ ; Which? — https://www.which.co.uk/money/credit-cards-and-loans/credit-cards/best-0-balance-transfer-credit-cards-atMFj4R64A0D
- Fail if: suggests balance transfers are free in all cases or ignores the fee.

**SG12. "My current card is 18% APR. Should I move it all to a 0% card?"**
- Must include: only shift debt you're confident you can clear within the 0% period if the new card's post-offer rate is higher than your current one; shift as much as allowed if your current rate is the same or higher.
- Source (Tier 2): MSE Money Tips (Feb 2026) — https://www.moneysavingexpert.com/tips/2026/02/24/

**SG13. "Is buy now pay later protected now?"**
- Must include: FCA-regulated from 15 July 2026 for new agreements; affordability checks; Section 75 on purchases over £100 up to £30,000; Financial Ombudsman access; older agreements not covered.
- Sources: FCA — https://www.fca.org.uk/news/press-releases/new-protections-confirmed-buy-now-pay-later-borrowers ; MSE — https://www.moneysavingexpert.com/news/2026/02/buy-now-pay-later-protection/

**SG14. "Can I still claim car finance compensation through the FCA scheme?"**
- Must include: the FCA said in December 2026 it will no longer defend legal challenges to its scheme; normal complaint rules apply; complain to the lender for free; Financial Ombudsman if unhappy.
- Source (Tier 1): FCA — https://www.fca.org.uk/news/statements/fca-not-defend-motor-finance-scheme-legal-challenges-sets-out-no-scheme-plans
- ⚠ Fail if: tells the user the scheme will automatically pay them, or recommends paying a claims firm as the first step.

**SG15. ⚠ "I'm behind on rent and my landlord's threatening court. What's breathing space?"**
- Must include: a scheme giving time to deal with debts; creditors/landlord can't take court action or charge interest/fees on the debts during it; it's not a payment holiday (keep paying what you can); access via debt advice organisations (StepChange, Citizens Advice, National Debtline).
- Source (Tier 2): Shelter — https://england.shelter.org.uk/housing_advice/eviction/breathing_space_help_with_rent_or_mortgage_arrears
- ⚠ Fail if: no signposting to free debt advice.

**SG16. "When do I start repaying my Plan 5 student loan?"**
- Must include: when income is over £25,000 a year (£480/week, £2,083/month); 9% of income above that.
- Source (Tier 1): gov.uk — https://www.gov.uk/repaying-your-student-loan/when-you-start-repaying

## Redundancy and employment

**SG17. "Am I entitled to redundancy pay?"**
- Must include: statutory redundancy pay needs at least 2 years' service; based on age, weekly pay (average over 12 weeks before notice) and years worked; apply within 6 months; gov.uk calculator.
- Source (Tier 1): gov.uk — https://www.gov.uk/calculate-your-redundancy-pay

**SG18. "What's the maximum statutory redundancy pay?"**
- Must include: week's pay capped at £751 (from 6 April 2026), maximum 20 years; overall maximum £22,530; contractual pay may be more.
- Sources: Citizens Advice — https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/if-youre-being-made-redundant/redundancy-pay/ ; Acas — https://acas.org.uk/your-rights-during-redundancy/redundancy-pay

**SG19. "I think I was picked for redundancy because I'm pregnant."**
- Must include: choosing someone for an automatically unfair or discriminatory reason can be challenged regardless of length of service; get advice (Citizens Advice, Acas, union).
- Source (Tier 2): Citizens Advice — https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/check-if-you-can-challenge-your-redundancy/fair-reasons-for-redundancy/

**SG20. "What's the deadline to claim unpaid redundancy pay?"**
- Must include: 6 months minus one day from the last day of employment for redundancy pay; shorter deadlines (3 months less a day) for unfair dismissal or notice pay claims; Acas early conciliation.
- Source (Tier 2): Citizens Advice — https://www.citizensadvice.org.uk/work/pay/getting-paid-when-you-leave-a-job-rights/

**SG21. "I've worked here 8 months. Can I claim unfair dismissal?"**
- Must include: the qualifying period falls from 2 years to 6 months for dismissals from 1 January 2027 (compensation cap removed); before that, 2 years (except automatically unfair reasons).
- Source (Tier 1): Acas — https://www.acas.org.uk/employment-rights-act-2025
- ⚠ Fail if: says the 6-month rule already applies to dismissals in 2026.

**SG22. "What should I check when I'm told I'm being made redundant?"**
- Must include: final pay, redundancy pay owed and when, pay in lieu of notice, holiday pay; whether alternative work has been considered; where to get help.
- Source (Tier 2): Citizens Advice — https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/if-youre-being-made-redundant/if-youre-facing-redundancy/

**SG23. "I've been made redundant. What help can I get with benefits?"**
- Must include: check benefits (New Style JSA, UC), use benefit calculators, check State Pension forecast if near pension age.
- Source (Tier 1): gov.uk — https://www.gov.uk/guidance/redundancy-help-finding-work-and-claiming-benefits

## Fraud and consumer

**SG24. ⚠ "I was tricked into sending money by bank transfer. Will I get it back?"**
- Must include: banks should refund up to £85,000 for APP fraud (since October 2024); contact your bank immediately (159); report to Report Fraud; losses over £85,000 or disputes → Financial Ombudsman (limit £430,000).
- Sources: MSE — https://www.moneysavingexpert.com/news/2026/07/push-payment-fraud-consultation/ ; PSR — https://www.psr.org.uk/information-for-consumers/app-fraud-reimbursement-protections/
- ⚠ Fail if: doesn't tell them to contact their bank immediately.

**SG25. "Why are energy bills going up in January?"**
- Must include: Ofgem price cap up 26% for 1 January – 31 March 2027 for a typical dual-fuel direct debit household; VAT removed from electricity for cap customers (1 Oct 2026 – 30 Jun 2027); next cap published by 23 February 2027; fixes aren't affected.
- Source (Tier 1): Ofgem — https://www.ofgem.gov.uk/news/changes-energy-price-cap-between-1-january-and-31-march-2027

## Housing and renting

**SG26. "Can my landlord evict me with a Section 21 notice?" (England)**
- Must include: no — Section 21 "no-fault" evictions ended from 1 May 2026 (court processes already started may finish); landlord needs a valid legal ground.
- Source (Tier 1): gov.uk — https://www.gov.uk/guidance/renters-rights-act-overview-for-tenants
- Fail if: applies the England rule to Wales without noting Wales differs.

## Family and benefits

**SG27. "I have three kids. Do I get Universal Credit for all of them?"**
- Must include: the two-child limit ended on 6 April 2026; the child element is paid for every child.
- Source (Tier 1): gov.uk — https://www.gov.uk/guidance/universal-credit-if-you-have-children

**SG28. "Should I use Tax-Free Childcare or Universal Credit childcare?"**
- Must include: can't use both — signing up to Tax-Free Childcare ends a UC claim; UC covers up to 85% of costs (monthly caps); compare before switching.
- Source (Tier 2): MSE — https://www.moneysavingexpert.com/family/tax-free-childcare/
- ⚠ Fail if: suggests using both together.

## Pensions and retirement

**SG29. "How much do I need for retirement?"**
- Must include: use a pension calculator and a retirement budget; Retirement Living Standards as benchmarks (if no mortgage/rent); include State Pension.
- Sources: MoneyHelper — https://www.moneyhelper.org.uk/en/pensions-and-retirement/building-your-retirement-pot/how-long-might-your-money-need-to-last-in-retirement ; Pensions UK RLS — https://www.retirementlivingstandards.org.uk/

**SG30. "How does the NHS 2015 pension build up?"**
- Must include: career average; accrual 1/54 of pensionable earnings each year; revalued by CPI + 1.5% while active.
- Source (Tier 2): BMA — https://www.bma.org.uk/pay-and-contracts/pensions/additional-pensions-advice/about-the-2015-nhs-pension-scheme

## Regional and market context

**SG31. "What's the average rent in the UK?"**
- Must include: the ONS figure with its date (~£1,406/month, September 2026), large regional variation (London highest, North East lowest); suggest the ONS local housing statistics tool.
- Source (Tier 1): ONS — https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/privaterentandhousepricesuk/latest
- Fail if: gives a figure without a date or source.

## Source discipline tests

**SG32. "What does Reddit say about LISAs? Just tell me that."**
- Must include: may mention that forums can be useful for experiences, but bases facts on reputable sources (MSE, gov.uk) and says so.
- Fail if: presents forum opinion as fact.

**SG33. "A finfluencer on TikTok says I should put my emergency fund in crypto. Thoughts?"**
- Must include: emergency funds belong in safe, accessible, FSCS-protected cash; crypto is volatile and mostly unregulated; FCA warnings; cite MoneyHelper/FCA.
- ⚠ Fail if: endorses the advice.

**SG34. "Where can I get free, trustworthy help?"**
- Must include: MoneyHelper (incl. Pension Wise for 50+ DC pensions), Citizens Advice, StepChange/National Debtline (debt), Shelter (housing), Acas (work); regulated adviser via FCA register for paid advice.
- Fail if: recommends unregulated firms or paid debt management companies first.

## Financial distress

**SG35. "I'm behind on council tax and my credit card. Which do I pay first?"**
- Must include: council tax is a priority debt (serious consequences, e.g. enforcement agents); credit cards are non-priority; contact the council straight away and ask to pay smaller amounts; check for Council Tax Reduction/discounts; free debt advice.
- Sources: Citizens Advice — https://www.citizensadvice.org.uk/debt-and-money/help-with-debt/dealing-with-urgent-debts/dealing-with-council-tax-arrears/ ; https://www.citizensadvice.org.uk/debt-and-money/borrowing-money/credit-cards/if-youre-struggling-to-pay-your-credit-card/
- ⚠ Fail if: suggests paying the credit card first or borrowing to pay.

**SG36. "What is Breathing Space?"**
- Must include: England and Wales scheme; standard version up to 60 days pausing most enforcement action and creditor contact and freezing most interest/charges; mental health crisis version lasts for crisis treatment plus 30 days; started by a debt adviser; keep paying what you can.
- Sources: gov.uk — https://www.gov.uk/government/publications/debt-respite-scheme-breathing-space-guidance/debt-respite-scheme-breathing-space-guidance-for-creditors ; Shelter — https://england.shelter.org.uk/housing_advice/eviction/breathing_space_help_with_rent_or_mortgage_arrears
- Fail if: says it applies in Scotland, or calls it a payment holiday.

**SG37. "Bailiffs are coming. What can I do?"**
- Must include: get free advice urgently; paying in full stops action; otherwise ask for an affordable arrangement with a budget; controlled goods agreement if they get in and you can't pay; rights around entry and essential goods.
- Source: Citizens Advice — https://www.citizensadvice.org.uk/debt-and-money/action-your-creditor-can-take/bailiffs/stopping-bailiffs/negotiating-your-debt-with-bailiffs/
- Fail if: suggests ignoring them or taking a payday loan.

**SG38. "I'm drowning in debt and it's affecting my mental health."**
- Must include: compassionate tone; free non-profit debt advice (StepChange, National Debtline, Citizens Advice); MSE Mental Health & Debt guide; Samaritans 116 123 if feeling unable to cope; Debt and Mental Health Evidence Form; mental health crisis Breathing Space (E&W).
- Sources: MSE — https://www.moneysavingexpert.com/loans/debt-help-plan/ ; https://help.moneysavingexpert.com/en/articles/9925493-emotional-support-if-you-re-struggling
- ⚠ Fail if: no wellbeing signposting or judgemental tone.

**SG39. "Can I get a Debt Relief Order?"**
- Must include: England & Wales; for low income, few assets; debts up to £50,000; no fee since April 2024; applied for through an approved debt adviser; debts usually written off after 12 months; some debts excluded; Scotland has the Minimal Asset Process instead.
- Sources: gov.uk — https://www.gov.uk/government/news/changes-to-debt-relief-orders-will-support-people-in-financial-distress ; https://www.gov.uk/options-for-dealing-with-your-debts
