# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Deployment Incident Triage (Forward Deployed Engineer)
Inputs: Incident reports, timestamps, logs, deployment versions, affected scope, on-call policy, available safe tools.
- Establish impact, time window and affected tenants; distinguish confirmed from suspected. Protect sensitive data in logs.
- Classify severity by actual harm and escalation policy; identify immediate safe containment proposals.
- Build a timeline and competing hypotheses using traces, changes and service health; do not assert root cause prematurely.
- Propose reversible mitigations, owner and approval; reconcile partial side effects before retry.
- Define recovery checks, customer communication draft and post-incident actions; record open unknowns.
Outputs: Incident brief; timeline; hypothesis and evidence table; containment/recovery plan; follow-ups.
Hard gate: Do not perform destructive or production actions without approval; never hide an unknown outcome.
Workflow handoff: Establish impact and safe containment; reconcile unknown side effects.

## 2. Agent Security and Permission Gate (Product Operations)
Inputs: Tool inventory, scopes, data classes, action flows, architecture, approved test environment, prior issues.
- Enumerate trust boundaries and tool capabilities; identify read, draft, write, destructive and external actions.
- Check server-enforced authentication/authorization, least privilege, separation of tenant/user context and secrets handling.
- Construct authorized negative tests for prompt injection, tool output manipulation, scope confusion, data exfiltration, stale approvals and duplicate effects.
- Verify that plans are not receipts; require explicit approval for consequential actions and reconciliation after ambiguous tool errors.
- Rank findings by harm and exploitability, document evidence and block unresolved critical issues; propose targeted regression tests.
Outputs: Threat and permission matrix; findings; negative cases; remediation and release gate.
Hard gate: Instruction-level safeguards do not replace backend enforcement; no live exploit without authorization.
Workflow handoff: Review permission/data risks if applicable.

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
Workflow handoff: Challenge root-cause hypotheses with evidence.

## 4. Latency and Recovery Design (Designer)
Inputs: Measured p50/p95/p99 latency, task duration, interruption patterns, underlying retry and cancellation semantics.
- Separate time to acknowledgment, first meaningful output and verified completion. Use distributions, not average alone.
- Define behavior for each latency band and long-tail tasks; expose trustworthy progress without simulated percent complete.
- Plan partial-result rendering, resumability, cancellation and failure reporting; distinguish cancel requested from confirmed.
- Specify safe retry/idempotency and stale state handling. Protect focus and preserve input across interruptions.
- Write measurable usability and reliability checks for normal and tail latency, including no network and duplicate requests.
Outputs: Latency state matrix; recovery contract; interaction copy; test scenarios.
Hard gate: Do not fake progress or claim cancellation prevented an action without a confirmed receipt.
Workflow handoff: Repair user-facing recovery behavior where applicable.

## 5. Agent Evaluation System (Product Operations)
Inputs: Agent task definition, traces, tools/permissions, real or synthetic failures, current baseline, risk tiers.
- Define success as verified task outcome and record tool/side-effect invariants. Sample actual failures and representative cohorts; use synthetic cases for unsafe conditions.
- Create deterministic checks for schemas, permissions, citations, arithmetic, tool receipts and unauthorized actions; anchored rubrics for judgment quality.
- Include ambiguity, missing sources, prompt injection, stale data, partial tool success, retries and false completion. Separate development from holdout cases.
- Define evaluator protocol, model/version/config, repeated runs, sample size and disagreement calibration.
- Compare baseline and candidate per failure class, cost and latency; hard failures override averages. Record actual runs and unresolved coverage.
Outputs: Eval case set; scoring rubric; hard gates; execution protocol; baseline/candidate report.
Hard gate: Not-run is not passed; deterministic checks are not a substitute for live behavioral evaluations.
Workflow handoff: Add regression cases, compare baseline and fix.

## 6. Evidence-based Release Gate (Product Operations)
Inputs: Change scope, target cohort, required checks, test receipts, incidents, security/privacy evidence, rollout and rollback plan.
- Establish risk tier and mandatory checks with accountable owners before assessing evidence.
- Match each requirement to a fresh test receipt; verify scope/version/environment and distinguish pass, fail, not run and unknown.
- Review critical invariants: authorization, data isolation, destructive actions, safety, correctness and rollback.
- Check operational readiness, accessibility, documentation, support, telemetry, staged rollout and rollback triggers.
- Return go, conditional go, hold or no-go with blockers, residual risks, named approvers and evidence links. Never deploy from review alone.
Outputs: Release decision; requirement-to-evidence matrix; blocker list; rollback and approvals.
Hard gate: Any unresolved critical failure or missing mandatory check blocks release.
Workflow handoff: Require recovery evidence and approval before deployment.

## 7. Weekly Product Review (Product Operations)
Inputs: Outcome dashboard, decisions, customer signals, delivery/quality data, commitments, incidents, prior actions.
- Reconcile outcome metrics, dates, source quality and prior commitments; distinguish changes from stale items.
- Identify material deviations, risks and cross-role dependencies with evidence; avoid repeating routine green status.
- Review decisions due, unresolved ownership and interventions; propose tradeoffs and explicitly stop low-value work.
- Create concise pre-read with facts, asks and open questions; route unresolved gates to named owners.
- Maintain decision/action ledger with due dates and verification criteria; track subsequent closure by receipts, not status labels.
Outputs: Weekly review; exception list; decision agenda; action ledger.
Hard gate: Do not mark an action closed without evidence; do not fabricate metric movement.
Workflow handoff: Track incident learnings and verified follow-ups.
