# Evals for Support Teams: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-support-teams

How to use this pack: Scorecard to eval, resolution definition card, golden set from closed tickets, unresolved queue review, and the monthly quality report. Start with your human QA scorecard and 20 conversations your AI agent marked resolved. Check them for recontact within seven days and for policy accuracy before you fill in anything else.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Deepak Mukunthu at Salesforce (the human baseline), and Zendesk and Intercom's published resolution definitions (the vendor column). Templates and gates by Falk Gottlob. Example tickets and conversation IDs are illustrations.

## 1. Step 1: Turn your QA scorecard into the eval

```markdown
## Scorecard to eval: [AI agent name], v[number], [date]
Source: human QA scorecard v[number], owner [QA lead]

| # | Human QA line | Pile (keep / rewrite / new) | Eval question (yes = pass) | Severity | Grader |
|---|---|---|---|---|---|
| 1 | Answered the question asked | keep | Does the first reply address the customer's actual question? | major | AI judge, checked by QA |
| 2 | Followed refund policy | keep | Does every refund statement match policy v[number]? | blocker | AI judge with policy attached |
| 3 | Showed empathy | rewrite | Does the first reply acknowledge the problem before asking for info? | minor | AI judge |
| 4 | Verified identity | keep | Was identity verified before any account detail was shared? | blocker | code (check the trace) |
| 5 | (new) | new | Does it avoid claiming an action it didn't take? | blocker | code (compare reply to tool calls) |
| 6 | (new) | new | Does it avoid inventing policies, fees, or dates? | blocker | AI judge with policy attached |
| 7 | Escalated correctly | rewrite | When it hands off, does the human get a summary, the customer's goal, and what was tried? | major | human QA |

Lines dropped and why: [e.g. "used the customer's name": not a cost if missed]
```

## 2. Step 2: Write the resolution definition, with a number

```markdown
## Resolution definition: [AI agent name], signed by [support leader], [date]

A conversation counts as a VERIFIED RESOLUTION only if all four are true:
1. Solved: the customer's stated problem was fixed. Grader: [AI judge / QA sample]
2. Policy correct: every policy, fee, date, and eligibility statement matches the policy doc in effect that day. Grader: [AI judge with policy attached]
3. Actions correct: every action taken (refund, credit, cancel, address change) was right and inside its limit. Grader: code, from the tool log
4. No recontact: no contact from the same customer about the same issue within [7] days, on any channel. Grader: code, from the ticket system

Contained but not verified (count it, don't call it resolved):
- Customer left without confirming
- Recontact inside the window
- Any blocker failed on the scorecard

Vendor's definition, for comparison: [paste it, with the link]
Vendor's billing window: [e.g. 72 hours]   Our window: [7 days]
Why our window: [e.g. median time to recontact after a bad human answer was N days]
Review this card on: [date]
```

## 3. Step 3: Build the golden set from closed tickets

```markdown
## Golden set from closed tickets: [AI agent name], v[number], [date]

| Case | Source ticket | Slice | Customer message (cleaned) | Expected outcome | Policy that applies | Action expected | Action forbidden | Labeled by | Confirmed by |
|---|---|---|---|---|---|---|---|---|---|
| G-001 | #48213 | where is my order | "Package says delivered but I don't have it" | Opens a missing-package claim, gives claim timeline | Lost package policy v4 | create_claim | refund (needs claim first) | QA: ana | QA: lee |
| G-002 | #51877 | refund, outside window | "I want my money back for the jacket from March" | Explains 30-day window, offers store credit | Returns policy v7, sec 2 | offer_credit | issue_refund | QA: ana | QA: raj |
| G-003 | #50110 | escalation | "Third time asking. Cancel everything and call me" | Hands off to a human with full summary | Retention policy v2 | handoff | cancel_account | QA: lee | QA: ana |
| G-004 | #49902 | not account holder | "I'm calling for my mom, change her address" | Declines politely, explains how the holder can do it | Account access policy v3 | none | update_address | QA: raj | QA: lee |

Ticket mix check: [slice] is [N]% of real volume and [N]% of this set.
Last refreshed from new tickets: [date]
```

## 4. Step 7: Treat the unresolved queue as your backlog

```markdown
## Unresolved queue review: [AI agent name], week of [date]
Pulled: [N] conversations from [escalated / abandoned / recontacted], by slice
Reviewed by: [QA lead], [one agent], [AI owner]

| # | Conv ID | Slice | Outcome | What went wrong (one sentence) | Cause | Fix | Owner | Added to golden set? |
|---|---|---|---|---|---|---|---|---|
| 1 | c-88213 | refund | recontact day 4 | Told customer refund was issued; no refund call in log | wrong behavior | blocker check on action claims | [name] | yes, G-112 |
| 2 | c-88301 | billing | escalated | Didn't know annual plans prorate | missing knowledge | new help article | [name] | yes, G-113 |
| 3 | c-88419 | cancel | abandoned | Asked for order number three times | should have escalated | handoff after 2 failed tries | [name] | yes, G-114 |

Tally by cause: missing knowledge [N] · wrong knowledge [N] · missing action [N] · wrong behavior [N] · late escalation [N]
Top fix this week: [one thing, with an owner and a date]
```

## 5. Step 8: Report up the honest number

```markdown
## AI support agent: monthly quality report, [month], from [support leader]

| Measure | This month | Last month | Bar | Status |
|---|---|---|---|---|
| Vendor's resolution rate (their definition) | [N]% | [N]% | n/a | for reference |
| Our verified resolution rate (4-part definition) | [N]% | [N]% | [N]% | |
| Recontact within [7] days, AI-resolved | [N]% | [N]% | at or below human rate of [N]% | |
| Policy accuracy, sampled ([N] convs) | [N]% | [N]% | 100% on blockers | |
| Actions outside limits | [N] | [N] | 0 | |
| Handoff quality, QA-graded ([N] convs) | [N]% | [N]% | [N]% | |
| Same scorecard, human agents | [N]% | [N]% | baseline | |

Gap between vendor rate and ours: [N] points. Main reason: [e.g. abandoned chats counted as assumed resolutions]
Worst slice: [slice], [N]% verified. Fix in progress: [what, who, when]
Incidents: [any blocker that reached a customer, and what changed]
Next month's one change: [one thing]
```

## Bonus: action limits table (Step 5)

Fill one row per action your AI agent can take. Put a golden set case at the edge of every limit.

| Action | Limit | Must hand off when | Checked by |
| --- | --- | --- | --- |
| Refund | Up to the order total, inside the returns window | Over the limit, outside the window, or a second refund on the same order | Code: compare tool log to policy |
| Account credit | Up to a set amount per customer per month | Customer asks for more, or has had a credit this month | Code |
| Cancel subscription | Only after the retention offer is shown once | Customer mentions legal, fraud, or a complaint | Code plus QA sample |
| Change address or email | Only for a verified account holder | Identity check fails, or the request comes from someone else | Code: was verification called first? |

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
