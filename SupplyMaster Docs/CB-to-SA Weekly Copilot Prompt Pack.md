# CB to Shopify Admin Weekly Copilot Prompt Pack

Use these prompts verbatim (or with light edits) each week to run the SupplyMaster automation reliably.

## Prompt 1: Monday Sync Health Review
Objective:
Generate a weekly sync-health report and prioritized risk list for Cutter & Buck automation.

Prompt:
Using Project-Overview-SupplyMaster-CutterBuck.md, CB-to-SA Automation Master Spec (SupplyMaster).md, and Sync History, Errors & Troubleshooting.md, produce:
1) a sync-health summary,
2) top risks by severity,
3) likely root causes,
4) immediate corrective actions,
5) what to monitor next 7 days.
Constraints: preserve curated SKU strategy and hidden-before-approval policy.
Output format: table with Severity, Symptom, Root Cause, Action, Owner, Deadline.
Acceptance criteria: includes at least one proactive prevention action per high risk.

## Prompt 2: Mapping Drift Detection
Objective:
Detect mapping drift that could break pricing, SKU routing, or merchandising quality.

Prompt:
Compare current operating behavior to the canonical mappings in CB-to-SA Automation Master Spec (SupplyMaster).md. Highlight any drift in Title prefix, Variant Price formula, Compare At Price mapping, SKU handling, tags/product type/category mapping, and weight fallback logic.
Constraints: SKU must remain unmodified.
Output format: checklist with PASS/FAIL and exact remediation steps.
Acceptance criteria: each FAIL includes a one-step verification test.

## Prompt 3: Pricing Integrity Audit
Objective:
Validate that live retail prices still follow approved cost-based pricing logic.

Prompt:
Create a pricing integrity audit method for Cutter & Buck products imported via SupplyMaster, using the current tiered cost formula. Include how to detect outliers, MSRP inversion, and unexpected margin compression.
Output format: procedure + exception table template.
Acceptance criteria: includes thresholds, escalation rules, and rollback guidance.

## Prompt 4: Catalog Quality QA
Objective:
Generate a QA checklist for newly imported or updated products.

Prompt:
Build a product QA checklist for Cutter & Buck imports focused on title quality, descriptions, variant structure, image quality, category/tags/product type completeness, and inventory location correctness.
Output format: copy-paste checklist for weekly ops use.
Acceptance criteria: identifies hard fail conditions that block publishing.

## Prompt 5: Order Flow Reliability
Objective:
Verify PromoStandards order-flow safety before or after switching to automatic fulfillment.

Prompt:
Using Syncing Orders with PromoStandards (ACC, SanMar, Cutter & Buck).md and the master spec, generate a reliability checklist for order mode transitions (Manual -> Automatic), including credential checks, shipping defaults, blind ship, failed-order handling, and rollback steps.
Output format: runbook with pre-check, cutover, post-check, rollback.
Acceptance criteria: no ambiguous steps; each step has expected outcome.

## Prompt 6: Weekly Exception Register
Objective:
Track operational exceptions and ensure closure.

Prompt:
Create this week's Cutter & Buck exception register template with fields for Issue ID, Severity, Trigger, Impact, Immediate Containment, Permanent Fix, Verification, Owner, Due Date, Status.
Then provide examples for common failures: wrong price, missing tags, stale inventory, failed PO submission, bad image quality.

## Prompt 7: Filter Scope Governance
Objective:
Control curated catalog growth without accidental over-import.

Prompt:
Design a filter governance process for SupplyMaster so new SKUs are added intentionally, validated in pilot, and then promoted. Include required approvals, test-window checks, and rules for reverting to previous filter snapshots.
Output format: SOP with decision gates.
Acceptance criteria: includes explicit stop conditions.

## Prompt 8: Executive Weekly Summary
Objective:
Produce a concise business-ready summary of automation performance.

Prompt:
Generate an executive weekly summary for the Cutter & Buck automation program including what worked, what broke, risk exposure, corrective actions completed, and next week's priorities.
Output format: 1-page summary with bullet points and a short KPI section.
Acceptance criteria: can be read by non-technical leadership.

## Prompt 9: Incident Response (Sev 1)
Objective:
Respond quickly to critical production faults.

Prompt:
We have a Sev 1 incident affecting Cutter & Buck automation. Build a 60-minute response plan with containment first, then diagnosis, then corrective action, then validation and communication update.
Include branches for wrong live pricing, bad SKU routing, and widespread inventory mismatch.
Output format: minute-by-minute action timeline.
Acceptance criteria: includes immediate safe-mode settings in SupplyMaster.

## Prompt 10: Continuous Improvement Backlog
Objective:
Keep automation improving without destabilizing production.

Prompt:
Generate a prioritized improvement backlog for the next 30 days for Cutter & Buck automation in SupplyMaster. Separate quick wins from higher-risk changes. Include estimated impact, effort, dependency, and recommended sequence.
Constraints: no change should weaken SKU integrity or pricing controls.
Output format: prioritized table.
Acceptance criteria: first 3 backlog items are executable this week.

## Operating Notes
- Use these prompts against current workspace docs each week.
- Require explicit pass/fail language in every generated checklist.
- Any change to pricing, filter scope, order mode, or auto-create behavior must include rollback instructions.
