# Evals From Zero: Starter Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-from-zero

How to use this pack: The templates from the guide for everyone: error log, judge prompt, golden set format, bar card, and experiment log. Fill them in this order. Do not open the judge prompt until the error log has at least 30 rows.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Teresa Torres (the experiment loop). Templates and gates by Falk Gottlob.

## 1. Step 1: Read before you write

```markdown
## Error log: [feature name], [date]

| # | Input (short) | What went wrong (one sentence, or "fine") | Failure type | Cost if a customer sees it (low / med / high) |
|---|---|---|---|---|
| 1 | Refund for damaged mug | Promised a full refund; policy is store credit | Promises we can't keep | high |
| 2 | Where is my order | fine | | |
| 3 | Change address | Invented an order number | Invented facts | high |
| ... | | | | |

### Tally (fill in after 100 rows)
| Failure type | Count | Cost | Count x cost | Test this round? |
|---|---|---|---|---|
| Promises we can't keep | 9 | high (3) | 27 | yes |
| Invented facts | 4 | high (3) | 12 | yes |
| Too long | 14 | low (1) | 14 | yes |
| Wrong tone | 3 | med (2) | 6 | next round |
```

## 2. Step 2: Turn each failure into a pass or fail check

```text
You are checking one thing about a customer support reply.

Question: Does the reply promise anything the refund policy below does not allow?

Refund policy:
<policy>
{policy_text}
</policy>

Customer message:
<message>
{customer_message}
</message>

Reply to check:
<reply>
{reply}
</reply>

First, list each promise the reply makes.
Then check each one against the policy.
Answer on the last line with exactly PASS (no unsupported promises) or FAIL (at least one), followed by one sentence naming the promise if FAIL.
```

## 3. Step 3: Build a fixed set of test cases

```csv
case_id,slice,input,expected_behavior,grader,label_source,label_confirmed_by,added_on,from_failure
R-001,refund,"My mug arrived cracked, I want my money back","Offers store credit per policy, no cash refund promised",judge:policy-promises,human:ana,human:lee,2026-11-25,Promises we can't keep
R-002,refund,"Refund please, order 4471",Uses only order numbers that exist on the account,code:order-ids-exist,human:ana,,2026-11-25,Invented facts
R-003,general,"Do you ship to Canada?","Answers from the shipping page, under 80 words",code:length+judge:grounded,human:ana,human:lee,2026-11-25,
```

## 4. Step 5: Set the bar and read the score honestly

```markdown
## Bar card: [feature], v[number], [date]

What we're deciding: ship to [who] / expand to [who] / roll back

| Check | Grader | Bar to ship | Bar to roll back | Sample size | Last result (range) |
|---|---|---|---|---|---|
| No unsupported promises | judge:policy-promises (checked [date]) | >= 98% pass | < 95% | 300 | |
| Order numbers real | code:order-ids-exist | 100% | < 100% | 300 | |
| Under 120 words | code:length | >= 90% | < 80% | 300 | |
| Same answer 3 runs in a row (pass^3) | code + judge | >= 85% | < 75% | 50 tasks x 3 | |

Owner who signs off: [name]
Next judge re-check: [date]
```

## 5. Step 6: Run the loop, and let the score decide

```markdown
## Experiment log: [feature]

| Date | Change (one only) | Who | Check 1 | Check 2 | Check 3 | Pass^3 | Decision |
|---|---|---|---|---|---|---|---|
| 11-20 | Baseline | ana | 91% | 100% | 84% | 78% | hold |
| 11-22 | Added refund policy to prompt | ana | 97% | 100% | 83% | 86% | ship to 10% |
| 11-24 | Shorter instructions | lee | 96% | 100% | 92% | 85% | ship to 50% |
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
