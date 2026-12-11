# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Red-team a Decision (Product Builder)
Inputs: Decision proposal, source evidence, constraints, alternatives, expected outcomes, decision owner.
- State the decision and what becomes difficult to reverse. Separate must-haves from preferences.
- Construct the strongest competing explanation and at least one credible alternative, including no action.
- List assumptions ranked by uncertainty and consequence; link each to evidence or label untested.
- Run a premortem across customer, economics, delivery, security and adoption; identify earliest observable failure signals.
- Define cheap falsification tests, decision expiry and reversible boundaries. Avoid fake numerical certainty.
- Recommend proceed, test, defer or reject, with explicit minority view and what would change the recommendation.
Outputs: Decision record; assumptions table; failure modes; falsification plan; conditional recommendation.
Hard gate: If the decision is irreversible or material and evidence is missing, recommend hold or a reversible test.
Workflow handoff: Approve risk tier and falsifiable hypothesis.

## 2. Interaction Contract (Designer)
Inputs: Actors, actions, side effects, permission model, workflow states, recovery requirements.
- Enumerate actor intents and action classes: read, draft, reversible write, consequential write, external send.
- Define required context, preview and explicit approval for each action class; scope approval to concrete target and effects.
- Model states including idle, planning, awaiting approval, running, partial, succeeded, failed, canceled and unknown.
- Specify transitions, idempotency keys, receipt requirements, undo availability and handling of stale approvals.
- Provide copy and accessibility semantics for state announcements; map transitions and unauthorized attempts to tests.
Outputs: State machine; action policy; UI behavior; approval and recovery tests.
Hard gate: Never represent a planned action as completed; approval UI is not backend authorization.
Workflow handoff: Approve action and state transitions.

## 3. Dynamic UI Specification (Designer)
Inputs: Intent taxonomy, permitted components, data schemas, backend action contracts, devices and design tokens.
- Identify tasks that benefit from dynamic UI versus stable deterministic screens; define fallback for unknown intents.
- Specify allowed component vocabulary, typed props, required states and validation; reject unrecognized action IDs, URLs and arbitrary executable code.
- Separate model-proposed layout from server-authorized action binding; preserve canonical data and permissions.
- Define accessibility, focus order, responsive rules, localization, rendering limits, latency and visual consistency.
- Test malformed props, prompt injection, conflicting state, unavailable data, duplicate actions and keyboard access. Record what renderer can enforce.
Outputs: Component schema outline; renderer constraints; action contract; adversarial test matrix.
Hard gate: Never allow model-generated UI to grant itself permissions or execute arbitrary code.
Workflow handoff: Validate renderer and action constraints if UI is generated; otherwise mark not applicable with rationale.

## 4. Agent Security and Permission Gate (Product Operations)
Inputs: Tool inventory, scopes, data classes, action flows, architecture, approved test environment, prior issues.
- Enumerate trust boundaries and tool capabilities; identify read, draft, write, destructive and external actions.
- Check server-enforced authentication/authorization, least privilege, separation of tenant/user context and secrets handling.
- Construct authorized negative tests for prompt injection, tool output manipulation, scope confusion, data exfiltration, stale approvals and duplicate effects.
- Verify that plans are not receipts; require explicit approval for consequential actions and reconciliation after ambiguous tool errors.
- Rank findings by harm and exploitability, document evidence and block unresolved critical issues; propose targeted regression tests.
Outputs: Threat and permission matrix; findings; negative cases; remediation and release gate.
Hard gate: Instruction-level safeguards do not replace backend enforcement; no live exploit without authorization.
Workflow handoff: Resolve critical permission and data findings.

## 5. Agent Evaluation System (Product Operations)
Inputs: Agent task definition, traces, tools/permissions, real or synthetic failures, current baseline, risk tiers.
- Define success as verified task outcome and record tool/side-effect invariants. Sample actual failures and representative cohorts; use synthetic cases for unsafe conditions.
- Create deterministic checks for schemas, permissions, citations, arithmetic, tool receipts and unauthorized actions; anchored rubrics for judgment quality.
- Include ambiguity, missing sources, prompt injection, stale data, partial tool success, retries and false completion. Separate development from holdout cases.
- Define evaluator protocol, model/version/config, repeated runs, sample size and disagreement calibration.
- Compare baseline and candidate per failure class, cost and latency; hard failures override averages. Record actual runs and unresolved coverage.
Outputs: Eval case set; scoring rubric; hard gates; execution protocol; baseline/candidate report.
Hard gate: Not-run is not passed; deterministic checks are not a substitute for live behavioral evaluations.
Workflow handoff: Run representative and adversarial tests with trace receipts.

## 6. Evidence-based Release Gate (Product Operations)
Inputs: Change scope, target cohort, required checks, test receipts, incidents, security/privacy evidence, rollout and rollback plan.
- Establish risk tier and mandatory checks with accountable owners before assessing evidence.
- Match each requirement to a fresh test receipt; verify scope/version/environment and distinguish pass, fail, not run and unknown.
- Review critical invariants: authorization, data isolation, destructive actions, safety, correctness and rollback.
- Check operational readiness, accessibility, documentation, support, telemetry, staged rollout and rollback triggers.
- Return go, conditional go, hold or no-go with blockers, residual risks, named approvers and evidence links. Never deploy from review alone.
Outputs: Release decision; requirement-to-evidence matrix; blocker list; rollback and approvals.
Hard gate: Any unresolved critical failure or missing mandatory check blocks release.
Workflow handoff: Hold if mandatory tests are absent or failing.

## 7. Release Communications (Product Marketing)
Inputs: Verified release changes, affected users, rollout status, known limitations, documentation and support path.
- Separate shipped, rolling out, preview, planned and deprecated; link each claim to release evidence.
- Identify affected audiences, jobs, prerequisites and compatibility; explain user benefit without hype.
- Draft channel-appropriate announcement, in-product copy, support notes and upgrade instructions.
- Include known limitations, migration steps, fallback and support paths; mark unapproved language.
- Review accessibility, localization, privacy and claim accuracy; request approval before distribution.
Outputs: Release messaging pack; documentation checklist; claim ledger; rollout status.
Hard gate: Do not communicate general availability for incomplete rollout or unverified capability.
Workflow handoff: Prepare accurate rollout communications; no send without approval.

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
Workflow handoff: Review customer task success, cost and harm guardrails.
