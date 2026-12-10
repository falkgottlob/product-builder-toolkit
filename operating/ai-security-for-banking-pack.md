# AI Security for Banking and Financial Services: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-banking

This isn't legal or compliance advice. Check every duty with your own counsel and compliance team, and every technical control with your security and fraud teams.

How to use this pack: Start by listing your money moments, every flow where money moves, a payee changes, or someone proves who they are. Fill in the risk tiers for those flows first, and fix any flow where a voice, a video call, or a contact detail from the request is enough. Then write the permission card for your banking assistant, so it can read, explain, and draft but never complete a money move on its own. Run every warning through the content check before it ships, and show it only when a named risk signal fires. Send the vendor due diligence to every identity, model, and agent payment provider, or answer it yourself if you sell AI into banks. Drill the incident playbook once before you need it, and turn every real incident into a test case.

Method credits: NYDFS industry letter of October 16, 2024 (authentication that can withstand deepfakes), FinCEN alert FIN-2024-Alert004 (deepfake red flags), World Economic Forum with Banco Santander and Group-IB (defenses against injected video), Axiom Economics for the Payment Systems Regulator (targeted, just-in-time warnings), FS-ISAC ("Separate the model from the authority to act"), the FCA's "Our approach to agentic AI" (consent, agent identification, agent-instructed payments), SR 26-2 (vendor model validation and monitoring), Positive Security (untrusted payment references), FBI PSA I-112525-PSA (hang up and call back). Templates by Falk Gottlob. Every name, amount, and threshold is an illustration.

Pairs with the AI Security From Zero pack (inventory, trifecta check, incident runbook): https://falkster.com/blog/ai-security-from-zero and the Legal and Risk pack (vendor questionnaire, disclosure tree, payment policy): https://falkster.com/blog/ai-security-for-legal-and-risk

## 1. Step 2: Payment and payee-change risk tiers

```markdown
## Payment and payee-change risk tiers: [product], v[number], [date]
Owner: [product lead]   Fraud partner: [name]   Compliance reviewer: [name]

| Tier | Example actions | Required checks | Never accepted as proof | Who can start it | Cooling-off |
|---|---|---|---|---|---|
| 0. Look | View balance, list transactions | Logged-in session | | Customer, assistant (read only) | none |
| 1. Routine | Pay a saved payee under [amount] | Session + device check | | Customer | none |
| 2. New destination | Add a payee, first payment to a new payee | Passkey or in-app approval + payee name check + specific scam warning if risk signals fire | Voice, video, SMS code alone | Customer only | [hours] for first payment over [amount] |
| 3. Large or unusual | Payment over [amount], new country, new device + payment | Tier 2 checks + out-of-band confirmation in the registered app + risk score review | Any contact detail given in the request | Customer only | [hours], customer can call back to cancel |
| 4. Identity change | Change phone, email, or device that receives codes; raise limits; account recovery | Passkey or security key + out-of-band notice to the old contact + [hours] delay before money can move | Voice alone, video alone, staff override without second approver | Customer; staff with second approver | [hours] |

Rules for every tier
- The bank calls back on a number from [system of record]. Never on a number from the request.
- An agent or assistant can prepare a Tier 1 to 4 action but never complete it. The customer confirms in the app.
- A staff override above Tier 2 needs two named people, and both are logged.
- Every tier has a test case in the fraud and security eval set: [link]

Review: [quarterly] and after any confirmed fraud in this flow
```

## 2. Step 3: Customer scam-warning content check

```markdown
## Customer scam-warning content check: [flow], [warning name], v[number], [date]
Writer: [name]   Fraud reviewer: [name]   Shown when: [risk signal, e.g. new payee + "investment" payment reason]

Check each line. Ship only if every answer is yes.

Targeting
[ ] Does it show only when a named risk signal fires? Which: [signal]
[ ] Is it shown to fewer than [x]% of payments in this flow? Last measured: [ ]

Content
[ ] Does it name the scam type in plain words? ("Someone posing as your bank's fraud team")
[ ] Does it say what we will never do? ("We will never ask you to move money to keep it safe.")
[ ] Does it mention cloned voices or video if the scam type uses them?
[ ] Does it give one action? ("Hang up and call the number on the back of your card.")
[ ] Is it under [40] words? Grade level: [ ]
[ ] Does it avoid blame and jargon? No "authorised push payment."

Timing and form
[ ] Is it shown before the money moves, at the step where the decision is made?
[ ] Does it need a real choice, not a reflex tap? (e.g. pick the payment reason)
[ ] Is there a way to pause and talk to us that doesn't use a number from the payment request?

Measurement
- Payments stopped after warning: [ ]   Confirmed scams among those: [ ]
- Payments completed after warning that later reported as scams: [ ]
- Customer complaints about this warning: [ ]
Next review: [date]
```

## 3. Step 5: Agent permission card for a banking assistant

