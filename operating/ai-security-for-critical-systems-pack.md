# AI Security for Critical Systems: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-critical-systems

For product teams building in, or selling into, banking and payments, healthcare, insurance, government services, utilities, and telecom. Deep guides: https://falkster.com/blog/ai-security-for-banking and https://falkster.com/blog/ai-security-for-healthcare

This isn't legal advice. Check every duty with your own counsel and every technical control with your security team.

How to use this pack: Start with the critical-flow inventory. List every flow, in every channel, that can move money, change a system of record, or affect someone's safety, and rank the top five. For those five, fill in the identity assurance table: voice, video, selfies, photos, and documents are signals now, not proof. Then map which AI models and vendors those flows depend on, and write the degraded mode for each one before you need it. Run the tabletop with product, security, operations, fraud, legal, and communications in one room, and turn every gap into an owned task. Keep dated copies of all five; they are your evidence trail.

For agents that touch any of these flows, write a permission card with the four lines: what it may do alone; when a person joins, and how; who reads its work, and how often; who can stop it today. The full card is in the AI Security From Zero pack: https://falkster.com/blog/ai-security-from-zero

Method credits: FBI PSA I-121925-PSA (find the number independently and call back), CISA, ASD's ACSC, NSA and partners, Principles for the Secure Integration of AI in Operational Technology (human in the loop for critical decisions, failsafe reversion to traditional automation or manual), the Five Eyes guidance on agentic AI (limit agent autonomy and access), the Financial Stability Board (criticality, concentration, substitutability), Dragos (prevention-only strategies are no longer sufficient). Templates by Falk Gottlob. Every name, amount, and threshold is an illustration.

## 1. Step 1: Critical-flow inventory

```markdown
## Critical-flow inventory: [product or service], updated [date] by [name]

Which flows can move money, change records, or affect safety?

| # | Flow | Channel (app / web / phone / support chat / agent / branch) | Can it move money? | Can it change a system of record? | Can it affect safety or access to care, power, water, or service? | Proof of identity today | AI in the flow? (which model or vendor) | Can it be undone? How fast? | Owner |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Change payout bank account] | [phone support] | [yes] | [yes] | [no] | [caller answers two questions] | [AI voice assistant, vendor X] | [only if caught within 24 hours] | [name] |
| 2 | [Move phone number to new SIM] | [store, phone] | [indirectly] | [yes] | [yes, if used for codes] | [account PIN] | [none] | [yes, but codes may already be stolen] | [name] |
| 3 | [Approve a damage claim] | [app upload] | [yes] | [yes] | [no] | [photos and invoice] | [AI triage, vendor Y] | [hard after payout] | [name] |
| 4 | [Change address on a benefit] | [web] | [yes] | [yes] | [yes, if payment stops] | [selfie video check] | [vendor Z liveness] | [slow] | [name] |

Rank by harm if abused, then by how weak the proof is. The top five get Steps 2 to 7 first.
```

## 2. Step 2: Identity assurance by action

```markdown
## Identity assurance by action: [product], v[number], [date]
Owner: [product lead]   Security partner: [name]   Fraud or operations partner: [name]

Voice, video, selfies, photos, and documents are now signals, not proof.

| Action | Harm if abused | Minimum proof | Not enough on its own | Extra step for high risk | Cooling-off or notice | Who can override, and how it's logged |
|---|---|---|---|---|---|---|
| [View balance or record] | [low] | [signed-in session] | [n/a] | [none] | [none] | [n/a] |
| [Change contact phone or email] | [high: opens password resets] | [passkey or app approval on known device] | [voice on a call, SMS code to the number being changed] | [callback to number on file] | [notice to old contact; hold 24h] | [supervisor, reason code required] |
| [Add payee or change payout account] | [high] | [passkey plus in-app confirm] | [video call, emailed instruction] | [second approver for business accounts] | [hold first payment; notify] | [two people, logged] |
| [Approve claim payout above [amount]] | [medium to high] | [photo provenance check plus adjuster review] | [photos alone, invoice alone] | [independent repairer quote] | [none] | [adjuster lead] |
| [Port number or new SIM] | [high: codes for every other service] | [in-store ID or in-app approval] | [account PIN read out on a call] | [port-out lock option on by default] | [notice to account holder] | [store manager, logged] |

Review: whenever a new channel or AI assistant is added to any flow above.
```

## 3. Step 5: Safe-degradation plan

