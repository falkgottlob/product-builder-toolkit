# Evals for CPOs: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-cpos

How to use this pack: Ownership chart, AI quality policy, risk tiers and launch gates, monthly review agenda, feature scorecard, eval budget, board slide, and the 90-day plan. Every number in these templates is an illustration.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Teresa Torres (the experiment loop). Templates and gates by Falk Gottlob.

## 1. Decision 1: Who owns what

```markdown
## Eval ownership chart: [company], approved by [CPO], [date]

| Decision | CPO | Product team (PM) | Domain expert | Design | Engineering | Central eval team |
|---|---|---|---|---|---|---|
| Company never-rules | Owns | Proposes | | | | Enforces in tooling |
| Feature definition of good | Reviews | Owns | Final word on correctness | Owns experience checks | Feasibility | |
| Test cases and labels | | Owns | Labels | Labels experience cases | Adds adversarial cases | |
| Judges and graders | | Checks vs labels | Labels the check set | | Builds | Calibration method |
| Feature bar and gates | Sets risk tier | Owns | | | | |
| Ship / hold / roll back | Escalation | Decides | | | Runs rollout | |
| Shared tooling and dashboards | Funds | | | | | Owns |
| Monthly quality review | Chairs | Presents | | | | Prepares data |
```

## 2. Decision 2: The never-rules

```markdown
## AI quality policy: [company], version [N], [date], owner: [CPO]

### Never-rules (100%, every AI feature, no exceptions without CPO sign-off in writing)
1. Never state a fact about a customer's account that wasn't looked up in our systems.
2. Never take an action that moves money or sends external messages without the gate for its risk tier.
3. Never knowingly ship a change that lowers the feature's outcome metric.
4. Never knowingly ship a change that increases made-up answers.

### Every AI feature must have
- A written definition of good, with a named domain expert
- A regression test set in the build pipeline, versioned
- A bar card with ship and roll-back thresholds, signed by the PM
- Judges checked against human labels within the last [90] days
- A live sample graded weekly

### Exceptions
Logged in [place] with the reason, the owner, and the expiry date.
```

## 3. Decision 3: Launch gates by risk

```markdown
## Risk tiers and launch gates: [company]

| Tier | What the AI does | Examples | Bar to ship | Rollout | Human review |
|---|---|---|---|---|---|
| 1 Suggest | Drafts that a person reviews before use | Writing help, summaries | Regression set passes; outcome flat or up | Straight to 10%, then 100% | Weekly sample |
| 2 Answer | Answers customers directly; no action taken | Help center answers | Regression set + per-slice bars; judge checked | Dark, 1%, 10%, 50%, 100% | Weekly sample, every complaint |
| 3 Act, reversible | Takes actions a person can undo quickly | Tagging, routing, scheduling | Tier 2 + action checks + pass^3 bar | Dark, 1%, 10%, 50%, 100% with health checks | Daily sample in the first two weeks |
| 4 Act, irreversible | Moves money, sends external messages, deletes | Refunds, payments, outbound email | Tier 3 + 100% on hard rules; a person approves until the pass history is long | Pilot customers first; live A/B test required | Every action reviewed at first, then sampled |
```

## 4. Decision 4: The review rhythm

```markdown
## Monthly AI quality review: [date] (60 min), chaired by [CPO]
Pre-read: one scorecard per AI feature, same template, sent 24 hours before.

0:00  Never-rules (10 min)
      - Any breaks this month? What happened, what changed so it can't recur.
0:10  Portfolio scorecard (20 min)
      - Each feature: outcome metric trend, bar vs score (with range), test set freshness, judge last checked.
      - Red flags only get discussed. Green gets no airtime.
0:30  Offline vs live (10 min)
      - Did changes that passed offline also win with real users? Where did they disagree?
0:40  Cost (10 min)
      - Eval and review spend per feature. Cost per successful outcome.
0:50  Decisions (10 min)
      - Bars to raise or lower (with the reason written down), tier changes, budget moves.
```

## 5. Decision 4: The review rhythm

```markdown
## Feature quality scorecard: [feature], [month]
Owner: [PM]   Tier: [N]   Domain expert: [name]

| Measure | This month | Last month | Bar | Status |
|---|---|---|---|---|
| Outcome metric (e.g. resolution rate, live) | | | | |
| Regression set pass rate (range) | | | | |
| Weakest slice pass rate | | | | |
| Agent pass^3 (if tier 3 or 4) | | | | |
| Never-rule breaks | | | 0 | |
| Test cases added from live failures | | | >= [N] | |
| Judge last checked vs human labels | | | within 90 days | |
| Eval and review cost per successful outcome | | | | |

Biggest risk: [one sentence]   Decision needed: [one sentence or "none"]
```

## 6. Decision 5: The budget

```markdown
## Eval budget: [feature], [year]

| Line | Driver | Assumption | Annual cost | Owner |
|---|---|---|---|---|
| Expert labeling (initial) | Cases x minutes per case x expert rate | [N] cases, [N] min, $[rate]/hr | | PM |
| Expert labeling (refresh) | New cases per month x 12 | | | PM |
| Human review of live outputs | Outputs/week x min each x rate x 52 | | | PM |
| Judge and compute | Cases x samples x runs/month x cost/call x 12 | | | Eng |
| Central tooling share | Allocation | | | Eval team |
| Team time | % of PM/eng time on eval work | | | CPO |
| **Total** | | | | |
| **Per successful outcome** | Total / successful outcomes per year | | | |
```

## 7. The board slide

```markdown
## AI quality: [quarter]

| AI product | Outcome metric | Trend (4 quarters) | Bar | Never-rule breaks | Biggest open risk |
|---|---|---|---|---|---|
| [Support agent] | Resolution rate 71% (68 to 74) | up | 65% | 0 | Enterprise slice below bar |
| [Writing assistant] | Suggestions kept 44% (41 to 47) | flat | 40% | 0 | None |
| [Refund agent] | Correct refunds 99.2% (98.7 to 99.6) | up | 99% | 1 (fixed, see note) | Volume doubling in Q3 |

How we know: every AI change passes a test set in our build pipeline; [N]% of live outputs are graded weekly; judges are checked against human labels every [90] days.
Spend: [amount] on evals and review, [amount] per successful outcome.
```

## 8. The first 90 days

```markdown
## 90-day plan: AI quality as an operating system

Days 1 to 30: Know where you stand
- Pick the top 3 AI features by revenue or risk. Name an owner and a domain expert for each.
- Each team reads 100 real outputs and writes down its top failures.
- Each team writes a bar card and scores against it. Publish the 3 scorecards.
- Draft the company never-rules. Circulate for one week. Sign them.

Days 31 to 60: Make it run on every change
- Regression sets in each team's build pipeline, blocking merges on hard rules.
- Weekly team reviews start. First monthly portfolio review, chaired by the CPO.
- Judges for each feature checked against human labels; dates recorded.
- Assign every AI feature a risk tier and its gate.

Days 61 to 90: Check it against reality
- For each feature: did offline wins also win live? Record where they disagreed.
- Eval budget per feature in the next planning cycle.
- Expand from 3 features to all AI features, using the same templates.
- First board slide.
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
