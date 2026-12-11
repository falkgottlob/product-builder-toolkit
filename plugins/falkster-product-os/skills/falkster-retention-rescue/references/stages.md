# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Churn Signal Detection (Product Operations)
Inputs: Account cohort, usage trend, renewal dates, adoption/value metrics, support/call notes, historical outcomes.
- Establish eligible accounts, expected usage by lifecycle and comparable baselines; distinguish missing telemetry from zero usage.
- Identify behavior changes, quality incidents, unresolved commitments, sponsor changes and negative sentiment with dated evidence.
- Combine corroborating signals and alternative explanations, avoiding unsupported calibrated churn probabilities.
- Prioritize based on severity, time to renewal and actionable next step; record owner and evidence freshness.
- Track intervention, subsequent outcome and false positives; calibrate against known churn/retention cases when enough data exists.
Outputs: Risk register; evidence and alternatives; intervention plan; calibration follow-up.
Hard gate: Do not claim statistical probability without a validated model or send customer messages automatically.
Workflow handoff: Confirm signals and missing data.

## 2. Customer Commitment Audit (Product Builder)
Inputs: Timestamped transcript or notes, account, authorized commitments, roadmap, responsible contacts.
- Read exact statements with speaker and timestamp; preserve modality and conditionals. Distinguish customer ask, sales speculation, approved commitment and decision.
- Cross-check dates, scope and owner against authorized roadmap and contract sources, if accessible.
- Flag contradictions, missing approvals and deadlines; quote only the necessary evidence and redact identifiers as needed.
- Draft internal follow-ups with exact question and owner; external communication is a draft only.
- Prioritize unresolved promises by materiality and time sensitivity; mark date unknown rather than inventing it.
Outputs: Commitment ledger; ambiguity and risk flags; proposed clarifications; internal owners.
Hard gate: No promise is confirmed without an authorized source or explicit approval; no external messages are sent.
Workflow handoff: Reconcile promises and owner.

## 3. Adoption Gap (Product Builder)
Inputs: Eligibility, discovery, activation, task success, repeat use, cohort definitions, qualitative feedback.
- Instrument or reconstruct the adoption funnel from eligibility through successful repeat use; check instrumentation completeness.
- Segment by account size, role, use case, access, version and exposure; avoid pooling incompatible populations.
- Identify the first materially leaky transition; contrast users who succeed with those who abandon.
- Test hypotheses for awareness, access, setup, usability, trust, value, switching costs and instrumentation errors.
- Select a targeted intervention at the bottleneck, not a generic marketing push. Specify counterfactual, guardrails and measurement period.
- Recommend whether to fix experience, distribution, positioning, product value or data quality.
Outputs: Cohort funnel; diagnosed bottleneck; intervention and experiment; ownership.
Hard gate: No product-change recommendation if the apparent gap is explainable by missing eligibility or instrumentation.
Workflow handoff: Identify the earliest meaningful adoption bottleneck.

## 4. Field to Product (Forward Deployed Engineer)
Inputs: Field requests, deployment evidence, customer constraints, segment, existing roadmap, maintenance cost.
- Separate universal workflow needs, configuration, integration adapters and truly customer-specific exceptions.
- Cluster evidence across customers; capture affected denominator, repeatability, revenue and maintenance impact.
- Compare core product, configurable policy, extension, partner solution and no-build options.
- Define reusable contract and backwards compatibility; identify customer acceptance and internal product ownership.
- Create evidence-backed recommendation, sunset path for exceptions and feedback loop from field success to roadmap.
Outputs: Reusable capability brief; exception register; tradeoffs; product handoff.
Hard gate: Do not generalize from one customer without corroboration; do not promise roadmap delivery.
Workflow handoff: Distinguish reusable product gaps from account exceptions.

## 5. Agentic UX Audit (Designer)
Inputs: Screens or running workflow, user jobs, observed interactions, permissions, failure traces, task metrics.
- Walk through representative tasks from intent to verified outcome, including ambiguous and interrupted journeys.
- Inspect orientation, action previews, system state, provenance, uncertainty, reversible actions and escalation.
- Test latency tails, partial completion, errors, refusal, retry, undo, state restoration and keyboard/screen-reader usability where possible.
- Classify issues by user harm, frequency and recoverability; distinguish observed failures from hypotheses.
- Propose behavior changes and interaction alternatives, each tied to user evidence and an acceptance test.
Outputs: Task walkthrough; severity-ranked UX findings; behavior changes; acceptance tests.
Hard gate: Never claim accessibility or recovery passed without testing; no production action during the audit.
Workflow handoff: Review experience friction if relevant; otherwise state why not.

## 6. Customer Value Proof (Forward Deployed Engineer)
Inputs: Success criteria, baseline, usage and verified outcome events, deployment dates, customer feedback, cost.
- Translate agreed customer value into observable measures with denominators, windows and baseline; clarify contract versus aspiration.
- Trace usage through actual completed jobs and validated outputs; deduplicate retries and identify missing data.
- Compare before/after or controlled cohorts; capture time, quality, human escalation, rework and cost.
- Identify adoption or reliability barriers and quantify uncertainty; validate interpretations with customer owners where possible.
- Draft a value review with confirmed outcomes, open gaps, next interventions and decision dates.
Outputs: Customer value scorecard; evidence ledger; adoption barriers; next outcome review.
Hard gate: Do not claim ROI, savings or causal impact without calculation and appropriate evidence.
Workflow handoff: Establish agreed intervention success criteria.

## 7. Count What Landed (Product Builder)
Inputs: Release dates, eligible and exposed cohorts, baseline, outcome events, guardrails, attribution design.
- Define an outcome event representing value completed, not an impression or click. Specify denominator and observation window.
- Reconcile eligible, exposed, activated, retained and successful cohorts; identify missing or duplicate events.
- Compare baseline and post-release with consistent definitions, controlling for seasonality, composition and other releases where possible.
- Distinguish observed association from causal effect; use a holdout or credible comparison if available.
- Quantify impact and uncertainty plus adverse guardrails, support load and cost per successful outcome.
- Propose invest, iterate, stop or measure longer; record owner, decision and follow-up date.
Outputs: Outcome scorecard; cohort funnel; attribution limits; recommendation; follow-up.
Hard gate: Do not equate shipment, impressions or feature clicks to customer success.
Workflow handoff: Measure impact with attribution limits.
