# Bundled stage procedures
Run these in order, or stop at a blocked gate. Optional stages explicitly marked as such may be recorded not applicable only with a reason and reviewer.

## 1. Technical Discovery (Forward Deployed Engineer)
Inputs: Business workflow, systems and versions, API access, sample data, security constraints, technical stakeholders.
- Map current workflow and actual operational pain; identify source of truth and handoff boundaries.
- Inventory systems, auth, data classifications, integration options and known version constraints; check primary docs.
- List assumptions and feasibility spikes for unknown APIs, volume, permissions, latency and quality.
- Define realistic sandbox tests and fallback alternatives; quantify effort ranges and uncertainty without promising dates.
- Deliver decision brief with dependencies, risks, owners and what customer approval/evidence is needed.
Outputs: Technical discovery record; feasibility matrix; spike plan; scope risks.
Hard gate: Do not infer an integration is supported from marketing material alone.
Workflow handoff: Verify feasibility; explicitly mark unconfirmed capabilities.

## 2. Customer Deployment Blueprint (Forward Deployed Engineer)
Inputs: Customer use case, systems, data classes, contract scope, constraints, owners, success metrics.
- Confirm customer problem, agreed scope, non-goals and accountable business and technical owners.
- Map data flows, integration boundaries, identity, authorization, residency, retention and failure paths.
- Design staged environment rollout with synthetic data first, realistic volume, acceptance tests and explicit approvals.
- Specify observability, incident response, rollback, migration, training and operational handoff.
- Set time-to-first-value, successful outcome and adoption measures with customer-approved criteria; flag dependencies and blockers.
Outputs: Deployment plan; integration map; acceptance matrix; rollback and value plan.
Hard gate: No production credentials, migrations or customer commitments without authorization; plan is not deployment.
Workflow handoff: Agree architecture, staged rollout and accountable owners.

## 3. Integration Contract (Forward Deployed Engineer)
Inputs: API docs/schema, auth model, volume, SLO, data ownership, error semantics, sandbox access.
- Identify read/write endpoints, authoritative entities, scopes and tenant boundaries; verify documented capabilities.
- Define mapping, validation, version compatibility and handling of missing, duplicated or out-of-order events.
- Specify timeouts, retries with backoff, idempotency, rate-limit handling, reconciliation and dead-letter workflow.
- Define secret management, least privilege, PII handling, audit events and revocation tests.
- Build contract tests for happy path, permission errors, schema drift, replay, partial failure and service outage; document unresolved dependencies.
Outputs: Integration contract; mapping; failure policy; security and test matrix.
Hard gate: Never invent an endpoint, scope or guarantee; verify with documentation or mark unknown.
Workflow handoff: Approve data and failure contracts.

## 4. Tenant and Data Security Review (Forward Deployed Engineer)
Inputs: Architecture, data classification, identities, access model, environments, threat scenarios, evidence of controls.
- Draw trust boundaries and tenant data flows across ingestion, storage, retrieval, model calls, tools, logs and exports.
- Identify authentication, object-level authorization, least privilege, encryption, key lifecycle and retention gaps.
- Test cross-tenant access, prompt injection, confused deputy, exfiltration, unsafe write and log leakage using authorized synthetic data.
- Separate proven controls, claimed controls and missing tests. Rank issues by exploitability and impact.
- Specify remediation, owner, verification and residual risk; stop launch for unresolved critical exposure.
Outputs: Threat model; findings; mitigation and regression tests; residual-risk decision.
Hard gate: Do not run intrusive tests against systems without permission; critical isolation failures block release.
Workflow handoff: Block unresolved isolation and data issues.

## 5. Customer Acceptance Evals (Forward Deployed Engineer)
Inputs: Customer agreed workflows, acceptance criteria, risk tiers, realistic synthetic/test fixtures, environment constraints.
- Translate customer-defined value and contractual acceptance into observable cases; separate business and technical acceptance.
- Construct cases by customer configuration, permissions, volumes, language, edge conditions and negative actions.
- Define deterministic invariants, graded criteria, expected outputs, evidence capture and test owners.
- Run only authorized tests; retain actual logs/receipts with identifiers minimized. Distinguish simulated, passed, failed and not run.
- Produce acceptance matrix and launch blockers; route exceptions for named customer and internal approval.
Outputs: Acceptance dataset; expected outcomes; test evidence; gap list and decision.
Hard gate: Unknown or not-run tests are not passes; critical unauthorized actions cannot be waived by averages.
Workflow handoff: Require customer-specific acceptance receipts.

## 6. Migration and Cutover (Forward Deployed Engineer)
Inputs: Source/target schema, tenant scope, volume, dependencies, maintenance window, backups, RPO/RTO, approvals.
- Inventory entities, references, transformations, data ownership and migration constraints.
- Specify preflight validation, backups and restoration rehearsal, dry-run reconciliation and expected counts/checksums.
- Design phased cutover, dual-write or read-only strategy where appropriate, idempotency, freeze and rollback criteria.
- Validate access boundaries, failure recovery, observability and customer communication; assign explicit decision owners.
- Define post-cutover reconciliation and monitoring; do not declare complete until acceptance evidence is recorded.
Outputs: Cutover runbook; preflight; reconciliation and rollback checklist; approval gates.
Hard gate: No actual migration or destructive action without authorization and verified backup/recovery.
Workflow handoff: Approve runbook if migration applies; otherwise document reason.

## 7. Evidence-based Release Gate (Product Operations)
Inputs: Change scope, target cohort, required checks, test receipts, incidents, security/privacy evidence, rollout and rollback plan.
- Establish risk tier and mandatory checks with accountable owners before assessing evidence.
- Match each requirement to a fresh test receipt; verify scope/version/environment and distinguish pass, fail, not run and unknown.
- Review critical invariants: authorization, data isolation, destructive actions, safety, correctness and rollback.
- Check operational readiness, accessibility, documentation, support, telemetry, staged rollout and rollback triggers.
- Return go, conditional go, hold or no-go with blockers, residual risks, named approvers and evidence links. Never deploy from review alone.
Outputs: Release decision; requirement-to-evidence matrix; blocker list; rollback and approvals.
Hard gate: Any unresolved critical failure or missing mandatory check blocks release.
Workflow handoff: Require named approvals and rollback.

## 8. Customer Value Proof (Forward Deployed Engineer)
Inputs: Success criteria, baseline, usage and verified outcome events, deployment dates, customer feedback, cost.
- Translate agreed customer value into observable measures with denominators, windows and baseline; clarify contract versus aspiration.
- Trace usage through actual completed jobs and validated outputs; deduplicate retries and identify missing data.
- Compare before/after or controlled cohorts; capture time, quality, human escalation, rework and cost.
- Identify adoption or reliability barriers and quantify uncertainty; validate interpretations with customer owners where possible.
- Draft a value review with confirmed outcomes, open gaps, next interventions and decision dates.
Outputs: Customer value scorecard; evidence ledger; adoption barriers; next outcome review.
Hard gate: Do not claim ROI, savings or causal impact without calculation and appropriate evidence.
Workflow handoff: Track agreed value after verified deployment.
