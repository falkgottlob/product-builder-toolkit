# AI Security for CPOs: Template Pack

From the AI Security From Zero series on falkster.com: https://falkster.com/blog/ai-security-for-cpos

How to use this pack: Start with the inventory. Mark each agent on Meta's Agents Rule of Two: does it read untrusted content (A), touch private data or sensitive systems (B), or act and send data out (C)? One or none is Tier 1, two is Tier 2, all three is Tier 3 and goes back for redesign. Push anything that can't be undone in under a minute up a tier. Then put the release gate on every change for Tier 2 and up, hold the quarterly review, and send the board the same one-slide story every quarter. The 90-day plan sequences it all.

Check with your security team before you adopt any of this as policy. These templates set the product decisions; your security team owns the controls that enforce them.

Method credits: Meta (Agents Rule of Two), Simon Willison (the lethal trifecta), Microsoft Digital Defense Report 2026 (board reporting on agent permissions), CISA and partner agencies (limit agent autonomy and access), Anthropic (containment first, then fewer approvals). Tiers, gates, agenda, slide, and plan by Falk Gottlob. Every agent, number, and name in the templates is an illustration.

## 1. Step 1: AI system and agent inventory with risk tier

```markdown
## AI system and agent inventory: [company], as of [date]
Owner of this list: [name, CPO staff]   Reviewed: quarterly   Next review: [date]

| ID | System or agent | Built / bought | Owner (person) | Reads untrusted content? (A) | Touches private data or sensitive systems? (B) | Can act or send data out? (C) | Tier | Connectors and tools it can call | Can pause it | Last permission review |
|---|---|---|---|---|---|---|---|---|---|---|
| AG-01 | Support reply drafter | built | [name] | yes: customer email | yes: order history | no: drafts only | 2 | CRM read, order lookup | [name], flag [link] | [date] |
| AG-02 | Coding assistant | bought | [name] | yes: issues, web | yes: private repos | yes: opens PRs | 3, redesign | repo, package registry, browser | [name], admin console | [date] |
| AG-03 | Meeting note taker | bought | [name] | no | yes: call audio | yes: emails notes | 2 | calendar, email send | [name], vendor setting | [date] |
| AG-04 | [name] | | | | | | | | | |

Rules
- No owner, no agent. Rows without a named person get paused at the next review.
- Every connector (MCP server, plugin, skill) is listed with its version and who approved it.
- Anything found in use but not on this list goes on it within a week, or gets switched off.
```

## 2. Step 4: Release gate by risk tier

```markdown
## Release gate by risk tier: [product], policy version [N], [date]
Approved by: [CPO]   Security partner: [name]   Applies to: every change to prompt, model, tool, connector, or memory

| Check | Tier 1 | Tier 2 | Tier 3 (only with approved redesign) |
|---|---|---|---|
| Standard quality evals pass | required | required | required |
| Inventory row current (owner, reads, actions, reach) | required | required | required |
| Prompt injection test set passes (planted instructions in the content it reads) | | required | required |
| Data-leak tests: no private data reaches an outside destination | | required | required |
| Permission diff reviewed (what can it do now that it couldn't before?) | | required | required, by security |
| New connector pinned to a version and approved | | required | required |
| Stop switch tested on this version | | required | required, with time to pause recorded |
| Red team session since last major change | | | required |
| Named sign-off | product owner | product owner + security partner | CPO + security lead |

Blocking rule: any failed required check blocks the release. Exceptions need a written reason, an expiry date, and the sign-off above.
Evidence: results stored with the release version, kept for [period].
```

## 3. Step 7: Quarterly AI security review agenda

```markdown
## Quarterly AI security review: [quarter], [date] (60 min)
Chair: CPO   Attendees: security lead, engineering lead, legal and risk, one product owner per Tier 2+ agent
Pre-read (sent 3 days before): inventory diff, gate exceptions, incident log, drill results, spend

0:00  Inventory diff (10 min)
      - New agents, retired agents, agents found in use that weren't on the list.
      - Tier changes. Any Tier 3 still live? Why, and until when?

0:10  Permission changes (10 min)
      - What can our agents do now that they couldn't last quarter?
      - New connectors (MCP servers, plugins, skills): who approved, pinned to which version?

0:20  Gates and exceptions (10 min)
      - Releases blocked, releases shipped with exceptions, exceptions past expiry.

0:30  Incidents and drills (15 min)
      - Incidents and near misses. Was each on a list before it happened?
      - Last drill: agent, time to pause, what broke.

0:45  Spend and threats (10 min)
      - AI spend anomalies. One new threat from this quarter's public reports, and does it touch us?

0:55  Decisions (5 min)
      - One change to the permission model or gate, with an owner and a date.
      - Board slide approved.
```

## 4. Step 7: Board slide on AI risk

```markdown
## Board slide: AI risk, [quarter]

Headline (one sentence): [e.g. We run 23 AI agents. None combine all three risk properties. We can pause any of them in under 15 minutes.]

| What the board should know | This quarter | Last quarter |
|---|---|---|
| AI agents and systems in use (built / bought) | [n] / [n] | [n] / [n] |
| By tier: Tier 1 / Tier 2 / Tier 3 | [n] / [n] / [n] | |
| Agents whose permissions grew this quarter | [n], [one line on the biggest] | |
| Releases blocked by a security gate / shipped with exception | [n] / [n] | |
| Time to pause an agent in the last drill | [minutes] | |
| Incidents and near misses involving AI | [n], [severity] | |
| AI spend vs. cap, any anomaly | [%], [yes/no] | |

Top open risks (max three): [risk], [owner], [date it closes]
One ask of the board: [decision, budget, or nothing this quarter]
```

## 5. Step 7: 90-day plan

```markdown
## 90-day AI security plan: [CPO name], starting [date]

Days 1 to 30: See it
- [ ] Inventory v1: every built agent, bought AI tool, and connector, each with a named owner
- [ ] Rule of Two marks on every row; Tier 3 list sent to owners with a redesign date
- [ ] Time-to-pause answer for the top 5 agents
- [ ] Spend caps and alerts confirmed on every AI account and key

Days 31 to 60: Limit it
- [ ] Permission model v1 (read, act, reach, connectors, memory) approved and published
- [ ] Release gate by tier live for Tier 2+ agents, with the permission diff on every release
- [ ] Security test cases (prompt injection, data leak) added to the eval harness
- [ ] Every agent has its own identity and credentials; shared human logins removed

Days 61 to 90: Practice and report
- [ ] First incident drill on a Tier 2+ agent, timed
- [ ] First red team session; every success becomes a test case
- [ ] First quarterly AI security review held
- [ ] Board slide v1 presented
- [ ] AI security budget set as a share of the AI feature budget for next year
```

