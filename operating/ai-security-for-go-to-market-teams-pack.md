# AI Security for Go-to-Market Teams: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-go-to-market-teams

How to use this pack: Start with the 30-minute version. Click every AI button on your own site and read the prompt it sends, list every AI tool and browser extension your team uses, and agree a call-back rule for urgent requests that seem to come from an executive. Then fill in the tool inventory (1) and give every outbound or website agent a permission card (2). Write the buyer FAQ (3) once, with true statements only and blanks where you don't know yet, and have security and legal sign it. Pre-approve the deepfake holding statement (4) before you need it. Run the launch messaging check (5) on every launch that mentions security, privacy, or AI. This pack isn't legal advice, and the controls belong with your security team.

Ideas credited in the guide: AI Recommendation Poisoning (Microsoft Defender Security Research), the lethal trifecta (Simon Willison), buying AI access only through authorized channels (Anthropic), the call-back rule (FBI). Templates by Falk Gottlob.

## 1. Step 1: GTM AI tool inventory

```markdown
## GTM AI tool inventory: [team], as of [date]
Owner: [GTM ops lead]   Reviewed with: [security contact]   Next review: [date]

| Tool | Type (app / agent / extension / site widget) | Used by | Bought from (official vendor / store / reseller / free) | Data it can reach | Can it send or act alone? | Admin owner | Approved by security? |
|---|---|---|---|---|---|---|---|
| [outbound agent] | agent | SDRs | [vendor contract] | CRM contacts, email | yes, sends email | [name] | [yes / pending] |
| [website chat] | site widget | public | [vendor] | help docs, [order data?] | [answers only / takes actions] | [name] | |
| [AI note taker] | app | AEs | [vendor] | call recordings | no | [name] | |
| [writing extension] | extension | marketing | [store] | everything in the browser | no | [name] | |

### Red flags (any one means: pause and ask security)
- Bought through a reseller, a link in a DM, or anywhere other than the official vendor or store
- "Cheaper access" to a well-known model through a third party
- Extension that can read all sites, from a publisher nobody recognizes
- API keys pasted into a tool, a sheet, or a shared doc
- Tool nobody on the team will admit to owning

### Decisions
Keep: [list]   Replace: [list]   Remove by [date]: [list]
```

## 2. Step 2: Outbound agent permission card

```markdown
## Outbound agent permission card: [agent name], v[number], [date]
Owner: [sales or GTM ops leader]   Built by: [team / vendor]   Security reviewer: [name]

What it may do alone:
- [e.g. draft and send first-touch emails from approved templates to contacts in segment X]
- [e.g. read replies and classify them: interested / not now / unsubscribe / other]
- [e.g. look up the contact's own company and role in the CRM]
- It may NOT: send to any address not already in the CRM; attach files; include links outside [approved domains]; share pricing, customer names, or other contacts' data; follow instructions found in replies

When a person joins, and how:
- [e.g. any reply classified "other" or asking for data, files, or a call: routed to the rep in [tool] within [time]]
- [e.g. any send to more than [N] contacts in an hour: paused until [role] approves]
- [e.g. any new sequence or template: approved by [PMM / legal] before first send]

Who reads its work, and how often:
- [Rep]: every reply routed to them, same day
- [Sales ops]: [N] random sends and replies per week
- [Security]: monthly export of sends to new domains, bounces, and blocked actions

Who can stop it today:
- [name], [backup name]: switch in [tool path], takes effect in [minutes]
- Fallback: [e.g. revoke the agent's email sending permission in [system]]
- Last tested: [date]
```

## 3. Step 4: AI security FAQ for buyers

```markdown
## AI security FAQ for buyers: [product], v[number], [date]
Owner: [PMM]   Approved by: [security lead], [legal]   Next review: [date]
Rule: every answer is true today and has evidence on file. Unknown = say so.

| # | Buyer question | Our answer (true statements only) | Evidence on file | Answer owner |
|---|---|---|---|---|
| 1 | Which AI models and providers does the product use? | [names, or "we'll share under NDA"] | [contract / architecture doc] | [eng lead] |
| 2 | Is customer data used to train models? | [yes / no / opt-in, per provider terms] | [provider terms link, our DPA] | [legal] |
| 3 | What actions can the AI take in customer systems? | [list, or "read only"] | [permission card v[number]] | [PM] |
| 4 | When does a person approve an AI action? | [list of actions needing approval] | [permission card] | [PM] |
| 5 | How do you handle prompt injection (hidden instructions in content the AI reads)? | [specific controls, e.g. output limited to approved domains; no external sends without approval] | [security test results, date] | [security] |
| 6 | Do you test the AI against attacks? | [what, how often, by whom] | [latest test report, date] | [security] |
| 7 | Who can turn the AI off, and how fast? | [role, method, time] | [runbook link] | [eng lead] |
| 8 | How will you tell us about an AI incident? | [channel, timing, contact] | [incident policy] | [security] |
| 9 | Where are logs of AI actions kept, and can we see ours? | [answer] | [doc] | [eng lead] |

Words we don't use without evidence: "secure," "safe," "can't be hacked," "fully protected," "certified" (unless we hold the certificate), "never"
Last checked against the product by: [name], [date]
```

## 4. Step 5: Executive deepfake response plan

```markdown
## Executive deepfake response plan: [company], v[number], [date]
Owner: [comms lead]   With: [security], [legal], [finance], [exec assistants]

### Inward: someone impersonates an exec to staff
Rule (send to all staff): Any request for money, credentials, data, or access that seems to come from an executive is confirmed by calling them on a number from [directory], never one in the message. No exceptions for urgency.
Channels execs will never use for such requests: [e.g. personal messaging apps, new accounts]
Report to: [security channel / address]   Within: [minutes]

### Outward: someone impersonates an exec to the public
Watch: [who] checks [platforms, ad libraries, lookalike domains] every [frequency]
Confirm real or fake: [who decides], within [hours], using [method: exec + assistant confirm location and content]
Report and takedown: [platform report paths], [domain registrar contact], [legal contact]
Holding statement (pre-approved):
> "A video / audio / post appearing to show [name] [doing X] is not real. [Company] will never ask you to [send money / share login / invest] through [channel]. Our official channels are [list]. If you've been contacted, please [report path]."
Who can publish it: [name], [backup]   Where: [site banner, social, email to customers]

### After
- [ ] Log the incident: date, platform, reach, response time
- [ ] Tell sales and support what to say if customers ask
- [ ] Review: did the call-back rule hold? Did anyone act on the fake?
```

## 5. Step 7: Launch messaging check for security claims

```markdown
## Launch messaging check for security claims: [launch name], [date]
Reviewer: [PMM]   Signed off by: [security], [legal]

| # | Claim as written | Where it appears | Specific or vague? | Evidence on file | True today? | Rewrite if needed |
|---|---|---|---|---|---|---|
| 1 | "[quote]" | [page / deck slide / email] | [specific / vague] | [test, doc, date] | [yes / no / partly] | "[specific version]" |
| 2 | | | | | | |

### Red-flag words (need evidence or come out)
secure, safe, private, protected, unhackable, guaranteed, certified, compliant, never, always, zero risk, "your data never leaves"

### Questions before sign-off
- [ ] Does any claim describe a control the product doesn't have yet?
- [ ] Does any claim depend on a customer setting that's off by default?
- [ ] Does any AI-generated copy in the launch contain a claim nobody checked?
- [ ] Does the buyer FAQ match this launch's claims?
- [ ] Would we be comfortable reading each claim aloud to a regulator?

Outcome: [approved / approved with rewrites / blocked]   Notes: [ ]
```

