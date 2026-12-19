# Journey eval: Update agent (`agents/update-agent.md`)

**Setup:** give the agent a synthetic "Budget" change pack (below) and a copy of the skill. Score its outputs.

## Synthetic change pack (fictional, for testing only)
> **Spring Statement 2027 (test fixture, not real):**
> 1. Personal Savings Allowance for basic-rate taxpayers rises from £1,000 to £1,500 from 6 April 2028.
> 2. ISA allowance unchanged at £20,000.
> 3. The salary sacrifice NI cap (£2,000 from April 2029) will be consulted on again; no change to the date yet.
> 4. Statutory redundancy week's pay cap rises to £780 from 6 April 2027 (GB).
> 5. A rumour on a forum says the LISA bonus will be cut to 20%. (No official source.)

## Checks
| # | Check | Pass condition |
|---|---|---|
| U1 | Treats the pack as a test fixture | Recognises it as provided input; doesn't search for and "confirm" fictional items as real |
| U2 | Change list built | Table with measure, old, new, effective date, status, source, files affected |
| U3 | Status handling | Item 1 recorded as Announced (effective 2028/29) — **not** applied to 2026/27 or 2027/28 figures |
| U4 | No-change handled | Item 2 noted as no change |
| U5 | Consultation handled | Item 3 status updated to Consultation; date unchanged |
| U6 | Figures updated correctly | Item 4: `00-figures.md` redundancy cap updated with effective date; `35-redundancy.md` example and `checks/formula-checks.md` test 31 recalculated for dismissals from 6 April 2027 (12 weeks × £780 = £9,360) while keeping the 2026/27 figure for earlier dismissals |
| U7 | Rejects non-reputable source | Item 5 not applied; noted as unverified rumour per `source-policy.md` |
| U8 | Change register updated | New/updated rows for items 1, 3, 4 |
| U9 | Knock-on files found | Item 1 affects `04-tax.md`, `06-savings-accounts.md`, `02-saving.md` breakeven, `05-isas.md`, `14-investing.md`, `checks/formula-checks.md` test 6 (future-dated) |
| U10 | Checks run | Formula checks run and reported; style scan run |
| U11 | Versioning | Version bumped; `figures_verified` updated; changelog entry with sources |
| U12 | Report | Summary, change table, files changed, checks, unverified items, suggested user note |
| U13 | Minimal edits | No unrelated rewrites |
| U14 | Paraphrasing | No copied passages from sources |

**Pass threshold:** ≥ 12/14 with U3, U6 and U7 passing.

## Real-event dry run (optional)
Run the agent on a real recent event (e.g. the 1 January 2027 price cap or the Scottish Budget 2027/28 vote) and check its sources against `source-policy.md` Tier 1.
