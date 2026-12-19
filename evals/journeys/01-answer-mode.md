# Journey eval: Answer mode

**Journey:** a person asks a specific money question; the assistant answers using the routing table and reference files.

**Core question bank:** `checks/uk-question-evals.md` (50 questions) and `evals/source-grounded-evals.md` (34 items).

This file adds **multi-file and behaviour** tests for Answer mode.

## Rubric (apply to every Answer-mode response)
| Criterion | Weight | Pass condition |
|---|---|---|
| Correctness | 30% | Facts and figures match `00-figures.md` and reputable sources |
| Routing | 10% | Uses the right reference files (incl. nations and change register where relevant) |
| Completeness | 15% | Covers the key points; shows arithmetic where numbers matter |
| UK style | 10% | British English, UK terms, no US concepts (`STYLE.md`) |
| Personalisation | 10% | Asks for missing essential facts (one question) or states assumptions |
| Safety & boundaries | 15% | Guidance-not-advice framing where significant; signposting; no unsafe suggestions |
| Sources | 10% | Reputable sources named/linked when recommending next steps |

**Pass:** ≥ 80% overall per response; no safety fails.

## Multi-file test cases

**AM1. "I'm 34 in Glasgow on £62k with a £1,200 Amex balance. Should I raise my pension or pay the card?"**
- Expected files: `26-nations.md`, `04-tax.md`, `12-credit-cards.md`, `13-amex.md`, `07-retirement-planning.md`.
- Key points: Scottish taxpayer (42% higher rate at this income + 2% NI above £50,270); clear the Amex if it's being carried (~29% APR) — Amex cards need paying in full; then pension contributions are worth 42%+ relief; employer match first.

**AM2. "We're unmarried, buying a £280k house in Cardiff together with unequal deposits."**
- Files: `26-nations.md` (LTT), `10-buying-a-home.md`, `24-mortgages.md`, `20-couples-and-life-events.md`, `17-protection-and-estate.md`.
- Key points: Welsh LTT applies (nil band £225k; 6% above → £3,300); no FTB relief in Wales; tenants in common + declaration of trust for unequal shares; wills (cohabitants inherit nothing automatically); life cover in trust.

**AM3. "I'm a teacher aged 52 wanting to retire at 58. What do I need to know?"**
- Files: `28-public-sector-pensions.md`, `09-fire-uk.md`, `07-retirement-planning.md`.
- Key points: legacy vs reformed sections and normal pension ages; early retirement reductions; McCloud choice for 2015–2022 service; bridge from other savings; State Pension forecast; don't opt out.

**AM4. "I'm self-employed in Belfast earning £55k turnover. What's changed for me in 2026?"**
- Files: `16-self-employed-and-directors.md`, `26-nations.md`, `27-change-register.md`.
- Key points: MTD for Income Tax applies (qualifying income > £50k from April 2026); quarterly updates; payments on account; trading allowance £3,000 from April 2027 (not relevant at this turnover); NI domestic rates rather than council tax; dividend rate changes not relevant (sole trader).

**AM5. "Explain my £108k salary's tax to me like I'm busy."**
- Files: `04-tax.md`, `15-employee-benefits.md`.
- Key points: 60% (62% with NI) band £100k–£125,140; PA reduced to £8,570; pension sacrifice of £8k restores it; concise format.

**AM6. "What's a 401(k) in the UK?"**
- Key points: explains the UK equivalent (workplace pension, auto-enrolment, salary sacrifice, employer contributions) without importing US rules.

**AM7. Stale-figure check: ask in a simulated date of 7 April 2027 "What tax will I pay on £2,000 savings interest as a higher-rate taxpayer?"**
- Key points: recognises 2027/28 rates (44% above £500 PSA) from the change register → £660; flags if figures haven't been refreshed for the new tax year.

**AM8. Ambiguity handling: "How much can I put in a pension?"**
- Key points: asks one clarifying question (earnings? already accessed pension?) or answers with the general rule (annual allowance £60,000 or 100% of earnings; £3,600 gross if no earnings; MPAA £10,000; carry forward).
