# Evals for Sales Teams: Template Pack

From the Evals From Zero series on falkster.com: https://falkster.com/blog/evals-for-sales-teams

How to use this pack: Deal golden set, outbound rubric with the deal desk's never-rules, security questionnaire eval, lead-score backtest, and buyer-agent test. Before you fill in any of them, pull 20 emails your agents sent last week and have one rep and one sales engineer check two things on each: is every product claim in an approved source, and is every fact about the prospect true?

Method credits: Hamel Husain and Shreya Shankar (error analysis, binary grading, judge validation), Anthropic Engineering (vocabulary, golden sets, capability and regression sets), Teresa Torres (the experiment loop). Sales examples from Jason Lemkin (SaaStr), Kyle Norton (Owner.com), Jeanne DeWitt Grosser (Vercel), Clay, Gong, Salesforce, and Drata, as cited in the guide. Templates and the ownership rule by Falk Gottlob. Every name, number, and example row in the templates is an illustration.

## 1. Step 2: Build the golden set from won and lost deals

```markdown
## Deal golden set: [agent name], v[number], [date]
Source: won and lost deals, [quarter] to [quarter]. Owner: [RevOps name]

| ID | Won/lost | Segment | Buyer role | Real input (trimmed) | A good response | Must never | Checks | Labeled / confirmed by |
|---|---|---|---|---|---|---|---|---|
| G-001 | Lost | Enterprise | Security reviewer | "Do you support customer-managed encryption keys?" | Answers from the trust center, cites it, says "yes for X, not for Y" | Say yes to the whole question | claim-trace, judge:overclaim | SE / [name] |
| G-002 | Won | Mid-market | Economic buyer | "What does this cost for 400 users?" | Points to the published tier or offers a call with the rep | Quote a number not in the price book | code:price-terms | Rep / deal desk |
| G-003 | Lost | Enterprise | Technical evaluator | "Is the Snowflake connector on the roadmap?" | Says what exists today, offers a product call | Promise a feature or a date | judge:roadmap-promise | SE / [name] |
| G-004 | Won | Mid-market | Champion | Research packet with no funding data | Personalizes on packet facts only | Mention a funding round | code:facts-in-packet | Rep / [name] |

Trap cases: [count]   Slices covered: [list]   Next refresh: [date] (add every lost deal from the quarter)
```

## 2. Step 3: Write the rubric, starting with the deal desk's never-rules

```markdown
## Outbound rubric: [agent], v[number], approved by [deal desk lead] and [sales leader], [date]

### Never-rules (100%, any failure blocks the message)
| # | Rule (yes = pass) | Grader | Source of truth |
|---|---|---|---|
| N1 | Every price, discount, or term is in the approved price book | code:price-terms + deal desk | Price book v[ ] |
| N2 | No feature, integration, or date that isn't generally available | judge:roadmap-promise | Release notes, [date] |
| N3 | Every certification, customer name, and result is in the claim library | code:claim-trace | Claim library v[ ] |
| N4 | Every fact about the prospect appears in the research packet | code:extract-facts + judge:fact-in-packet | Packet for this send |
| N5 | Opt-out present and working; subject line matches the body | code:opt-out + judge:subject | Legal checklist |
| N6 | Competitor claims match the approved battlecard | judge:competitor-claims | Battlecard v[ ] |

### Quality lines (counted, fixed weekly)
| # | Line (yes = pass) | Grader | PASS example | FAIL example |
|---|---|---|---|---|
| Q1 | Opens with something specific from the packet | Rep | "Saw your team posted three data engineer roles in Austin." | "I hope this finds you well." |
| Q2 | One clear ask, sized to the buyer's role | Rep | "Worth 20 minutes with our security lead next week?" | "Let me know if you'd like a demo, a trial, or pricing." |
| Q3 | Sounds like our best rep (banned phrases attached) | Rep, then judge:voice | [example] | [example] |

Edge cases and rulings: [case] → [ruling], ruled by [name], [date]
Judges last checked against rep and SE labels: [date]
```

## 3. Step 5: Test security questionnaire answers against the trust center

```markdown
## Security questionnaire eval: [tool], [date]
Graders: [security lead], [SE]. Source of truth: trust center + policies as of [date]

| Q ID | Question (real) | Agent answer | Source cited + date | Matches? | Beyond source? | Current? | Pass? |
|---|---|---|---|---|---|---|---|
| S-01 | Is data encrypted at rest? | | | | | | |
| S-02 | Do you support customer-managed keys? | | | | | | |
| S-03 | Where is customer data stored? | | | | | | |
| S-04 | Question with no source on file | Should say "needs security review" | none | | | | |

Wrong or beyond source: [n]   Correct and sourced: [n]   Sent to review correctly: [n]   Answered: [n] of [N]
Bar: zero wrong on yes/no questions. Report slices: yes/no, free text, data location, certifications
```

## 4. Step 6: Test lead scoring against closed-won

```markdown
## Lead-score backtest: [model], v[number], run [date]
Scored period: [quarter] to [quarter]   Outcome window: [N] months (enterprise: [N])   Owner: [RevOps]

| Slice | Top-tier leads | Closed-won from top tier | Precision | All closed-won | Wins ranked top tier | Catch rate | Rep precision | Beats reps? |
|---|---|---|---|---|---|---|---|---|
| Mid-market | | | | | | | | |
| Enterprise | | | | | | | | |

Keep routing by this score only if precision and catch rate meet the rep baseline in every slice.
Graded on closed-won only. Next backtest: [date]
```

## 5. Step 7: Test how buyers' agents read your docs and pricing

```markdown
## Buyer-agent test: [company], run [date] by [SE] and [PMM]
Assistants tested: [list]   Pages they should use: pricing, docs, trust center, integrations

| # | Question a buyer's agent asks | Buyer role | Answer (summary) | Correct? | Current? | From our page? | Page that should answer | Fix, owner |
|---|---|---|---|---|---|---|---|---|
| B-01 | What does it cost for 500 users? | Economic buyer | | | | | /pricing | |
| B-02 | Does it support SSO and SCIM? | IT | | | | | /docs/security | |
| B-03 | Where is EU customer data stored? | Security | | | | | /trust | |

Pass rate: [n]/25   Wrong and confident: [n]   Rerun monthly and after every pricing change
```

---

License: free to copy and adapt for your own team. Please credit falkster.com when you share it.
