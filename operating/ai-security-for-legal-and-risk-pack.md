# AI Security for Legal and Risk Teams: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-legal-and-risk

This isn't legal advice. Check every duty with your own counsel and every technical control with your security team.

How to use this pack: Start with the payment and identity verification policy, because the loss from deepfake fraud is direct and the fix is cheap: a callback to a number on file and two named approvers. Then build the data map from your company's agent inventory, flag every agent that reads private data, reads untrusted content, and can send data out, and send the vendor questionnaire to every AI vendor and tool provider in those rows. Agree the disclosure decision tree with security and communications before you need it. Keep one evidence record per agent version, stored where nobody can quietly edit it.

Method credits: FBI PSA I-051525-PSA (verify independently, call back), Simon Willison (the lethal trifecta), Meta (Agents Rule of Two), Invariant Labs (tool poisoning and rug pulls), Anthropic (buy AI access only through authorized channels), Australia's Rapid Review (time-bound AI incident reporting), European Commission (EU AI Act incident reporting and logging). Templates by Falk Gottlob. Every name, amount, and threshold is an illustration.

Pairs with the Evals for Legal and Risk Teams pack (never-rule card, red team plan, agent permission card): https://falkster.com/blog/evals-for-legal-and-risk

## 1. Step 1: Data map for AI agents

```markdown
## Data map for AI agents: [business unit], as of [date]
Prepared by: [legal / privacy]   Product owner: [name]   Security partner: [name]

| Agent | Purpose | Personal or confidential data it reads | Untrusted content it reads (email, web, uploads, tickets) | Where it can send data (destinations, tools) | Memory: what it keeps, how long | Trifecta? (all three) | Lawful basis / contract basis | Vendors and tools in the path | Owner |
|---|---|---|---|---|---|---|---|---|---|
| Support drafter | Draft replies | Order history, name, email | Customer emails, attachments | Drafts only; no send | 30 days, user can delete | no | [basis] | [model vendor], CRM connector | [name] |
| Sales research agent | Account briefs | CRM notes | Public web | Email to internal reps | none | no | [basis] | [vendor], browser tool | [name] |
| [agent] | | | | | | | | | |

Flags
- Trifecta = yes: needs product, security, and legal sign-off before launch, or a redesign.
- Any destination outside the company: list it by name. "The internet" isn't a destination.
- Any memory: say who can see it, and how a user can delete it.
```

## 2. Step 2: AI vendor and tool provider security questionnaire

```markdown
## AI vendor and tool provider security questionnaire: [vendor], [date]
Reviewer: [legal / procurement]   Security reviewer: [name]   Risk tier of our use: [1 / 2 / 3]

A. What it touches
1. What data of ours will the product or tool read? Where is it stored, for how long, and in which countries?
2. Is our data used to train or improve any model? Can we opt out in the contract?
3. What actions can the product take on our behalf? Which can't be undone?
4. Where can it send data? Can we restrict destinations to an allowlist?

B. How it defends
5. How do you defend against prompt injection from content the product reads (email, web, files)?
6. What stops the product sending our data to a destination we didn't approve?
7. Do your test and staging environments have the same network limits as production?
8. When did an outside red team last test the product? Can we see a summary?

C. Change control and supply chain
9. How do you version models, prompts, and tools? Will you notify us before a material change?
10. For MCP servers, plugins, or skills: are versions pinned and signed? Can a tool description change after we approve it?
11. Which subprocessors and model providers sit in the path? Are they bought through authorized channels?
12. How do you store API keys and credentials? How fast do you rotate them after a suspected leak?

D. Incidents and evidence
13. How fast will you notify us of an incident affecting our data or actions taken for us? Through which channel, to whom?
14. Will you tell us if the actor was an AI agent, yours or someone else's?
15. Can we get logs of what the product read and did for our account? For how long are they kept?
16. Who can pause the product for our account, and how fast?

Contract follow-ups: [notice period], [audit right], [log retention], [change notice], [no training on our data], [termination for material change]
```

## 3. Step 3: Payment and identity verification policy for deepfake fraud

