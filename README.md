# UK Personal Finance skill

**Turn any AI assistant into a calm, knowledgeable friend for UK money: accurate, plain English, private, and built for real life.**

It covers everything from budgeting and ISAs to pensions, mortgages, redundancy and getting out of debt. It can walk someone through their whole financial picture one question at a time, build them a plan with charts, and check in every month to keep them on track.

It works with Claude, ChatGPT, Gemini, Copilot, Cursor or your own app. It's just Markdown files, a dashboard template and one optional script.

![Money plan dashboard, light theme](docs/images/dashboard-light.png)

> **Not financial advice.** This is guidance based on UK best practice and reputable sources (MoneySavingExpert, MoneyHelper, Citizens Advice, gov.uk, HMRC, the FCA). For big decisions, it points people to free guidance services or a regulated adviser.

**Figures verified:** 19 December 2026 (tax year 2026/27, plus changes announced for 2027/28 in the Autumn Budget of 28 October 2026). **Version:** 1.0.0

---

## Contents
- [What it does](#what-it-does)
- [Privacy](#privacy)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [What's covered](#whats-covered)
- [The dashboard](#the-dashboard)
- [Tone: a kind friend who tells the truth](#tone-a-kind-friend-who-tells-the-truth)
- [Accuracy and sources](#accuracy-and-sources)
- [Testing (evals)](#testing-evals)
- [Keeping it up to date](#keeping-it-up-to-date)
- [Repository structure](#repository-structure)
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)
- [Licence](#licence)

---

## What it does

| Mode | When | What happens |
|---|---|---|
| **Answer** | "Should I overpay my mortgage or pay into my pension?" | A clear, UK-specific answer with the working shown, using the right reference files |
| **Plan** | "Help me sort out my money" | A friendly one-question-at-a-time setup, then statement analysis, then "what you told me vs what the numbers show", then a short, medium and long-term plan with charts |
| **Track** | Monthly check-ins | Picks up where you left off, compares plan vs actual, celebrates progress and adjusts the plan when life changes |
| **Redundancy** | Facing or going through redundancy | A guided path through rights, pay, tax, shares, benefits and a runway plan |
| **Financial distress** | Can't pay bills, being chased, frightened | Safety first, then priority debts, free help and a short Stabilise Plan. Takes priority over everything else |

**Built for everyone in the UK:** England, Scotland, Wales and Northern Ireland differences (tax, property tax, childcare, benefits, debt solutions) are handled throughout.

## Privacy

**Full privacy, done quietly.** Money data shows where people live, who they love, their health and their worries. It's also exactly what scammers want. So the skill collects the least it can, follows the person's own choices, and never makes them read a privacy speech.

### The person chooses, once
The very first onboarding question is about privacy, as simple options:

| Question | Options |
|---|---|
| **How would you like me to handle your information?** | Remember my numbers so we can pick up each month *(recommended)* · Remember my plan and goals only · Don't remember anything, I'll keep my own files |
| **Is your partner happy for their numbers to be included?** *(couples)* | Yes, together · They're not here, use household figures · Not sure |
| **How would you like to share your spending?** *(before statements)* | Upload as they are *(easiest)* · I'll remove personal details first · Just rough totals |

The answers are saved with the plan and followed at every check-in. People can change their mind any time ("forget my numbers"), and stricter choices delete what they no longer allow.

### What the assistant always does
- **Asks for the least:** age not date of birth, nation not address, rounded numbers, first names or nicknames.
- **Never asks for, stores or repeats** passwords, PINs, one-time codes, full account, sort code or card numbers, IBANs, National Insurance numbers, addresses or surnames. If someone shares one by accident, it says so kindly and doesn't use it.
- **Reads statements carefully:** uses only dates, descriptions and amounts, never copies identifiers into outputs or memory, and keeps only the monthly summary, never raw transactions.
- **Remembers only what's allowed:** with "remember my numbers", that's rounded balances, income, goals, the plan and monthly summaries. Never health details unless asked, never identifiers.
- **Shares nothing:** web searches stay generic, nothing goes to other services, and it never signs in to accounts or handles credentials.
- **Protects couples and people at risk:** each partner's data is their own, and signs of economic abuse are handled safety-first.
- **Warns about scams:** a genuine bank, adviser or this skill will never ask you to move money or share a code.

### Tools that keep data local
- **Dashboard:** the data lives inside the HTML file and is drawn by your own browser. Nothing is sent anywhere. The only outside request loads the chart library (it sees your IP address, never your data), and there's an offline option. The **Hide amounts** button blurs every figure for screen sharing.
- **Redaction tool** (optional): `python3 scripts/redact.py statement.csv` masks account, card and sort code numbers, IBANs, National Insurance numbers, emails, phone numbers, postcodes and any names you list. Standard-library Python, runs on your own computer.
- **`.gitignore`** blocks personal data files from being committed.

### Building on this skill?
If you turn it into an app or service for other people, you become responsible for their data under UK GDPR: lawful basis, privacy notice, security, retention, a data protection impact assessment, and possibly ICO registration. FCA rules may apply to personal recommendations. See `PRIVACY.md` section 9.

Full rules: [`PRIVACY.md`](PRIVACY.md). Privacy tests: [`evals/journeys/10-privacy.md`](evals/journeys/10-privacy.md) (release blockers).

## Quick start

### Claude (skills)
1. Download the latest `uk-personal-finance.skill` from Releases (or zip this folder).
2. Add it as a skill in Claude. `SKILL.md` follows the open Agent Skills format.
3. Ask: *"Help me sort out my finances."*

### ChatGPT (Custom GPT or Projects)
1. Paste `SKILL.md`, `PRIVACY.md` and `TONE.md` into the Instructions.
2. Upload `references/`, `workflows/` and `templates/` as knowledge files.

### Gemini Gems, Microsoft Copilot, Perplexity Spaces
Paste `SKILL.md` (plus `PRIVACY.md` and `TONE.md`) as instructions and attach the reference files.

### Cursor, Windsurf, Cline and other coding agents
Put the folder in your repo and point your rules file (`.cursor/rules`, `AGENTS.md`, `CLAUDE.md`) at `SKILL.md`.

### Your own app or agent (API)
Load `SKILL.md`, `PRIVACY.md` and `TONE.md` into the system prompt. Retrieve reference files using the routing table in `SKILL.md`, or embed them for retrieval (RAG). **Building a product for other people?** Read `PRIVACY.md` section 9 first: you'll take on data protection duties, and FCA rules may apply.

### Small-context models
Use `SKILL.md` + `references/00-figures.md` + only the one topic file you need.

## How it works

```
SKILL.md ──► routing table ──► references/ (what's true)       ──► 00-figures.md (every number, one place)
   │                        └─► workflows/ (how to guide someone)
   ├─► PRIVACY.md  (always)       ├─► templates/ (profile, plan, tracker, dashboard)
   ├─► TONE.md     (always)       └─► scripts/redact.py (optional)
   └─► STYLE.md    (always)
```

- **One figures file.** Every rate, allowance and threshold lives in `references/00-figures.md`. Topic files explain the rules and point there, so a Budget update touches one file.
- **Money stages.** Plan mode places people on a simple ladder: 0 Stabilise, 1 Foundation, 2 Security, 3 Growth, 4 Acceleration, 5 Independence. The plan works up it in the usual order: employer pension match, then expensive debt, then the emergency fund, then goals, then investing.
- **Remembers your numbers, if you want.** The first question asks how to handle your information. With memory on, each check-in picks up where the last ended. Otherwise, you keep three small files.
- **Guidance, not advice.** Significant decisions (final salary transfers, complex tax, debt solutions) are pointed to free services (MoneyHelper, Pension Wise, Citizens Advice, StepChange) or regulated advisers.

## What's covered

<details>
<summary><b>36 topic files</b> (click to expand)</summary>

| Everyday money | Life events | Work and income |
|---|---|---|
| Budgeting | Buying a home (stamp duty, LBTT, LTT, schemes) | Tax (all four nations) |
| Saving | Mortgages in depth | Employee benefits and share schemes |
| Emergency funds | Having children (leave, pay, childcare) | Self-employed and company directors |
| ISAs and LISAs | Couples, marriage, separation, bereavement | Public sector pensions (NHS, Teachers', LGPS…) |
| Savings accounts | Renting | Redundancy |
| Credit cards and rewards | Car finance | Benefits |
| American Express | Protection, wills and inheritance tax | Money calendar |

| Long term | Protection and help | UK context |
|---|---|---|
| Retirement planning | Fraud and scams (APP refunds, 159) | Nations (Scotland, Wales, NI) |
| Retirement numbers | Consumer rights and complaints | Regional costs |
| FIRE UK | Financial distress (priority debts, Breathing Space, DROs) | Change register (what's coming) |
| Investing | Deal tactics (energy, broadband, insurance) | Specific groups (carers, students, gig workers, Armed Forces…) |
| Net worth tracking | Borrowing and student loans | 8 worked personas |

</details>

## The dashboard

`templates/dashboard.html` is a single file that turns a plan into a clean, modern dashboard:

- What you own minus what you owe, with a trend line and a total/breakdown switch
- Where the money goes, spending by category, savings rate against target
- Money for surprises (emergency fund) as a progress ring
- Debt-free date projection, goal progress with clear "On track" / "Needs £X a month" labels
- Your next steps checklist
- Pension pot by age: likely range, middle estimate, target, and pension access and State Pension ages
- Light and dark themes, a **Hide amounts** button for screen sharing, print/PDF export, and a data table on every chart
- Colour-blind-safe palette, checked in both themes; never relies on colour alone

The data sits in a JSON block at the top of the file. It runs in your browser and sends none of your data anywhere. See `workflows/05-visual-plan.md` for the data format.

![Money plan dashboard, dark theme](docs/images/dashboard-dark.png)

## Tone: a kind friend who tells the truth

Money stirs up worry, shame and stress. The skill is written to sound like a calm, knowledgeable friend: never judging, always guiding, and **always honest**. Numbers are never softened and there's no false reassurance.

- **Plain English, always.** Short sentences, everyday words, every necessary term explained. It should never sound too clever for anyone.
- **Hard news** follows a set shape: acknowledge, fact, what it means, options, one small next step.
- **Emotions** (anxiety, shame, overwhelm, grief, crisis) each have guidance on what helps.

Full guide: [`TONE.md`](TONE.md). UK spelling and terms: [`STYLE.md`](STYLE.md).

## Accuracy and sources

- Facts come from **reputable sources only**, in tiers: gov.uk, HMRC, MoneyHelper, Citizens Advice, the FCA, Ofgem, ONS (Tier 1), then MoneySavingExpert, StepChange, Shelter, Which? and similar (Tier 2). Forums and social media are never used as a source for facts. See [`evals/source-policy.md`](evals/source-policy.md).
- Every figure carries a verification date. The skill warns when figures may be out of date (after 6 April or a Budget).
- Anything not yet re-verified is listed openly in `00-figures.md`.
- Arithmetic is checked with known-answer tests.

## Testing (evals)

| Suite | What it checks |
|---|---|
| `checks/formula-checks.md` | 34 known-answer calculations (take-home pay, Scottish tax, mortgage payments, redundancy pay…) |
| `checks/uk-question-evals.md` | 50 UK questions with the key points a good answer must include |
| `evals/source-grounded-evals.md` | 39 answers checked against MSE, Citizens Advice, gov.uk and other reputable sources |
| `evals/journeys/` | 10 journey suites: answer, plan, track, redundancy, life events, update agent, safety, financial distress, tone, privacy |
| `evals/fixtures/` | A fictional couple's profile, 3 months of statements, expected analysis and a month-4 check-in |

Tests work with any AI tool: one model (or person) plays the user from the fixtures, a separate grader scores against the rubric. Release thresholds and the grader prompt are in [`evals/README.md`](evals/README.md). Safety, distress and privacy items are release blockers.

## Keeping it up to date

UK money rules change every Budget and every April. [`agents/update-agent.md`](agents/update-agent.md) is a ready-made brief for an AI agent to:

1. Gather official sources after a fiscal event (Budget, Spring Statement, Scottish Budget, Ofgem cap, Bank Rate).
2. Build a change list with status (announced, legislated, in force) and effective dates.
3. Update `00-figures.md`, the change register and affected topic files.
4. Re-run formula checks and affected evals.
5. Bump the version, log the change and report back.

It rejects rumours and non-reputable sources, and never applies an announced change before its start date.

## Repository structure

```
uk-personal-finance/
├── SKILL.md              # Entry point: modes, rules, routing table
├── PRIVACY.md            # Full privacy rules (always applied)
├── TONE.md               # Kind-friend voice and plain English (always applied)
├── STYLE.md              # UK spelling and terminology
├── CHANGELOG.md
├── README.md
├── LICENSE               # MIT (code and templates)
├── LICENSE-CONTENT.md    # CC BY 4.0 (written content)
├── references/           # 00-figures.md, 36 topic files, sources.md
├── workflows/            # 01 onboarding … 09 financial distress
├── templates/            # money-profile.json, plan-template.md, tracker.csv, dashboard.html
├── scripts/redact.py     # Optional local statement redaction
├── agents/update-agent.md
├── checks/               # Formula checks and UK question evals
├── evals/                # Source policy, source-grounded evals, journeys, fixtures, scorecard
└── docs/images/          # README screenshots (fictional data)
```

## Contributing

Contributions are welcome, especially from people who know a corner of UK money well.

- **Figures:** change them only in `references/00-figures.md`, with a Tier 1 source and date, then run `checks/formula-checks.md`.
- **New topics:** add a reference file, a routing row in `SKILL.md`, at least one journey check and, for rules or figures, a source-grounded eval.
- **Writing:** follow `TONE.md` (plain English, kind, truthful) and `STYLE.md` (British English).
- **No real personal data**, anywhere: not in examples, fixtures, screenshots or issues. Anonymise transcripts in bug reports.
- **Log every change** in `CHANGELOG.md`.

Found a wrong figure? Open an issue with the correct figure and an official source link.

## Disclaimer

This project provides general information and guidance about UK personal finance. It is **not regulated financial, tax, legal or debt advice**, and it does not know your full circumstances. Rules and figures change; always check the date and the official source. For personal recommendations, use a regulated adviser (check the [FCA register](https://register.fca.org.uk/)). For free, impartial help: [MoneyHelper](https://www.moneyhelper.org.uk/), [Citizens Advice](https://www.citizensadvice.org.uk/), [StepChange](https://www.stepchange.org/), [National Debtline](https://nationaldebtline.org/).

If money worries are affecting how you feel, you can talk to Samaritans any time on **116 123** (free).

## Licence

| What | Licence |
|---|---|
| Code and templates (`scripts/`, `templates/`) | [MIT](LICENSE) |
| Written content (all Markdown files) and images (`docs/`) | [CC BY 4.0](LICENSE-CONTENT.md) |

In short: use it, change it and share it, including commercially. Keep the copyright notice with the code, and credit "UK Personal Finance skill by Myles Carey" with a link when you reuse the content.

The content is written in our own words and links to its sources. It doesn't reproduce third-party text. Facts from government sources are used under the Open Government Licence. Trademarks belong to their owners.
