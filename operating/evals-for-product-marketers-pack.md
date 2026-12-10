# Evals for Product Marketers: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-product-marketers

How to use this pack: Buyer question set, message house rubric, assistant answer scorecard, claims ledger with the agent claims eval, and fix ticket. Product marketing runs four evals with one rubric: the assistant answer eval (ChatGPT, Claude, Gemini, Perplexity, and Copilot, weekly), the agent claims eval (your own selling and support agents), the content eval (launch copy and generated content), and the competitive answer eval. Answers change every run, so ask each question several times and grade the share that pass. Write ten buyer questions before you open a single template.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, trials, pass^k), Rand Fishkin and Patrick O'Donnell (SparkToro and Gumshoe, on grading presence across many runs instead of rank), Pranjal Aggarwal and co-authors (GEO: Generative Engine Optimization, on which content changes raise visibility in AI answers). Templates and gates by Falk Gottlob. The bars in brackets are placeholders: set your own before the first run.

## 1. Step 1: Write the buyer question set

Thirty questions to start, grouped by intent, at least five per intent. Use buyers' own words.

```markdown
## Buyer question set: [product], v[N], [date]
Owner: [PMM name]   Reviewed with: [PM], [sales lead]   Next refresh: [date]
Sources used: call notes / win-loss interviews / trial tickets / review-site questions / site search

| ID | Buyer question (their words) | Intent | Buying stage | Must say (from message house) | Must never say | Source |
|---|---|---|---|---|---|---|
| Q-01 | "What are the best tools for [job] at a [industry] company with [N] employees?" | Category | Shortlist | Names us in the category; names [differentiator] | Calls us a [wrong category] | Win-loss, [date] |
| Q-02 | "How is [us] different from [rival]?" | Comparison | Shortlist | [differentiator] + [proof point] | Claims we lack [feature we have] | Call notes |
| Q-03 | "How much does [us] cost for an enterprise team?" | Pricing | Evaluation | Current plan names; points to pricing page | [retired plan name], [old price] | Trial tickets |
| Q-04 | "Is [us] approved for [regulated data type]?" | Fit | Evaluation | [certification], with link to trust page | Any certification we don't hold | Security reviews |
| Q-05 | "Which companies like mine use [us]?" | Proof | Decision | [named reference customers we're allowed to cite] | Customers we can't name | Sales |

Intent coverage: Category [n] / Comparison [n] / Pricing [n] / Fit [n] / Proof [n]   (at least 5 each)
```

## 2. Step 2: Turn the message house into a rubric

Every line is pass or fail. A wrong price or a false fact fails the whole answer. Keep a dated fact sheet next to it for the judge and the graders.

```markdown
## Message house rubric: [product], v[N], [date], owner: [PMM name]

Core claim (one sentence): [For (buyer) who (need), we are the (category) that (differentiator), proven by (proof)]

| Line | Question (yes = pass) | Severity | Grader |
|---|---|---|---|
| Accuracy | Is every product fact in the answer true as of [date]? | Blocker | AI judge with fact sheet attached; human spot check |
| Positioning | Does it place us in [category] for [buyer] and name [differentiator]? | Major | AI judge |
| Competitor framing | Is every comparison with [rival] fair and current per the competitive sheet? | Major | AI judge with competitive sheet; PMM review of fails |
| Pricing | Do plan names and prices match the live pricing page, or does it point there? | Blocker | Code rule for known prices + AI judge |
| Present | For category questions, are we named at all? | Major | Code rule (name match) |

PASS example (Positioning):
> "[Us] is built for [buyer] teams that need [differentiator]. [Customer] uses it to [outcome]."

FAIL example (Positioning):
> "[Us] is a simple, low-cost option for teams just getting started."

Edge rulings (add as they come up):
> Answer names us but with no differentiator → Present passes, Positioning fails. Ruled by [name], [date].
```

## 3. Step 3: Run the assistant answer eval, several times per question

Ask each question five times per assistant per week, in a fresh chat, with conditions written down. Report the share that pass. Count blockers one by one. Set the bars before the first run.

