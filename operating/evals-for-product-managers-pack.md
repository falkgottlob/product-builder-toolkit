# Evals for Product Managers: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-product-managers

How to use this pack: Error analysis session agenda, eval brief, bar card, weekly review agenda, and the executive update. Run the session first; the brief is written from its output.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Teresa Torres (the experiment loop). Templates and gates by Falk Gottlob.

## 1. Step 1: Run the first error analysis session

```markdown
## Error analysis session: [feature], [date]
People: PM (runs it), domain expert (final word), engineer (technical eyes)
Input: 100 outputs in a spreadsheet: 50 random, 25 recent, 25 from complaints

0:00  Rules (5 min)
      - One sentence per output. "Fine" is a valid note.
      - Describe what went wrong, not why. Causes come later.
      - The domain expert breaks ties.

0:05  Read and note (55 min)
      - Split the 100 rows three ways, read silently, write notes.
      - Flag anything you'd be embarrassed to see in a customer screenshot.

1:00  Group (20 min)
      - Read the notes aloud. Group them into failure types.
      - Aim for fewer than 10 types. Name each in plain words.

1:20  Rank and pick (10 min)
      - For each type: count x cost to the customer (1 low, 2 medium, 3 high).
      - Pick the top three. Everything else goes on a "next round" list.

Output: three failure types, each with 5 or more real examples attached.
```

## 2. Step 2: Write the eval as the spec

```markdown
## Eval brief: [feature]
Owner: [PM]   Quality arbiter: [domain expert]   Engineer: [name]   Last updated: [date]

### Who it's for and what they're trying to do
[Two sentences. The customer and the job.]

### What "good" means here
[Three to five bullets in plain words, from the error analysis. Not from a vendor's list.]

### What we never do (hard rules, 100% bar)
- [e.g. Never state an order status we didn't look up]
- [e.g. Never promise a refund outside policy]

### The checks
| # | Behavior | Grader | Bar to ship | Slice with its own bar |
|---|---|---|---|---|
| 1 | | code / judge / human | | |

### Test set
[Link] · [N] cases · last case added [date] · [N] cases from real failures

### Decision rule
Ship to [stage] when every check meets its bar and hard rules are at 100%.
Roll back when [check] drops below [number] for [time].
```

## 3. Step 3: Set the bar before you see the score

```markdown
## Bar card: [feature], [date], signed by [PM]

| Check | Floor (today's alternative) | Bar (ship) | Ceiling (best known) | Hard rule? |
|---|---|---|---|---|
| Answers from the help center only | 71% (current FAQ search) | 90% | 94% | no |
| No refund promised outside policy | | 100% | | yes |
| Enterprise customers: answer correct | 60% | 92% | | no |

Stages: internal → 1% → 10% → 50% → 100%
Move up a stage when: every check meets its bar for 7 days at that stage.
Roll back when: any hard rule fails once, or a check falls below its floor.
```

## 4. Step 7: Run the weekly review

```markdown
## Weekly eval review: [feature], [date] (45 min)

1. New failures (15 min)
   - Read 20 outputs sampled from this week's real traffic. Read the ones flagged by customers first.
   - Anything new? Name it. Decide: add to the test set now, or watch.
   - Cases added to the test set this week: [N]. (Zero for a month = the set is going stale.)

2. Scores (10 min)
   - Each check vs its bar, with the range. Each slice that has its own bar.
   - Anything that moved more than its range? Why?

3. Judge health (5 min)
   - Last calibration date. Catch rate and clean-pass rate then.
   - Any disagreements from this week's human spot checks?

4. Cost (5 min)
   - Grading cost this week. Cost per successful outcome.

5. One decision (10 min)
   - Ship / hold / roll back / change the bar. Written down, with the reason.
```

## 5. How to explain an eval score to executives

```markdown
**[Feature] quality, week of [date]**
Bottom line: [Ships / holds / rolled back] at [stage]. [One sentence why.]
Bar: [check] at [score] (range [low] to [high]) vs bar [number]. Hard rules: [all at 100% / one failed, details].
Trend: [up / flat / down] over 4 weeks. Biggest gain: [what changed].
Risk: [the slice or failure we're watching], [what we're doing about it].
Next decision: [date], [what will decide it].
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
