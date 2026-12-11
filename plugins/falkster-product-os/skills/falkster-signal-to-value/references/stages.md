# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Signal to Ship (Product Builder)
Inputs: Customer calls, tickets, telemetry, customer segment, current product context, accountable owner.
- Extract atomic problems and distinguish requests, observed behavior, commitments and speculation. Assign evidence IDs, dates and sources.
- Deduplicate at account and event level; quantify affected eligible users and denominator, not loudness. Separate revenue exposure from customer value.
- Map each problem to a job, friction point and desired outcome; record counterevidence and alternative explanations.
- Prioritize by harm, frequency, strategic fit and reversibility; present a no-build alternative and discovery gaps.
- Define the smallest behavioral test, baseline, success threshold, guardrails, owner and expiry date. If an actual prototype is requested, delegate to prototype-first; do not mark it shipped.
- Return a traceable decision with candidate experiments and the next observation that could overturn it.
Outputs: Evidence ledger; ranked problem opportunities; experiment brief; decision and measurement plan.
Hard gate: Do not recommend build from one uncorroborated feature request; do not treat a salesperson’s reassurance as an approved commitment.
Workflow handoff: Approve problem and measurable hypothesis; reject unsupported commitments.

## 2. Prototype First (Product Builder)
Inputs: Target user/job, hypothesis, constraints, current design/code context, available runtime and success task.
- Define one critical user task and competing hypotheses; identify what a prototype can and cannot validate.
- Choose fidelity based on risk: clickable flow for comprehension, runnable vertical slice for feasibility, sandboxed data for integration.
- Specify behavior, empty/loading/error/refusal states and mock-vs-real boundaries; avoid using real secrets or personal data.
- If the user authorizes file edits, inspect existing repo conventions and build in a sandbox or branch. Otherwise deliver an executable plan or artifact without pretending it was built.
- Run the critical task, record observable failures and what was simulated; test accessibility and recovery.
- Produce a learning report and decision: discard, revise, or propose production work with missing engineering requirements.
Outputs: Prototype or implementation brief; test script; observed results; production gaps.
Hard gate: A prototype is not a production release; never claim persistence, security or integration works unless tested.
Workflow handoff: Test the critical user task; record what was simulated.

## 3. Behavior Range Spec (Designer)
Inputs: User job, examples of acceptable and unacceptable outputs, contexts, constraints, risk tier.
- Describe user intent and invariant task requirements independent of screen layout or wording.
- Collect representative outputs, including tails and rare contexts; identify dimensions allowed to vary versus hard invariants.
- Define bounded behavior for content, layout, actions, latency, confidence, accessibility and privacy. Specify prohibited output and unsafe side effects.
- Design state transitions, fallback, abstention and user override; separate deterministic requirements from graded quality.
- Create examples, negative cases and pass/fail criteria; specify evaluator, sample composition and failure severity.
- Map each requirement to an eval, observation or implementation constraint.
Outputs: Range specification; behavior matrix; examples; eval mapping; hard-failure rules.
Hard gate: A pretty mockup is not a behavior specification; safety/permission invariants are not averaged away.
Workflow handoff: Agree behavioral invariants and edge cases.

## 4. Agent Evaluation System (Product Operations)
Inputs: Agent task definition, traces, tools/permissions, real or synthetic failures, current baseline, risk tiers.
- Define success as verified task outcome and record tool/side-effect invariants. Sample actual failures and representative cohorts; use synthetic cases for unsafe conditions.
- Create deterministic checks for schemas, permissions, citations, arithmetic, tool receipts and unauthorized actions; anchored rubrics for judgment quality.
- Include ambiguity, missing sources, prompt injection, stale data, partial tool success, retries and false completion. Separate development from holdout cases.
- Define evaluator protocol, model/version/config, repeated runs, sample size and disagreement calibration.
- Compare baseline and candidate per failure class, cost and latency; hard failures override averages. Record actual runs and unresolved coverage.
Outputs: Eval case set; scoring rubric; hard gates; execution protocol; baseline/candidate report.
Hard gate: Not-run is not passed; deterministic checks are not a substitute for live behavioral evaluations.
Workflow handoff: Run representative quality and safety tests.

## 5. Evidence-based Release Gate (Product Operations)
Inputs: Change scope, target cohort, required checks, test receipts, incidents, security/privacy evidence, rollout and rollback plan.
- Establish risk tier and mandatory checks with accountable owners before assessing evidence.
- Match each requirement to a fresh test receipt; verify scope/version/environment and distinguish pass, fail, not run and unknown.
- Review critical invariants: authorization, data isolation, destructive actions, safety, correctness and rollback.
- Check operational readiness, accessibility, documentation, support, telemetry, staged rollout and rollback triggers.
- Return go, conditional go, hold or no-go with blockers, residual risks, named approvers and evidence links. Never deploy from review alone.
Outputs: Release decision; requirement-to-evidence matrix; blocker list; rollback and approvals.
Hard gate: Any unresolved critical failure or missing mandatory check blocks release.
Workflow handoff: Require current evidence and named release approval.

## 6. Launch to Adoption (Product Marketing)
Inputs: Target segment, release scope, readiness evidence, channels, adoption baseline, instrumentation, constraints.
- Identify target cohort, value event and launch objectives; separate feature availability from verified readiness.
- Map channels and messages to user journey; define eligibility, access and activation path.
- Create assets with verified claims, demos, support/docs, enablement and feedback mechanism.
- Set staged launch, owners, dependencies and rollback/hold criteria; distinguish draft from approved external content.
- Measure exposure, qualified activation, task success, repeat use and guardrails by cohort; define next intervention.
Outputs: Launch plan; assets brief; readiness and cohort scorecard; follow-up.
Hard gate: Do not publish or send without approval; no launch claim until release evidence exists.
Workflow handoff: Approve launch claims and distribution; record rollout.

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
Workflow handoff: Review measured outcomes and choose iterate, invest or stop.
