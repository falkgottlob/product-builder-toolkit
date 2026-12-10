# AI Security for Designers: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-designers

How to use this pack: Five templates. Start with the confirmation pattern spec: sort every agent action into a risk level, and confirm only what can't be undone or sends data out. Run the permission prompt checklist on every prompt, and track approval rates after launch. Put the 'what the agent saw' disclosure under every answer or action that touched outside content or memory. Write the incident messages with legal and support before launch. Run the consent fatigue review once a quarter and whenever a flow gains a new tool, and turn each fix into a test the team runs on every build. Names, addresses, and numbers in the templates are illustrations.

Method credits: Anthropic (approval fatigue and containment), Andrew Paverd at Microsoft MSRC (explicit consent and blocking exfiltration channels), Artem Chaikin and Shivan Kaul Sahib at Brave (separating user instructions from page content, isolating agent browsing), Luca Beurer-Kellner and Marc Fischer at Invariant Labs (show full tool descriptions), OWASP (human-agent trust exploitation). Templates by Falk Gottlob.

This isn't legal advice, and it doesn't replace your security team. Bring them the filled-in templates.

## 1. Step 1: Confirm by risk level, not by habit

```markdown
## Confirmation pattern spec: [feature], v[N], [date]
Designer: [name]   PM: [name]   Security reviewer: [name]

| Level | What the action does | Examples | Pattern | What the user must see | Undo |
|---|---|---|---|---|---|
| 0. Just do it | Private, reversible, inside the user's own space | Draft a reply, sort a list, summarize a page | No prompt. Show the result. | The result, with sources one tap away | Yes, one tap |
| 1. Tell, then do | Reversible, small, visible to others later | Save a file to a shared folder, label a ticket | No prompt. Toast after, with undo. | What changed, where | Yes, for [N] minutes |
| 2. Ask first | Hard to undo, or sends data outside, or acts in the user's name | Send an email, post a comment, share a file | Confirmation card | Real recipient, real content, what data leaves | Not after send |
| 3. Ask and verify | Moves money, changes access, deletes for good | Pay, change bank details, grant access, delete records | Confirmation plus a second step (re-enter, second channel, or second person) | Amount, destination, who asked, why | No |
| 4. Never alone | Too risky for the agent to do at all | [e.g. change another user's permissions] | Agent hands off to the user's own screen | Why the agent can't do it | n/a |

Rules
- A level 2 or 3 card shows the actual data, not a summary of it.
- The confirm button names the action ("Send to j.lee@..."), never "OK" or "Continue."
- No "always allow" on level 3. On level 2, only per recipient, and visible in settings.
- If the agent's request came from content it read, the card says so ("This came from a web page you asked me to read").
- Stop is visible on every level while the agent works.
```

## 2. Step 2: Write permission prompts people actually read

```markdown
## Permission prompt checklist: [prompt name], [date], reviewed by [names]

| # | Check (yes = pass) | Pass? | Note |
|---|---|---|---|
| 1 | Does the prompt appear at the moment the power is needed, not at install? | | |
| 2 | Does it name the specific power in plain words ("read your last 30 days of email"), not a category ("access mail")? | | |
| 3 | Does it say what the agent will do with it, in one sentence? | | |
| 4 | Does it say whether data leaves the user's account, and where to? | | |
| 5 | Is the narrowest option the default (this once, this folder, this contact)? | | |
| 6 | Is "always allow" absent, or limited and easy to find and revoke later? | | |
| 7 | Can the user say no and still finish the task another way? | | |
| 8 | Is the prompt visually different from routine dialogs, so it doesn't blend in? | | |
| 9 | Would removing it be safe because the action is reversible or sandboxed? (If yes, remove it.) | | |
| 10 | Has a new user and an experienced user both been tested on it? | | |

Prompts in this flow: [count]   Prompts that guard reversible actions: [count]   Target: zero
Approval rate in the last 30 days: [%]   If it's above [threshold], ask why people stopped reading.
```