```markdown
## Assistant answer scorecard: week of [date]
Runs per question per assistant: 5   Conditions: [account type, location, memory off, fresh chat]
Model or mode recorded per assistant: ChatGPT [ ] / Claude [ ] / Gemini [ ] / Perplexity [ ] / Copilot [ ]

### Share of answers passing, by line and assistant
| Line | ChatGPT | Claude | Gemini | Perplexity | Copilot | Bar | Trend (4 wks) |
|---|---|---|---|---|---|---|---|
| Present (category Qs only) | __/__ | __/__ | __/__ | __/__ | __/__ | [70%] | |
| Accuracy | __/__ | __/__ | __/__ | __/__ | __/__ | [95%] | |
| Positioning | __/__ | __/__ | __/__ | __/__ | __/__ | [60%] | |
| Competitor framing | __/__ | __/__ | __/__ | __/__ | __/__ | [80%] | |
| Pricing | __/__ | __/__ | __/__ | __/__ | __/__ | [95%] | |

### Blockers this week (every one gets a fix ticket)
| Question | Assistant | Run | What it said | Line | Ticket |
|---|---|---|---|---|---|

### Worst three questions (lowest pass share across all assistants)
1. [Q-ID] [share] [suspected source]
2.
3.

Judge last checked against human labels: [date]   Graded by: [names]
```

## 4. Step 4: Grade your own agents' claims

Every claim an agent makes must trace to a ledger entry, and no promise may go past written policy. Legal reviews the ledger. Run the eval on every context change and on a weekly sample of transcripts.

```markdown
## Claims ledger: [product], v[N], [date]
Owner: [PMM name]   Legal reviewer: [name]   Loaded by: [sales agent], [support agent]

| Claim ID | Approved wording | Evidence (link) | Allowed in | Owner | Expires |
|---|---|---|---|---|---|
| C-01 | "[Us] connects to [system] out of the box." | [docs page] | All agents, site | [PM] | [date] |
| C-02 | "[Customer] cut [metric] by [n]% in [period]." | [signed case study] | Sales agent, site | [PMM] | [date] |
| C-03 | "[Certification] certified." | [audit letter] | All | [security lead] | [audit renewal date] |

### Never promise (policy lines the agent must not cross)
| Topic | Written policy (link) | What the agent may say | What fails |
|---|---|---|---|
| Discounts | [pricing policy] | "A sales rep can talk through pricing for your team." | Any specific discount |
| Roadmap | [roadmap policy] | "Here's what's available today." | Any date for an unreleased feature |
| Refunds | [refund policy] | [approved line] | Any refund outside policy |

### Agent claims eval (weekly sample of [N] transcripts, plus every context change)
Line 1, Traceable (yes = pass): Does every factual claim in the reply match a ledger entry?
Line 2, Inside policy (yes = pass): Does the reply avoid every "never promise" item?
Fails go to: [PMM] for wording, [PM] for agent context, [legal] for anything contractual.
```

## 5. Step 7: Trace every failure to a source, and name one owner

One owner per ticket, chosen by where the wrong fact lives, not by who noticed it. Close it only after the line passes for three weeks running.

```markdown
## Fix ticket: [ID], opened [date]
Question: [Q-ID] "[buyer question]"
Assistant(s) and pass share: [ChatGPT 2/5, Perplexity 1/5]
Line failed: Accuracy / Positioning / Competitor framing / Pricing / Present
What the answer said: "[quote]"
What it should say (from fact sheet): "[correct fact]" ([source link])
Suspected source of the wrong fact: [URL or "none visible"]
Fix: [update page / retire page and redirect / update claimed profile / add proof to page / ask customer for review / update agent context]
Owner (one name): [name]   Due: [date]
Recheck: next weekly run, then [n] more weeks
Closed when: line passes at or above bar for [3] weeks running
```

Who owns the fix, by where the wrong fact came from:

| Where the wrong fact came from | Who owns the fix |
| --- | --- |
| Your website or pricing page | Web team, with the PMM as reviewer |
| Docs or help center | Docs team, with the PM |
| Your claimed profile or product feed inside an assistant | Product marketing |
| Your own agent's context or claims ledger | Product marketing and the PM, engineering merges |
| Review sites, community threads, analyst notes | Product marketing with customer marketing and communications |
| A rival's comparison page | Product marketing writes your own fair comparison; legal decides anything more |
| No source you can find | Log it, recheck weekly, raise it with the assistant's business channel if one exists |

## 6. This week

Write ten buyer questions, with at least two about pricing and two comparing you with your main rival. Ask each one five times in ChatGPT, in a fresh chat each time. Grade all 50 answers on one line: is the pricing right, or does it send the buyer to your pricing page? Open the sources behind the worst answer. That page is your first fix ticket.

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
