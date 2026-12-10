# Evals for Designers: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-designers

How to use this pack: Rubric line card, exemplar sheet, experience checklist based on Microsoft's Guidelines for Human-AI Interaction, feedback reasons, and the AI output critique agenda. Grade 30 outputs by gut before you write a single rubric line.

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, pass^k, capability and regression sets), Teresa Torres (the experiment loop). Templates and gates by Falk Gottlob.

## 1. Step 2: Write each line as pass or fail, with examples

```markdown
## Rubric line: [short name]
Layer: output / experience / generated UI
Question (yes = pass): [e.g. Does the reply tell the user what to do next, in its last two sentences?]
Why it matters: [the cost if it fails: harm / trust / rework]
Severity if it fails: blocker / major / minor

PASS example:
> "Your refund of $24 is on its way to your card. It usually shows up in 3 to 5 business days. If it hasn't arrived by Friday, reply here and I'll check."

FAIL example:
> "Refunds are processed according to our refund policy and timelines may vary depending on your financial institution."

Edge case and ruling:
> User asked only a yes or no question → a one-word answer passes. Ruled by [name], [date].

Grader: human / AI judge / code   Last checked against human labels: [date]
```

## 2. Step 3: Build an exemplar set

```markdown
## Exemplar sheet: [feature]

| ID | Input (real) | User type | Great output | Lines it shows | Near-miss version | Line the near-miss fails |
|---|---|---|---|---|---|---|
| E-01 | "can i change my delivery address" | first-time buyer | [text] | Answers, Next step | [text] | Next step |
| E-02 | "this is the third time I've asked" | frustrated repeat | [text] | Sounds like us, Honest | [text] | Sounds like us |
```

## 3. Step 6: Judge the experience, not just the words

```markdown
## Experience checklist: [feature], reviewed [date] by [names]
Based on Microsoft's Guidelines for Human-AI Interaction (Amershi et al., 2019)

| # | Guideline | Check on our screen (yes = pass) | Pass? | Note |
|---|---|---|---|---|
| G1 | Make clear what the system can do | Before first use, can a new user name two things it does? | | |
| G2 | Make clear how well the system can do what it can do | Does the UI show when the AI is unsure? | | |
| G9 | Support efficient correction | Can the user fix a wrong answer in one step? | | |
| G10 | Scope services when in doubt | When the request is unclear, does it ask instead of guess? | | |
| G11 | Make clear why the system did what it did | Can the user see the source or reason in one click? | | |
| G15 | Encourage granular feedback | Can the user say what was wrong, not just that it was? | | |
| G16 | Convey the consequences of user actions | Before an action runs, does the user see what will happen? | | |
| G17 | Provide global controls | Can the user turn the AI off or change how it behaves? | | |
| G18 | Notify users about changes | When the AI changes, are users told? | | |
```

## 4. Step 7: Design the feedback that feeds the eval

```markdown
## Feedback reasons: [feature]
Shown after a thumbs down. One tap, optional text box. Each maps to a rubric line.

| Reason the user sees | Rubric line | What happens with it |
|---|---|---|
| "Something here is wrong" | Grounded | Case added to test set after review |
| "Didn't answer my question" | Answers the question | Sampled into weekly error review |
| "Too long" | Readable | Counted; reviewed monthly |
| "Not sure what to do next" | Next step | Sampled into weekly error review |
| "Doesn't sound right" | Sounds like us | Sampled for the tone judge's calibration |
| Other (free text) | none yet | Read weekly; new pattern = new line |
```

## 5. The design critique, rebuilt for AI output

```markdown
## AI output critique: [feature], [date] (45 min)
Before: two designers each grade the same 10 recent outputs on the rubric, separately.
Bring: the 10 outputs, both grade sheets, any user feedback with reasons attached.

0:00  Disagreements only (20 min)
      - For each line where the graders split: is the rule vague, wrong, or contested?
      - Vague → rewrite the line or add an example. Wrong → change it. Contested → the design lead rules.

0:20  New failures (10 min)
      - Anything that failed in a way no line covers? Name it. New line or watch list.

0:30  Experience check (10 min)
      - Pick one checklist item. Test it live on the product. Pass or fail.

0:40  One change (5 min)
      - One rubric edit or one interface fix, with an owner and a date.
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
