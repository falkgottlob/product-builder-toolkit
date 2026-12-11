# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Strategy to Outcomes (Chief Product Officer)
Inputs: Company strategy, customer evidence, market context, financial constraints, product portfolio, baseline.
- State strategic choice: target customers, differentiated value, capabilities and what will not be pursued.
- Build a causal hypothesis linking choices to customer behavior and business results, with evidence and assumptions.
- Define outcome metrics with denominator, baseline, target, time window and guardrails; avoid output-count targets.
- Translate into bounded bets, decision rights and investment constraints; identify dependencies and contradictory goals.
- Set review cadence and falsification triggers; show unresolved questions and alternative strategies.
Outputs: Strategy memo; outcome tree; bets and non-goals; review and kill criteria.
Hard gate: Do not treat aspiration or revenue target alone as a strategy.
Workflow handoff: Confirm strategic choice and outcome metric.

## 2. Outcome Roadmap (Product Builder)
Inputs: Strategy, problems, baseline metrics, capacity/dependencies, existing commitments and constraints.
- Map proposed work to strategic outcomes with baseline, target cohort and value hypothesis.
- Separate contractual commitments from experiments and options; preserve real dependencies and confidence levels.
- Rank bets using risk, expected learning, customer impact and cost; avoid precision unsupported by evidence.
- Sequence by information value and prerequisite constraints; expose capacity tradeoffs and work to stop.
- Assign decision checkpoints, outcome owners and expiry dates; distinguish dates that are committed from forecasts.
Outputs: Outcome roadmap; dependency map; explicit tradeoffs; checkpoints and decision owners.
Hard gate: No date or scope promise without an accountable owner and authorized commitment.
Workflow handoff: Define bounded bets and learning checkpoints.

## 3. Evidence-backed Positioning (Product Marketing)
Inputs: Customer interviews, win/loss, competitor/alternative evidence, product capabilities, segment and proof.
- Identify target buyer, user, job, trigger and current alternative including manual work or doing nothing.
- Extract customer language and decision criteria; distinguish observed evidence from positioning hypotheses.
- Map differentiators to verifiable capability and outcome proof; compare alternatives fairly without fabricated competitor claims.
- Generate positioning options and test comprehension, relevance and credibility with target audience.
- Produce message hierarchy and claim ledger, including prohibited or unverified statements and validation plan.
Outputs: Positioning brief; message hierarchy; claim ledger; test plan.
Hard gate: No superlatives, guarantees or competitor claims without support; no fabricated testimonials.
Workflow handoff: Validate buyer and customer evidence.

## 4. Journey to Behavioral Spec (Designer)
Inputs: Journey map, user roles, observed pain, systems, dependencies and accessibility needs.
- Identify moments of value, uncertainty and handoff; name the actor accountable at each point.
- Map evidence-backed failure modes and required information flow, including offline or cross-channel transitions.
- Specify invariant behaviors and state changes independent of final visual composition; surface conflicting needs.
- Define recoverability, error messaging, consent, assistance and accessibility constraints.
- Write scenario-based acceptance tests and prioritize the path with greatest observed friction.
Outputs: Behavioral journey; handoff requirements; acceptance scenarios; priority.
Hard gate: Do not replace user research with a plausible invented persona.
Workflow handoff: Specify critical tasks and handoffs.

## 5. Prototype First (Product Builder)
Inputs: Target user/job, hypothesis, constraints, current design/code context, available runtime and success task.
- Define one critical user task and competing hypotheses; identify what a prototype can and cannot validate.
- Choose fidelity based on risk: clickable flow for comprehension, runnable vertical slice for feasibility, sandboxed data for integration.
- Specify behavior, empty/loading/error/refusal states and mock-vs-real boundaries; avoid using real secrets or personal data.
- If the user authorizes file edits, inspect existing repo conventions and build in a sandbox or branch. Otherwise deliver an executable plan or artifact without pretending it was built.
- Run the critical task, record observable failures and what was simulated; test accessibility and recovery.
- Produce a learning report and decision: discard, revise, or propose production work with missing engineering requirements.
Outputs: Prototype or implementation brief; test script; observed results; production gaps.
Hard gate: A prototype is not a production release; never claim persistence, security or integration works unless tested.
Workflow handoff: Test key hypothesis.

## 6. Evidence-based Release Gate (Product Operations)
Inputs: Change scope, target cohort, required checks, test receipts, incidents, security/privacy evidence, rollout and rollback plan.
- Establish risk tier and mandatory checks with accountable owners before assessing evidence.
- Match each requirement to a fresh test receipt; verify scope/version/environment and distinguish pass, fail, not run and unknown.
- Review critical invariants: authorization, data isolation, destructive actions, safety, correctness and rollback.
- Check operational readiness, accessibility, documentation, support, telemetry, staged rollout and rollback triggers.
- Return go, conditional go, hold or no-go with blockers, residual risks, named approvers and evidence links. Never deploy from review alone.
Outputs: Release decision; requirement-to-evidence matrix; blocker list; rollback and approvals.
Hard gate: Any unresolved critical failure or missing mandatory check blocks release.
Workflow handoff: Require verified readiness; stop if incomplete.

## 7. Launch to Adoption (Product Marketing)
Inputs: Target segment, release scope, readiness evidence, channels, adoption baseline, instrumentation, constraints.
- Identify target cohort, value event and launch objectives; separate feature availability from verified readiness.
- Map channels and messages to user journey; define eligibility, access and activation path.
- Create assets with verified claims, demos, support/docs, enablement and feedback mechanism.
- Set staged launch, owners, dependencies and rollback/hold criteria; distinguish draft from approved external content.
- Measure exposure, qualified activation, task success, repeat use and guardrails by cohort; define next intervention.
Outputs: Launch plan; assets brief; readiness and cohort scorecard; follow-up.
Hard gate: Do not publish or send without approval; no launch claim until release evidence exists.
Workflow handoff: Approve claims, eligibility and rollout plan.

## 8. Count What Landed (Product Builder)
Inputs: Release dates, eligible and exposed cohorts, baseline, outcome events, guardrails, attribution design.
- Define an outcome event representing value completed, not an impression or click. Specify denominator and observation window.
- Reconcile eligible, exposed, activated, retained and successful cohorts; identify missing or duplicate events.
- Compare baseline and post-release with consistent definitions, controlling for seasonality, composition and other releases where possible.
- Distinguish observed association from causal effect; use a holdout or credible comparison if available.
- Quantify impact and uncertainty plus adverse guardrails, support load and cost per successful outcome.
- Propose invest, iterate, stop or measure longer; record owner, decision and follow-up date.
Outputs: Outcome scorecard; cohort funnel; attribution limits; recommendation; follow-up.
Hard gate: Do not equate shipment, impressions or feature clicks to customer success.
Workflow handoff: Evaluate impact and decide next investment.
