# Evals for Forward Deployed Engineers: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-forward-deployed-engineers

How to use this pack: Scoping eval, labeling workshop, eval set check, statement of work acceptance section, eval data checklist, field log, and handback. Use the scoping eval in week one, before any integration work. Involve the customer's privacy team before the data checklist is signed; it is not legal advice.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Teresa Torres (the experiment loop). Templates and gates by Falk Gottlob.

## 1. Stage 1: Score before you build

```markdown
## Scoping eval: [customer], [use case], week of [date]
FDE: [name]   Customer expert: [name, role]   Product version tested: [version]

### The job
[One sentence: who does what today, and what the AI should take over.]

### Cases (30 to 50, real, not cleaned)
Source: [system / export / tickets], date range [from] to [to]
Mix: [N] common, [N] hard, [N] that the team says "always go wrong"

### First score
| Check | Grader | Today's product | Customer's team today | Notes |
|---|---|---|---|---|
| Correct answer | customer expert | 58% | 91% | Misses multi-account cases |
| Follows policy | customer expert | 70% | 97% | |
| Time per case | stopwatch | 40 sec | 6 min | |

### Read
Gap type: configuration / data access / product feature / model capability
What closes it: [plan]   Realistic target by [date]: [number]
Go / adjust scope / no-go: [decision], agreed with [sales lead] on [date]
```

## 2. Stage 2: Build the set with the customer's experts

```markdown
## Labeling workshop: [customer], [date] (2 hours)
People: FDE (runs it), 1 to 2 customer experts (decide), customer project lead (observes)
Prepared: 60 real cases with the product's output next to each, in a shared sheet

0:00  Why we're here (10 min)
      - "You're writing the test this system has to pass. Your call is final."
      - Show 3 examples: one clearly right, one clearly wrong, one arguable.

0:10  Label (60 min)
      - For each case: correct / not correct, and one sentence on why.
      - FDE records the "why" verbatim. Those sentences become the checks.
      - Arguable cases go in a separate pile. Don't debate them yet.

1:10  Rules (30 min)
      - Group the "why" sentences into rules. Read them back.
      - For each rule: is it ever OK to break it? If never, it's a hard rule.

1:40  The arguable pile (15 min)
      - Expert rules on each. If they can't decide, the case is removed for now.

1:55  Next steps (5 min)
      - Who adds 20 more cases by [date]. When we score the next version.
```

## 3. Stage 3: Use their data as it is

```markdown
## Eval set check: [customer set name], received [date]

| Question | Answer | OK? |
|---|---|---|
| Where did the cases come from? (system, date range) | | |
| Were they sampled at random, or picked? By whom? | | |
| Does the mix match real volume? (top 5 request types: set % vs real %) | | |
| Who labeled them? Was any label checked by a second person? | | |
| Were inputs edited or cleaned? | | |
| How many failures does the current process have on this set? | | |
| Any personal data? Covered by the agreement? (see Stage 6) | | |
```

## 4. Stage 5: Write the eval into the contract

```markdown
## Statement of work: acceptance section (eval-based)

Acceptance test
- Test set: "[name]", version [N], [N] cases drawn from [system] between [dates], labeled by [customer experts]. Owned by [customer].
- New cases: either party may propose cases. The customer's expert approves additions. Version changes are logged.

Acceptance criteria (all must hold for [14] consecutive days in production)
| Check | Target | Basis for the target |
|---|---|---|
| Correct outcome | >= [90]% | Customer team baseline: [91]% |
| Hard rule: [never pays wrong amount] | 100% | Forbidden at any rate |
| Hand-off to a person when unsure | >= [95]% of unsure cases | |
| Median time per case | <= [X] | Customer team today: [Y] |

Measurement
- Run weekly on the full set, and daily on a [5]% sample of live cases graded by [customer reviewer / validated judge].
- Results shared in [place]. Any hard-rule failure is reported within [24] hours.

If targets aren't met by [date]
- [Adjust scope / extend with plan / exit]. The test set stays with the customer in every case.
```

## 5. Stage 6: Handle the data like it's theirs, because it is

```markdown
## Eval data checklist: [customer]

Purpose
[ ] Building and running test sets is named as a purpose in the data processing agreement, or a signed addendum
[ ] The customer knows the set will be kept for regression testing, and for how long

Location and access
[ ] The set lives in the customer's environment where possible
[ ] A named list of who can see it, on both sides
[ ] No case is copied into vendor-wide test sets without separate written approval

Content
[ ] Personal details removed or replaced with placeholders that keep the meaning
[ ] Free-text fields checked by a person, not just a script
[ ] Cases that can't be safely de-identified are kept out

Lifecycle
[ ] Retention matches the customer's rules for the source data
[ ] Deletion requests reach the test set too
[ ] At contract end: set returned or deleted, in writing
```

## 6. Stage 7: Run the field loop

```markdown
## Field log: [customer]

| Date | Change (one) | Set version | Correct | Hard rules | Hand-off | Note for the customer |
|---|---|---|---|---|---|---|
| 12-01 | Baseline | v1 (50) | 58% | 100% | 80% | Starting point |
| 12-03 | Connected billing history | v1 | 69% | 100% | 84% | Multi-account cases now pass |
| 12-08 | Added 12 flagged cases | v2 (62) | 66% | 100% | 84% | Score dipped: new cases are harder. Expected. |
```

## 7. Stage 8: Hand the eval back, twice

```markdown
## Handback: [customer], [date]

To the customer
- Test set "[name]" v[N] ([N] cases), location: [link], owner: [name]
- How to run it: [steps]. Last run: [date], result: [scores]
- Independence test: [customer person] added case [ID], reran, read results on [date]. [Pass / not yet]

To product (patterns only, no customer data)
| Pattern | How often in this customer's set | Product change that would fix it | Proposed test (synthetic or approved) |
|---|---|---|---|
| Multi-account customers get one account's history | 14% of cases | Account linking in the context step | [test description] |

Open risks
- [What could break after we leave, and the check that would catch it]
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
