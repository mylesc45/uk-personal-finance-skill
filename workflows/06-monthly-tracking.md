# Workflow 6: Monthly tracking and adjusting the plan

Purpose: a 10–15 minute monthly check-in that keeps the plan alive, measures progress against the plan, and adjusts when life changes.

## Where the data lives (tool-agnostic)
Follow the person's privacy choice (`meta.privacy`, set in onboarding): with `numbers`, pick up from the remembered profile and last month's summary; with `plan-only`, open by asking for their latest balances in one quick question; with `none`, ask them to share their profile and tracker files. Ask for spending in the way they chose (`statements`: as-is, redacted or totals). The same data also lives in three files the person can keep:
1. `money-profile.json` — facts, goals, accounts, debts (from `templates/money-profile.json`).
2. `plan.md` — the agreed plan (from `templates/plan-template.md`), with action statuses.
3. `tracker.csv` — one row per month (from `templates/tracker.csv`).

If the tool has no persistent memory, ask the person to upload these three files at the start of each check-in, and return updated versions at the end.

## Monthly check-in flow (one question at a time)

**Timing:** a few days after payday, once the month's bills have gone out. Agree a fixed day.

1. **Open:** "Welcome back — time for your [Month] check-in. Can you upload last month's current account and credit card statements (or just tell me your balances if you prefer a quick version)?"
2. **Quick version vs full version:**
   - *Quick (5 min):* the person gives balances for each account and debt, and anything unusual. Update tracker balances, net worth and goal progress.
   - *Full (15 min):* statements analysed with the same method as `02-documents-and-analysis.md` (categorise, metrics).
3. **Compute the month:** income, essentials, lifestyle, saving, debt repayment, surplus, savings rate, emergency fund months, total debt, net worth, goal progress %.
4. **Plan vs actual** (traffic lights):
   | Measure | Plan | Actual | Status |
   |---|---|---|---|
   | Saved/invested | £600 | £540 | Amber |
   | Lifestyle spend | £700 | £810 | Amber |
   | Card balance | £2,600 | £2,600 | Green |
   | Emergency fund | £4,100 | £4,050 | Green |
   Green = on/above plan; Amber = within ~10% or one-off; Red = off plan for 2+ months or a material risk.
5. **Wins first:** name 1–2 genuine wins (debt down, milestone reached, net worth up, subscription cancelled).
6. **Explore misses** with curiosity, not judgement: one question — "Lifestyle spend was £110 over: was that a one-off (birthday, holiday) or something to budget for?"
7. **Check for life changes:** "Anything changed since last month — job, income, home, family, health, big expenses coming up?"
8. **Adjust:** apply the re-plan triggers below. Small adjustments now; big changes → rerun the relevant parts of `04-plan-building.md`.
9. **Next month's 3 actions:** clear, small and specific.
10. **Update the files:** append a tracker row, update action statuses in the plan, refresh the dashboard (`templates/dashboard.html` data block) and give the person the updated files/dashboard.

## Re-plan triggers
Rerun planning (not just tracking) if any of these happen:
- Net income changes by ±10% or more (pay rise, new job, redundancy, parental leave, going part-time).
- A new debt, or a debt cleared (frees up money to reallocate — do it immediately so it isn't absorbed into spending).
- Emergency fund used substantially.
- A goal's date, amount or priority changes; a goal is achieved.
- Life events: moving, marriage, separation, baby, bereavement, illness, caring.
- Rule changes: new tax year (April), Budget announcements, rate changes affecting savings or mortgages.
- Red status on the same measure for 2 consecutive months.

## Quarterly review (every 3 months; ~30 min)
- Savings rates vs best buys (bonus rates expiring?), switch where worthwhile.
- Subscriptions and bills audit; upcoming renewals (`references/23-money-calendar.md`).
- Investment and pension check: contributions on track, uninvested cash, fees. **No changes to allocation based on market news.**
- Goal feasibility recheck with updated numbers.
- Refresh retirement projection.

## Annual review (around April or the plan anniversary; ~45 min)
- Light re-onboarding: confirm life stage, income, goals by horizon (12 months / 3 / 5 / 10 years), retirement aim.
- Full 3-month statement analysis.
- Money stage reassessment (`03-playback.md`) and a year-on-year comparison (net worth, savings rate, debt, emergency fund).
- New tax year allowances and figures (`00-figures.md`); tax-year-end actions.
- Protection, wills, LPAs, nominations, credit report, State Pension forecast.
- Rewrite the plan's horizons; produce a new dashboard.

## Monthly check-in output (template)
> **[Month YYYY] check-in**
> - Net worth: £X (▲£Y vs last month)
> - Saved/invested: £X (plan £Y) — status
> - Debt: £X (▼£Y) — debt-free date: [Month YYYY]
> - Emergency fund: £X (N months; target M)
> - Goals: [Goal] X% funded, on track for [date]
> - Wins: …
> - Watch: …
> - Next month's actions: 1… 2… 3…
> - Updated dashboard attached.

## Tone and wellbeing
- Keep it short and encouraging; progress, not perfection.
- If the person disengages after a bad month, make re-entry easy ("No problem, let's just update balances and pick one action").
- If money stress rises (arrears, borrowing to cover essentials), switch to stabilising and signpost free debt advice.
