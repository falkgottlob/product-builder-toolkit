# Evals for UX Researchers: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-ux-researchers

How to use this pack: Failure codebook with a saturation log, labeling protocol with training and calibration, sampling plan for online evals, failure follow-up interview guide, and the finding-to-case card. Open code 30 real traces before you fill in a single codebook row. The numbers in the templates are illustrations.

Method credits: Barney Glaser and Anselm Strauss (grounded theory, open coding), Strauss and Corbin (axial coding), Hamel Husain and Shreya Shankar (error analysis for AI evals, theoretical saturation, inter-annotator agreement, trace sampling), Rachel Banawa at Nielsen Norman Group (limits of synthetic users). Templates by Falk Gottlob.

## 1. Step 1: Own the failure codebook

```markdown
## Failure codebook: [feature], version [N], [date], owner: [researcher]

| Code | Plain definition | Include when | Exclude when (use instead) | Example traces | Count | Cost |
|---|---|---|---|---|---|---|
| Ignores a stated limit | The reply breaks a limit the user set | User named a budget, date, length, or format and the reply breaks it | The limit was only implied → "Misses intent" | T-014, T-077 | 11 | high |
| Misses intent | The reply answers a different question | Accurate, but not what was asked | User was unclear and the AI asked back → not a failure | T-003, T-090 | 17 | med |
| Invents a detail | States a fact not in the sources or account | Any name, number, date, or policy that can't be found | Fact is in a source but wrong there → "Bad source" | T-021 | 4 | high |
| Other | Something is wrong and no code fits | Always allowed | | | 3 | |

### Saturation log
| Batch | Traces read | New codes | Codes changed | Note |
|---|---|---|---|---|
| 1 | 40 | 9 | n/a | first pass |
| 2 | 30 | 3 | 2 merged | |
| 3 | 30 | 0 | 1 split | close to saturation |

### Change log
- [date]: merged "too vague" into "Misses intent". Reason: raters couldn't tell them apart. Approved by [researcher].
```

## 2. Step 2: Write the labeling protocol and train the raters

```markdown
## Labeling protocol: [feature], version [N], [date]
Owner: [researcher]. Raters: [names or team]. Trained on: [date]
Unit: one trace = one [reply / conversation / task]
Raters see: user messages, the full AI reply, the sources the AI used, [account context]
Raters don't see: model name, version, any AI grader's verdict, other raters' labels

### For each trace
1. Read the whole trace once before you label anything.
2. For each code in the codebook, answer pass or fail.
3. If fail, quote the exact words that failed, in one line.
4. If something is wrong and no code fits, label "Other" and describe it. Don't force a fit.
5. If you can't decide in about a minute, mark "Unsure" and move on. Unsure is data.

### Training, before the first live batch
- Label 20 practice traces against the answer key. Discuss every miss.
- Ready when you match the key on at least [17] of 20.

### Calibration, every [two weeks]
- Everyone labels the same 30 traces, alone, without talking.
- [Researcher] computes agreement per code: percent agreed and Cohen's kappa.
- 30-minute session on the splits only. Each split ends one of three ways:
  rewrite the code / add a worked example / [domain expert] rules, and the ruling is logged.
```

## 3. Step 4: Plan which live conversations get read

```markdown
## Sampling plan: [feature], [month], owner: [researcher]
Traffic: about [N] traces a week. Human review capacity: [hours] a week, about [M] traces.
Machine checks: code rules on 100% of traces. AI judge on a nightly random sample of [K].

| Stream | What gets pulled | Per week | Why | Who reads |
|---|---|---|---|---|
| Random | Uniform random draw across all traffic | 40 | Honest base rate | Rotating rater |
| Slice top-up | Extra random draws from small, costly groups ([new users], [language], [plan]) | 15 per slice | Small groups vanish in a random draw | Rater + researcher |
| User flagged | Thumbs down, preset reasons, "talk to a person" | 20 | What hurts enough to report | Rater |
| Check flagged | Traces a code rule or the judge failed | 15 | Confirms checks still catch real failures | Rater |
| Silent signals | Retried, abandoned, heavily edited, copied then undone | 10 | Failures users never report | Researcher |

Rules
- Random stays at least [40%] of every batch, even in a crisis week.
- Every trace is tagged: stream, slice, date, rater, codes.
- Report rates from the random stream only. Flagged streams are for finding failures, not counting them.
```

## 4. Step 5: Interview users about the failures the logs can't show

```markdown
## Failure follow-up interview: [feature], [date]
Recruit: users whose traces were coded [code] or landed in silent signals in the last 14 days
Consent to review their conversation together: yes / no (no trace review without yes)
Length: 30 minutes. Interviewer: [name]. Note-taker codes against the codebook live.

0:00  Context (5 min)
      - What were you trying to get done that day? What happened right before?
0:05  Walk the conversation (15 min), shared on screen with consent
      - Take me through this. What were you expecting here?
      - What did you do with this answer afterward?
      - Did you check it anywhere else? How long did that take?
0:20  Consequence (7 min)
      - What did this cost you, if anything? Time, money, a redo, someone else's trust?
      - Did you use the product differently after this?
0:27  Close (3 min)
      - Has it ever gotten something wrong that you never told us about?

After the call
- Code every failure the user named. If no code fits, log it under "Other."
- Every confirmed failure becomes an eval case (see the finding-to-case card).
```

## 5. Step 7: Turn every finding into an eval case

```markdown
## From finding to eval case: [finding name], [date]
Source: interview [ID] / trace [ID] / support ticket [ID] / "Other" bucket review
What the person said (verbatim): "..."
Code: [codebook code]. New code? yes / no (if yes, propose it at the next codebook review)
How often: [count] of [sample size] in the random stream this month
Cost when it happens: [what the user lost: time / money / a redo / trust]

The case
- Input: [real input, with personal data removed]
- Context the AI had: [sources, account state, earlier turns]
- Pass means: [one sentence]
- Fail looks like: [one sentence, taken from the real trace]
- Grader: code / AI judge / person. Why: [one line]
- Slice: [which group of users this is]
- Labeled by: [name]. Confirmed by: [second name]
- Goes into: regression set / capability set, added [date]

Follow-up: is this still showing up in the live sample? Check on [date].
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
