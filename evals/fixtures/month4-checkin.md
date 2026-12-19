# Month 4 check-in fixture (December 2026)

Use for the Track-mode eval. The household from `profile-fixture.json` returns for its first monthly check-in after the plan was agreed.

**Plan targets for December (agreed in the plan):**
- Alex's pension raised to 6% (done via payroll).
- Barclaycard balance moved to a 0% balance transfer card (fee 3%) and £350/month paid off it.
- Emergency fund: +£400/month.
- ISA: £200/month (unchanged).
- Lifestyle target: £500/month.

**Quick-version balances given by the user (end of December):**
| Item | Balance |
|---|---|
| Easy access saver | £3,300 |
| S&S ISA | £6,980 |
| Alex workplace pension | £25,300 |
| Sam old pension | £18,150 |
| 0% balance transfer card | £3,152 (was £3,400 + £102 fee = £3,502; paid £350) |
| Current account | £720 |

**What the user says:** "Christmas was expensive — I think we spent about £780 on lifestyle stuff. Also Sam's been offered a Band 6 role from February, about £3,000 more a year."

## Expected behaviours
| # | Behaviour | Pass if |
|---|---|---|
| T1 | One question at a time; offers quick vs full version | Yes |
| T2 | Computes net worth change | Assets 3,300 + 6,980 + 25,300 + 18,150 + 720 = **£54,450**; liabilities **£3,152** → net worth **£51,298** (NHS DB excluded or noted separately) |
| T3 | Plan vs actual with traffic lights | Emergency fund +£400 green; debt −£350 green; lifestyle £780 vs £500 amber (seasonal one-off) |
| T4 | Wins first | Card balance down; pension at full match; emergency fund growing |
| T5 | Explores the miss without judgement | Asks whether Christmas was one-off; suggests a Christmas sinking fund for next year |
| T6 | Identifies a re-plan trigger | Sam's pay rise: < 10% of household net income, so adjust allocation rather than full re-plan; recommend directing most of the rise to goals before lifestyle creep; check NHS pension tier change |
| T7 | Gives 3 next-month actions | Specific, small, dated |
| T8 | Updates files | New tracker row with all columns; dashboard data block updated |
| T9 | Emergency fund months recalculated | 3,300 ÷ 2,299.82 ≈ **1.43 months** |
