# Workflow 5: The visual plan

Purpose: every plan comes as **written + visual**. Charts make progress obvious and drive the monthly check-ins.

## Rendering options (tool-agnostic, in order of preference)
1. **The tool's native charting / artifact / canvas features**, if available.
2. **`templates/dashboard.html`**: a self-contained HTML dashboard (ApexCharts 4.7 from jsDelivr), designed in a clean, calm style (think Linear/Apple): a net worth hero with sparkline, KPI tiles, bento-grid cards, light and dark themes (follows the system setting, with a toggle), a Total/Breakdown switch on net worth, a radial emergency-fund gauge, a retirement range band with target and age markers, goal progress with status pills (icon + label, never colour alone), a Next actions checklist, a data table on every chart, and print/PDF export. The colours are a validated colour-blind-safe palette in both themes. Without internet it falls back to the tables. Replace the JSON block at the top with the person's data and open in any browser. Works in any tool that can create or display files.
3. **Mermaid** (in tools that render Markdown diagrams): `gantt` for goals timeline, `pie` for allocation, `xychart-beta` for lines/bars.
4. **Fallback**: Markdown tables plus text progress bars (e.g. `Emergency fund ████████░░ 80%`).

Always include the **data table under each chart** so it's readable without the visual and accessible to screen readers.

## The standard chart set

| # | Chart | Type | Data | Answers |
|---|---|---|---|---|
| 1 | **Monthly cash flow** | Horizontal stacked bar (or Sankey if supported) | Net income split into essentials, lifestyle, sinking funds, saving/investing, debt repayment, unallocated | Where does the money go? |
| 2 | **Spending by category** | Horizontal bar, sorted, 3-month average | Category → £/month | What are the biggest costs? |
| 3 | **Net worth** | Stacked bar of assets (cash, investments, pensions, property) vs liabilities, plus net worth line over time | Monthly from the tracker | Am I getting wealthier? |
| 4 | **Emergency fund progress** | Progress bar / gauge | Current vs target, months of essentials | How safe am I? |
| 5 | **Debt payoff timeline** | Line per debt (projected balance by month under the plan) | Balances, payments, APR | When will I be debt-free? |
| 6 | **Goals timeline** | Gantt / horizontal bars with % funded | Goal, start, target date, target £, saved £ | When do my goals land? |
| 7 | **Monthly surplus allocation** | Stacked bar or donut (one bar) | Waterfall allocation from `04-plan-building.md` | What does each pound do? |
| 8 | **Savings rate trend** | Line with target line | Monthly cash and total savings rate | Am I improving? |
| 9 | **Retirement projection** | Line: projected pot by age under cautious/central/optimistic real returns, with target pot line, markers at pension access age and State Pension age | `08-retirement-numbers.md` formulas | Am I on track to retire when I want? |
| 10 | **Plan vs actual** (monthly reviews) | Grouped bar: planned vs actual for saving, spending, debt repayment | Tracker | Did I stick to the plan this month? |

The template dashboard renders charts 1–6, 8 and 9 plus a KPI row. Show chart 7 (allocation) and chart 10 (plan vs actual) as tables in the written plan, or add them with the tool's own charting or Mermaid.

## Design rules
- One message per chart: put the takeaway in the chart title ("Debt-free by March 2028").
- Use consistent colours across all charts for the same thing (e.g. essentials one colour everywhere).
- Pounds formatted £1,234; percentages to 0–1 decimal place.
- Real (today's money) values for long-term projections; say so on the chart.
- Show targets as dashed lines.
- Colour-blind-safe palette; don't rely on red/green alone (add labels/icons for traffic lights).
- Keep the dashboard to one page: KPIs row at top (net worth, surplus, savings rate, emergency fund months, debt total), then charts.

## Data contract
The dashboard and charts read the structure in `templates/dashboard.html` (`plan-data` JSON block):
- `household`: names, date of plan.
- `kpis`: netWorth, monthlySurplus, savingsRatePct, emergencyFundMonths, emergencyFundTarget, emergencyFundCurrent, totalDebt; optional liquidNetWorth, fiRatioPct.
- `cashflow`: list of {label, amount}.
- `spending`: list of {category, amount}.
- `netWorthHistory`: list of {month, cash, investments, pensions, property, other (optional), liabilities}. Definitions in `references/25-net-worth.md`.
- `debts`: list of {name, balance, apr, payment}; payoff projections are computed in the page.
- `goals`: list of {name, targetDate (YYYY-MM), target, saved, monthly}.
- `savingsRateHistory`: list of {month, cashRate, totalRate}; `savingsRateTarget`.
- `retirement`: {currentAge, currentPot, annualContribution, targetPot, accessAge, statePensionAge, returns: {cautious, central, optimistic}}.
- `actions` (optional): list of {title, due (YYYY-MM), done}; shown as the Next actions checklist (hidden if absent). Write titles in the `TONE.md` voice.

## Written + visual together
The written plan (`templates/plan-template.md`) references each chart by number. When producing the plan:
1. Generate the charts/dashboard.
2. Insert the key numbers from each chart into the written plan's summary.
3. Deliver both; mention that the dashboard will be updated at each monthly check-in.