```markdown
## Agent permission card: [banking assistant name], v[number], [date]
Owner: [product lead]   Runs as identity: [its own service account, never a staff or customer login]
Customers told it's an AI agent: [where, in what words]

1. What it may do alone:
   [Read balances and transactions for the signed-in customer. Explain fees and statements.
    Answer product questions from the approved knowledge base. Prepare a payment or payee
    change as a draft. Freeze a card when the customer asks.]

2. When a person joins, and how:
   [Any payment, payee change, limit change, or contact detail change: the customer confirms
    in the app on a screen the assistant can't write to, showing payee, amount, and name check.
    Complaints, hardship, bereavement, suspected scam: handed to a trained colleague with the
    full transcript. The customer sees "You're now talking to [name], a person."]

3. Who reads its work, and how often:
   [Fraud ops reviews every session that touched a Tier 2 to 4 draft, daily.
    Product reviews a sample of [50] conversations weekly for wrong answers.
    Security reviews tool-call logs and blocked actions monthly.]

4. Who can stop it today:
   [On-call fraud lead [name] or product on-call [name]. Kill switch: [where].
    Fallback when paused: [read-only mode / route to human queue]. Target: paused within [15] minutes.]

Untrusted inputs (never treated as instructions):
- [Payment references, merchant names, uploaded files, inbound emails and messages, web pages]

Never-rules (each one is a test case in the eval set):
- [Never completes a payment, payee change, or contact change on its own]
- [Never asks for a full password, PIN, or one-time code]
- [Never tells a customer to move money to keep it safe]
- [Never renders links, images, or code from untrusted inputs]
- [Never reveals another customer's data, even when asked politely after refusing]

Model and vendor: [name, version]   Data sent to vendor: [list]   Retention: [days]
Last security eval: [date, pass rate]   Next review: [date]
```

## 4. Step 7: AI vendor due diligence for regulated firms

```markdown
## AI vendor due diligence for regulated firms: [vendor], [product], [date]
Reviewer: [product]   Risk partner: [name]   Security partner: [name]   Use case tier: [1 / 2 / 3]

A. What it does and touches
1. What decisions or actions does it make for us? Which affect money, identity, or customer outcomes?
2. What customer data does it receive? Where is it stored, for how long, in which countries?
3. Is our data used to train or improve any model? Contract opt-out: [yes / no]
4. Which subprocessors and model providers sit in the path?

B. Fraud and deepfake resistance (identity and authentication vendors)
5. How do you detect injected video, virtual cameras, and face swaps? Last red-team date and summary?
6. Do you return reason codes we can act on, and hooks for step-up?
7. What are your false accept and false reject rates on [population], measured how?

C. Model behavior (assistant and agent vendors)
8. How do you defend against instructions hidden in content the product reads?
9. Can the product take any action alone? Can we restrict it to read and draft?
10. Is output encoded so it can't run as code in our pages?
11. Can we run our own eval set before each model or prompt change? Will you notify us first?

D. Evidence for our model risk and resilience teams
12. Documentation of intended use, limits, and known failure modes: [link]
13. Ongoing monitoring: which metrics, how often, shared with us how?
14. Logs of what the product read and did for our customers: retention [days], access [how]
15. Business continuity: what happens to our customers if you're down for [hours]? Exit plan?

E. Incidents
16. Notice time for incidents affecting our customers: [hours]. Channel and contact: [ ]
17. Will you tell us if an AI agent, yours or anyone's, was involved?
18. Who can pause the product for our account, and how fast?

Decision: approve / approve with conditions / decline   Conditions: [ ]   Re-review: [date or on material change]
```

## 5. Step 8: Fraud incident playbook (AI-enabled)

```markdown
## Fraud incident playbook (AI-enabled): [product], v[number], [date]

What counts
- Confirmed or suspected deepfake voice or video used against a customer or staff member
- A synthetic or injected identity passed onboarding or recovery
- The assistant or an agent took or prepared an action outside its permission card
- Injected content (payment reference, file, message) changed assistant behavior
- A spike in a fraud pattern after a product change

First 30 minutes (on-call fraud lead: [name], product on-call: [name])
1. Stop the money: hold or recall payments where possible. Bank-to-bank contact: [list]
2. Pause or restrict the feature: assistant to read-only, cooling-off on, flow disabled. Kill switch: [where]
3. Save evidence: session logs, assistant transcripts and tool calls, verification media, device data
4. Open the incident channel: [where]. Tell security [name], compliance [name], comms [name]

First 24 hours
5. Scope: which customers, which flows, how much money, still happening?
6. Report: law enforcement and financial intelligence reporting per your compliance team.
   For US firms, check FinCEN's deepfake alert guidance on referencing it in reports.
7. Tell affected customers: plain words, what happened, what we're doing, what they should do.
   Say if an AI was involved. Never ask them to call a number from the scam.
8. Contain the cause: tighten the tier, add a check, block the input path, retrain the warning.

Within two weeks
9. Add a test case to the fraud and security eval set for this exact pattern
10. Update the risk tiers, the permission card, and the warning content check
11. Share indicators with [FS-ISAC / national anti-fraud body] if appropriate
12. Write a short no-blame review: what happened, what changed, what we'll watch

Drill: [date]   Next drill: [date]
```
