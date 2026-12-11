# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. AI Unit Economics (Chief Product Officer)
Inputs: Revenue definition and period, attempts, successful outcomes, inference/tool/infrastructure costs, human rework, allocation rules.
- Define a successful outcome and reconcile attempts, retries, failures and accepted outcomes; avoid counting retries as value.
- Classify attributable variable costs and allocated costs with explicit units, assumptions and sources. Reconcile period and cohort.
- Compute cost per successful outcome = relevant total cost / verified successes; compute revenue per outcome and gross margin only on consistent recognized revenue/cost basis.
- Stress-test volume, model mix, retry/escalation rate, quality and pricing; expose break-even conditions and uncertain allocations.
- Identify operational and commercial levers without sacrificing hard quality or security gates; provide sensitivity table.
Outputs: Unit economics model; assumptions; sensitivity and break-even; recommended levers.
Hard gate: Zero or unknown successes makes cost per success undefined; do not invent revenue or margin.
Workflow handoff: Confirm comparable cost and revenue basis.

## 2. AI Pricing Migration (Chief Product Officer)
Inputs: Current contracts and entitlements, cohorts, usage and value, price/COGS, renewal dates, objections, constraints.
- Reconcile current contract terms, customer segments, revenue and cost baselines; protect confidential account information.
- Model proposed pricing against actual usage distributions, including tail usage, spend predictability and failure/rework cost.
- Estimate cohort impact and downside scenarios for ARR, retention, gross margin and customer value; distinguish forecasts from observations.
- Define migration waves, eligibility, grandfathering or exception policies, communication and approval owners.
- Set leading indicators, rollback/hold triggers, customer success checkpoints and review dates; do not promise terms without approval.
Outputs: Migration cohort model; economic scenarios; communication and decision gates.
Hard gate: No unauthorized contract changes, quotes or customer sends; do not use average-only exposure model.
Workflow handoff: Model cohort tails, exceptions and migration gates.

## 3. Red-team a Decision (Product Builder)
Inputs: Decision proposal, source evidence, constraints, alternatives, expected outcomes, decision owner.
- State the decision and what becomes difficult to reverse. Separate must-haves from preferences.
- Construct the strongest competing explanation and at least one credible alternative, including no action.
- List assumptions ranked by uncertainty and consequence; link each to evidence or label untested.
- Run a premortem across customer, economics, delivery, security and adoption; identify earliest observable failure signals.
- Define cheap falsification tests, decision expiry and reversible boundaries. Avoid fake numerical certainty.
- Recommend proceed, test, defer or reject, with explicit minority view and what would change the recommendation.
Outputs: Decision record; assumptions table; failure modes; falsification plan; conditional recommendation.
Hard gate: If the decision is irreversible or material and evidence is missing, recommend hold or a reversible test.
Workflow handoff: Challenge assumptions and model downside.

## 4. Evidence-backed Positioning (Product Marketing)
Inputs: Customer interviews, win/loss, competitor/alternative evidence, product capabilities, segment and proof.
- Identify target buyer, user, job, trigger and current alternative including manual work or doing nothing.
- Extract customer language and decision criteria; distinguish observed evidence from positioning hypotheses.
- Map differentiators to verifiable capability and outcome proof; compare alternatives fairly without fabricated competitor claims.
- Generate positioning options and test comprehension, relevance and credibility with target audience.
- Produce message hierarchy and claim ledger, including prohibited or unverified statements and validation plan.
Outputs: Positioning brief; message hierarchy; claim ledger; test plan.
Hard gate: No superlatives, guarantees or competitor claims without support; no fabricated testimonials.
Workflow handoff: Validate customer-facing value proposition.

## 5. Sales Enablement and Promise Safety (Product Marketing)
Inputs: Product capabilities, approved pricing/terms, security posture, supported workflows, competitor and objection evidence.
- Map buyer objections and target scenarios to verifiable capability, proof and limitation.
- Create demo paths with explicit simulated versus real functionality; include known failure and recovery behavior.
- Develop objection responses, discovery questions and comparison language, qualified to verified facts.
- Specify commitment boundaries, escalation for roadmap/security/pricing questions and approved source owners.
- Provide roleplay test cases and measure claim accuracy, useful conversations and downstream customer outcomes.
Outputs: Enablement guide; demo script; objection matrix; claim guardrails and evals.
Hard gate: Never promise unapproved features, security certifications, pricing or dates; no fabricated references.
Workflow handoff: Approve claims and escalation paths; no contract changes.

## 6. Churn Signal Detection (Product Operations)
Inputs: Account cohort, usage trend, renewal dates, adoption/value metrics, support/call notes, historical outcomes.
- Establish eligible accounts, expected usage by lifecycle and comparable baselines; distinguish missing telemetry from zero usage.
- Identify behavior changes, quality incidents, unresolved commitments, sponsor changes and negative sentiment with dated evidence.
- Combine corroborating signals and alternative explanations, avoiding unsupported calibrated churn probabilities.
- Prioritize based on severity, time to renewal and actionable next step; record owner and evidence freshness.
- Track intervention, subsequent outcome and false positives; calibrate against known churn/retention cases when enough data exists.
Outputs: Risk register; evidence and alternatives; intervention plan; calibration follow-up.
Hard gate: Do not claim statistical probability without a validated model or send customer messages automatically.
Workflow handoff: Identify and investigate migration risk signals.

## 7. Customer Value Proof (Forward Deployed Engineer)
Inputs: Success criteria, baseline, usage and verified outcome events, deployment dates, customer feedback, cost.
- Translate agreed customer value into observable measures with denominators, windows and baseline; clarify contract versus aspiration.
- Trace usage through actual completed jobs and validated outputs; deduplicate retries and identify missing data.
- Compare before/after or controlled cohorts; capture time, quality, human escalation, rework and cost.
- Identify adoption or reliability barriers and quantify uncertainty; validate interpretations with customer owners where possible.
- Draft a value review with confirmed outcomes, open gaps, next interventions and decision dates.
Outputs: Customer value scorecard; evidence ledger; adoption barriers; next outcome review.
Hard gate: Do not claim ROI, savings or causal impact without calculation and appropriate evidence.
Workflow handoff: Measure customer outcomes and next interventions.

## 8. Weekly Product Review (Product Operations)
Inputs: Outcome dashboard, decisions, customer signals, delivery/quality data, commitments, incidents, prior actions.
- Reconcile outcome metrics, dates, source quality and prior commitments; distinguish changes from stale items.
- Identify material deviations, risks and cross-role dependencies with evidence; avoid repeating routine green status.
- Review decisions due, unresolved ownership and interventions; propose tradeoffs and explicitly stop low-value work.
- Create concise pre-read with facts, asks and open questions; route unresolved gates to named owners.
- Maintain decision/action ledger with due dates and verification criteria; track subsequent closure by receipts, not status labels.
Outputs: Weekly review; exception list; decision agenda; action ledger.
Hard gate: Do not mark an action closed without evidence; do not fabricate metric movement.
Workflow handoff: Review cohorts and hold/rollback triggers.