## 3. Step 3: Show what the agent saw, and where data will go

```markdown
## "What the agent saw" disclosure: [feature], v[N]
Placement: collapsed line under every answer or action card; expands in one tap.

Collapsed: "Used 4 sources · 1 from outside your account"   [Show]

Expanded:
| Source | Where it came from | Trust label | Used for |
|---|---|---|---|
| Q3 planning doc | Your drive | Yours | The dates in paragraph 1 |
| Thread with Dana | Your email | Yours | The budget figure |
| vendor-site.example/pricing | Public web page | Outside: treat with care | The price comparison |
| Saved memory: "prefers vendor A" | Saved on [date] from [source] | Memory: review | The ranking |

Before any action that sends data:
"This will send [what] to [recipient or address]. It includes [data types]."
[Send]  [Edit]  [Cancel]

Rules
- Outside sources are labeled as outside, every time.
- Memory used in an answer is listed, with where it came from and a delete link.
- New memory writes are shown when they happen, not buried in settings.
- Output can't load images or previews from addresses outside [allowlist]. Links show the full address before opening.
```

## 4. Step 6: Write the incident messages before launch

```markdown
## Incident messages: [feature], v[N]
Owner: [designer or content designer]   Approver: [PM, legal, security]
This isn't legal advice. Legal decides what must be said and when.

### A. In-product banner (first hours)
"Our AI assistant [did what, plainly] for some accounts on [date]. We've paused [feature] while we look into it. Your [data type] [was / wasn't] affected. We'll update you here by [time]."
[What happened]  [What to do]

### B. Message to affected users
Subject: "What our AI assistant did in your account on [date]"
1. What happened: "Our AI assistant [action] in your account. It did this because [plain cause, e.g. it followed instructions hidden in a web page it was reading]."
2. What it touched: "[exact data or actions]. It did not touch [what it didn't]."
3. What we've done: "[paused, reversed, fixed]."
4. What you can do: "[step], or nothing, if [condition]."
5. Talk to a person: "[direct contact, not a general inbox]."

### C. Notice to an outside party the agent affected
"An AI agent operated by [company] accessed [system] on [date and time zone]. This was [our testing / a customer's use of our product]. Here is what it did: [actions]. The exact address involved: [checked URL]. Contact: [named person, direct line]."
Checklist before sending: [ ] says an AI agent acted  [ ] URL checked by a second person  [ ] sent to a monitored security contact

### D. Follow-up after the fix
"We've turned [feature] back on. Here's what changed: [new confirmation / new limit / new disclosure]. You can review what the assistant did in your account here: [link]."
```

## 5. Step 7: Review every agent flow for consent fatigue

```markdown
## Consent fatigue review: [flow name], [date], with [names]
Bring: a screen recording of the flow, the confirmation spec, prompt approval rates for 30 days

### 1. Count (10 min)
Prompts and confirmations in the flow: [N]
Guarding reversible actions: [N]   (target: 0)
Guarding permanent or outside-sending actions: [N]
Permanent or outside-sending actions with no confirmation: [N]   (target: 0)

### 2. Read the rates (10 min)
| Prompt | Approval rate | New users | Experienced users | Verdict: keep / rewrite / cut |
|---|---|---|---|---|

### 3. Check each card (20 min)
- [ ] Shows the real recipient, data, and amount
- [ ] Says when the request came from content the agent read
- [ ] Button names the action
- [ ] No "always allow" on level 3

### 4. Stop and see (10 min)
- [ ] Stop is visible at every step and works in one tap
- [ ] After stop, the user sees what was done and what can be undone
- [ ] "What the agent saw" opens in one tap from every answer and action

### 5. One change (10 min)
Change: [cut a prompt / rewrite a card / add a missing confirmation]
Owner: [name]   Date: [date]   Test added to the eval set: [ID]
```
