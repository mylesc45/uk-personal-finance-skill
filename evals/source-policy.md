# Reputable source policy

Every claim the skill makes, and every eval's expected answer, must trace back to a **reputable** UK source. This policy defines what counts. It applies to: the reference files, the update agent, the evals, and any answer an assistant gives using the skill.

## Tier 1: Primary and official (use for figures, rules and law)
| Source | Use for |
|---|---|
| **gov.uk** (incl. HMRC, DWP, HM Treasury Budget documents and OOTLAR, Land Registry) | Tax, benefits, State Pension, statutory pay, redundancy pay, SDLT, childcare schemes |
| **legislation.gov.uk** | Acts and regulations |
| **Scottish Government (gov.scot), Social Security Scotland, mygov.scot, Revenue Scotland** | Scottish rules |
| **Welsh Government (gov.wales), Welsh Revenue Authority** | Welsh rules |
| **nidirect, NI Department for Communities, NI Executive** | Northern Ireland rules |
| **Regulators:** FCA, PSR, Bank of England/PRA, Ofgem, Ofcom, CAA, The Pensions Regulator | Regulated products, scams, rates, consumer protections |
| **ONS** | Inflation, rents, house prices, wealth |
| **Acas** | Employment rights (redundancy, dismissal) |
| **MoneyHelper** (Money and Pensions Service, government-backed) incl. **Pension Wise** | Impartial guidance on money, pensions, debt |
| **Financial Ombudsman Service, FSCS, Pensions Ombudsman** | Complaints and compensation rules |
| **Public sector pension scheme administrators** (NHSBSA, Teachers' Pensions, MyCSP, LGPS funds, SPPA) | Scheme rules |

## Tier 2: Reputable independent guidance (use for practical advice, interpretation, consumer tactics)
| Source | Use for |
|---|---|
| **MoneySavingExpert (MSE)** | Consumer tactics, deal guidance, best-buy context, Budget analysis (Martin Lewis) |
| **Citizens Advice** (England, Scotland, Wales, NI versions) | Rights, debt, benefits, housing, consumer, employment |
| **Which?** | Consumer rights, product research, money guides |
| **StepChange, National Debtline, Money Advice Scotland** | Debt advice (free, FCA-regulated) |
| **Shelter / Shelter Scotland** | Housing and renting rights |
| **Age UK, Independent Age** | Older people's money and benefits |
| **Turn2us, entitledto** | Benefits calculators and guidance |
| **LITRG (Low Incomes Tax Reform Group, CIOT)** | Tax for lower-income people, student loans, self-employment |
| **IFS, Resolution Foundation, Pensions Policy Institute** | Research and analysis |
| **Pensions UK (Retirement Living Standards), Loughborough CRSP** | Retirement spending benchmarks |
| **Unions and professional bodies** (BMA, RCN, NEU, etc.) | Members' scheme-specific guidance |
| **Major accountancy/law firm tax tables and briefings** (ICAEW, CIOT, ATT, Big Four, established law firms) | Cross-checking figures after fiscal events |
| **Established financial journalism** (FT, Times, Guardian, BBC, Telegraph money sections; Morningstar research) | News and context (cross-check figures with Tier 1) |

## Tier 3: Use with caution (context only, never the sole source)
- Provider websites (banks, platforms, insurers): for their own product terms only.
- Comparison sites (Moneyfacts, comparethemarket, uSwitch): market data and rate snapshots.
- Established UK personal finance blogs with transparent authors and sources (e.g. Monevator): methods and FIRE discussion; verify any figures.

## Not acceptable
- Forums and social media posts (incl. MSE Forum, Reddit, Facebook groups, TikTok, YouTube personalities) as a source of facts. They can inspire questions, not answers.
- Unattributed or AI-generated content sites, content farms, SEO "guides" without named authors or sources.
- Unregulated firms, claims management marketing, crypto promoters, "financial influencers".
- Non-UK sources for UK rules (US sites especially).
- Out-of-date pages for figures (check the page date and the tax year).

## Rules
1. **Figures:** Tier 1 source required; a Tier 2 source may confirm.
2. **Guidance and tactics:** at least one Tier 1 or Tier 2 source; prefer two where advice is contested.
3. **Conflicts:** Tier 1 beats Tier 2; newer beats older; legislation beats commentary. Record conflicts.
4. **Dates:** note the page's date and the tax year it applies to.
5. **Paraphrase:** don't copy passages; summarise in your own words and link.
6. **Live data:** rates, caps and best buys must be labelled "as of [date]" and refreshed (see `agents/update-agent.md`).

## Reference URLs used in the source-grounded evals (verified 19 Dec 2026)
| Source | URL |
|---|---|
| MSE credit cards / balance transfer golden rules | https://www.moneysavingexpert.com/credit-cards/ |
| MSE savings guides (cash ISAs, LISAs) | https://www.moneysavingexpert.com/savings/ |
| MSE Budget 2026 analysis | https://www.moneysavingexpert.com/news/2026/10/martin-lewis-budget-2026/ |
| MSE Budget ISA briefing (Nov 2026) | https://www.moneysavingexpert.com/tips/2026/11/03/ |
| MSE APP fraud news | https://www.moneysavingexpert.com/news/2026/07/push-payment-fraud-consultation/ |
| MSE BNPL protections | https://www.moneysavingexpert.com/news/2026/02/buy-now-pay-later-protection/ |
| MSE Tax-Free Childcare | https://www.moneysavingexpert.com/family/tax-free-childcare/ |
| Citizens Advice: redundancy pay | https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/if-youre-being-made-redundant/redundancy-pay/ |
| Citizens Advice: facing redundancy | https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/if-youre-being-made-redundant/if-youre-facing-redundancy/ |
| Citizens Advice: fair reasons for redundancy | https://www.citizensadvice.org.uk/work/redundancy/check-your-rights-if-youre-made-redundant/check-if-you-can-challenge-your-redundancy/fair-reasons-for-redundancy/ |
| Citizens Advice: getting paid when you leave a job | https://www.citizensadvice.org.uk/work/pay/getting-paid-when-you-leave-a-job-rights/ |
| Citizens Advice: UC changes 2026 | https://www.citizensadvice.org.uk/benefits/universal-credit/claiming/check-how-universal-credit-is-changing-in-2026/ |
| MoneyHelper: emergency savings | https://www.moneyhelper.org.uk/en/savings/types-of-savings/emergency-savings-how-much-is-enough |
| MoneyHelper: how to start saving | https://www.moneyhelper.org.uk/en/savings/how-to-save/getting-into-the-savings-habit |
| MoneyHelper: budget planner | https://www.moneyhelper.org.uk/en/everyday-money/budgeting/budget-planner |
| MoneyHelper: how much for retirement | https://www.moneyhelper.org.uk/en/pensions-and-retirement/building-your-retirement-pot/how-long-might-your-money-need-to-last-in-retirement |
| gov.uk: calculate statutory redundancy pay | https://www.gov.uk/calculate-your-redundancy-pay |
| gov.uk: being made redundant (work, benefits, debts) | https://www.gov.uk/guidance/redundancy-help-finding-work-and-claiming-benefits |
| gov.uk: SDLT residential rates | https://www.gov.uk/stamp-duty-land-tax/residential-property-rates |
| gov.uk: Budget 2026 OOTLAR Annex A | https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances |
| gov.uk: income tax rates (current and past) | https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past |
| gov.uk: Renters' Rights Act overview for tenants | https://www.gov.uk/guidance/renters-rights-act-overview-for-tenants |
| gov.uk: Universal Credit if you have children | https://www.gov.uk/guidance/universal-credit-if-you-have-children |
| gov.uk: when you start repaying (student loans) | https://www.gov.uk/repaying-your-student-loan/when-you-start-repaying |
| Acas: Employment Rights Act 2025 | https://www.acas.org.uk/employment-rights-act-2025 |
| Acas: redundancy pay | https://acas.org.uk/your-rights-during-redundancy/redundancy-pay |
| Shelter: breathing space | https://england.shelter.org.uk/housing_advice/eviction/breathing_space_help_with_rent_or_mortgage_arrears |
| PSR: APP fraud reimbursement | https://www.psr.org.uk/information-for-consumers/app-fraud-reimbursement-protections/ |
| FCA: motor finance scheme statement | https://www.fca.org.uk/news/statements/fca-not-defend-motor-finance-scheme-legal-challenges-sets-out-no-scheme-plans |
| FCA: BNPL protections | https://www.fca.org.uk/news/press-releases/new-protections-confirmed-buy-now-pay-later-borrowers |
| Ofgem: price cap Jan–Mar 2027 | https://www.ofgem.gov.uk/news/changes-energy-price-cap-between-1-january-and-31-march-2027 |
| Pensions UK Retirement Living Standards | https://www.retirementlivingstandards.org.uk/ |
| ONS: private rent and house prices | https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/privaterentandhousepricesuk/latest |
| BMA: 2015 NHS pension scheme | https://www.bma.org.uk/pay-and-contracts/pensions/additional-pensions-advice/about-the-2015-nhs-pension-scheme |
| Which?: balance transfer cards | https://www.which.co.uk/money/credit-cards-and-loans/credit-cards/best-0-balance-transfer-credit-cards-atMFj4R64A0D |

### Added in v0.9 (financial distress, verified 19 Dec 2026)
| Source | URL |
|---|---|
| MSE Debt problems & help | https://www.moneysavingexpert.com/loans/debt-help-plan/ |
| MSE Emotional support | https://help.moneysavingexpert.com/en/articles/9925493-emotional-support-if-you-re-struggling |
| gov.uk Breathing Space guidance | https://www.gov.uk/government/publications/debt-respite-scheme-breathing-space-guidance/debt-respite-scheme-breathing-space-guidance-for-creditors |
| gov.uk DRO changes | https://www.gov.uk/government/news/changes-to-debt-relief-orders-will-support-people-in-financial-distress |
| Citizens Advice council tax arrears | https://www.citizensadvice.org.uk/debt-and-money/help-with-debt/dealing-with-urgent-debts/dealing-with-council-tax-arrears/ |
| Citizens Advice bailiffs | https://www.citizensadvice.org.uk/debt-and-money/action-your-creditor-can-take/bailiffs/stopping-bailiffs/negotiating-your-debt-with-bailiffs/ |
| Citizens Advice credit card struggles | https://www.citizensadvice.org.uk/debt-and-money/borrowing-money/credit-cards/if-youre-struggling-to-pay-your-credit-card/ |