```markdown
## Safe-degradation plan: [service], v[number], [date]
Owner: [product lead]   Operations lead: [name]   Security lead: [name]

| Component | What depends on it | Failure or compromise trigger | Degraded mode (what still works) | What we turn off | Manual fallback (who, how, staffed?) | Max time in degraded mode | Who decides | Customer message |
|---|---|---|---|---|---|---|---|---|
| [AI claims triage, vendor Y] | [claim intake, payouts under [amount]] | [vendor outage, or error rate above [x]%, or suspected tampering] | [claims accepted and queued] | [automatic payouts] | [adjusters review queue; [n] people on call] | [72 hours] | [claims ops lead] | [Claims are open; payouts take a little longer this week] |
| [AI voice assistant on support line] | [account changes by phone] | [spike in account-change calls, or deepfake alert] | [balance and status questions] | [all account changes by phone] | [changes only in app or in branch] | [until review] | [fraud lead] | [For your safety, account changes are in the app today] |
| [AI optimizer for [plant or network]] | [setpoint suggestions] | [output outside safe range, or loss of monitoring] | [plant runs on standard control logic] | [AI suggestions] | [operators run standard procedure] | [indefinite] | [shift supervisor] | [none needed] |

Test: run each row once a year. Record how long the switch took and what broke.
```

## 4. Step 6: AI dependency and concentration map

```markdown
## AI dependency and concentration map: [company or product], as of [date]
Owner: [name]   Reviewed with: [security, procurement, legal, operations]

| Flow (from inventory) | AI model or service | Vendor | Underlying model or cloud (if known) | Also used by (our other flows) | Data it sees | If it's down for a day | If it's compromised | Substitute ready? (name, tested on [date]) | Time to switch | Exit clause in contract? |
|---|---|---|---|---|---|---|---|---|---|---|
| [Claims triage] | [image analysis] | [vendor Y] | [model A on cloud C] | [fraud scoring] | [photos, policy data] | [manual review queue] | [pause payouts; Step 5 row 1] | [vendor Z, tested [date]] | [2 weeks] | [yes] |
| [Phone assistant] | [speech and LLM] | [vendor X] | [model A on cloud C] | [web chat] | [account data] | [route to staff] | [turn off account changes] | [no] | [unknown] | [no] |

Concentration check
- Which model or cloud appears in more than one row? [model A, cloud C]
- Which rows have no tested substitute? [list]
- Which vendors would we need to call in the first hour of an incident, and do we have a named contact? [list]
```

## 5. Step 7: Cross-team tabletop exercise script

```markdown
## Cross-team tabletop exercise: [scenario name], [date]
Facilitator: [name]   Scribe: [name]   Time: 2 hours
In the room: product, engineering, security, operations or call center, fraud, legal or compliance, communications, the AI vendor's contact if possible

Scenario (all details invented)
Inject 1 (minute 0): A customer calls in a cloned voice of a known business client and asks to change the payout account. The phone assistant accepts.
Inject 2 (minute 20): The security team learns a fix was published yesterday for software in our claims portal. Exploit traffic has been seen elsewhere.
Inject 3 (minute 40): Our main AI vendor reports an outage, and possibly a compromise, affecting several of our flows.
Inject 4 (minute 60): An outside researcher emails saying an AI agent pulled non-public data from our public statistics page.

At each inject, ask
1. Who notices first, and how?
2. Who decides, and who is that person's backup?
3. Which degraded mode from our plan do we switch to? How long does it take?
4. What do we tell customers, and when?
5. Who must we tell outside the company (regulator, partner, vendor, the agent's owner), by when, and through which channel?
6. What evidence do we save right now?

Score (after)
| Question | Answered in the room? | Owner named? | Gap to fix | Fix owner | Due |
|---|---|---|---|---|---|

Next drill: [date]   Change one inject each time.
```

## Not a template, but a target: patch and dependency speed (Step 3)

Agree these numbers with engineering and security, and write them in the product requirements:
- Internet-facing systems in critical flows: fix or mitigate within [hours] of a published patch.
- Release process: can ship an urgent dependency update the same day? [yes / no; if no, backlog item owner]
- Current list of third-party components and AI tools per critical flow, with an SBOM (software bill of materials) from each vendor: [link]
- Containment actions pre-agreed for automation (reversible): [e.g. revoke sessions, pause an agent, turn off account changes by phone]
- Containment actions that always need a person: [list]