```markdown
## Payment and identity verification policy (deepfake fraud): [company], version [N], [date]
Owner: [CFO / controller]   Risk owner: [name]   Reviewed: yearly and after any attempt

1. Scope
   Applies to: outgoing payments, changes to supplier or employee bank details, gift card or crypto purchases, payroll changes, release of confidential data, password or MFA resets for executives.

2. What doesn't count as verification
   - A voice, a face, or a video call, even with several familiar people on it.
   - An email, chat, or text, even from a known address.
   - A phone number, link, or contact given in the request itself.

3. Callback rule
   - Before acting, call the requester back on a number from [system of record], set up before the request.
   - If you can't reach them, the request waits. Urgency is not an exception.

4. Two-person approval
   - Payments over [amount] and every bank detail change need two named approvers, from [list of roles].
   - The second approver checks the callback was done and logged.
   - No one approves a request they received themselves.

5. Code phrase (optional)
   - Executives and their assistants agree a phrase, changed [quarterly], never written in email or chat.

6. Report and learn
   - Any suspected attempt goes to [security inbox] within [1 hour], even if it was stopped.
   - Finance and the executive team practice one simulated request per [half year].

Exceptions: none for urgency. Exceptions for [defined case] need [CFO + general counsel] in writing.
```

## 4. Step 5: AI incident disclosure decision tree

```markdown
## AI incident disclosure decision tree: [company], version [N], [date]
Owner: [general counsel]   Incident lead: [security]   Review after every use

Start: an AI system or agent did something unexpected, or someone else's agent acted on our systems.
Log the time you first knew. Every deadline below counts from a time someone will ask you to prove.

1. Is it still happening?
   YES → pause the agent or block the access now (see runbook). Then continue.
   NO  → continue.

2. Whose agent was it?
   OURS → go to 3.
   A VENDOR'S → invoke the vendor's notice clause; ask Q14 of the questionnaire (was an AI agent involved?). Go to 3.
   UNKNOWN / OUTSIDE → treat as a security incident; go to 3.

3. What did it touch?
   a. Personal data → privacy counsel assesses notification duties by jurisdiction. Clock starts at awareness.
   b. Someone else's system (customer, partner, government) → notify their security contact through their published channel, by [time]. Say plainly whether an AI agent was involved.
   c. Money or payments → finance and fraud team; bank recall if relevant.
   d. A regulated or high-risk AI system → regulatory counsel checks incident reporting duties (for example, EU AI Act serious incident reporting).
   e. Internal only, no data left, nothing changed → log it as a near miss. Go to 5.

4. Who else must or should hear?
   [ ] Regulators (named in the duty list: [link])
   [ ] Customers under contract notice terms: [link]
   [ ] Insurer under policy notice terms
   [ ] Board or audit committee chair, if severity is [high]
   [ ] Public statement? Decided by [CEO + general counsel]

5. Record
   - Fill in the evidence record: agent version, permissions at the time, what it did, timeline, who decided each step.
   - Every incident and near miss adds at least one test case to the agent's evals.

Never: send a disclosure that leaves out that an AI agent was involved, or that points to the wrong system.
```

## 5. Step 6: Evidence record

```markdown
## Evidence record: [agent], version [N], [date]

What it was
- Model and vendor: [name, version]   Prompt / config ID: [ID]   Connectors and tools: [names, pinned versions]
- Data map row: [link]   Vendor questionnaires on file: [links, dates]

What it could do
- Reads: [list]   Actions alone: [list]   Needs approval: [list]   Never: [list]
- Destinations allowed: [list]   Memory: [what, how long]
- Human controller: [name]   Can pause it: [name, how, tested on date]

What we tested
- Security and policy eval results: [link], [pass / fail by rule]
- Last red team: [date, link]   Last permission review: [date]

Decision
- Approved by: [names, roles] on [date]   Exceptions: [rule, reason, expiry]

Incidents and near misses on this version
| Date | What happened | Found by | Disclosed to | When | Record of decision |
|---|---|---|---|---|---|

Stored at: [location, write-once]   Retain until: [date, per counsel]
```

