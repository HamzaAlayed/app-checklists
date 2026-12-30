# Cost and resource use checklist

Use for hosted services, metered APIs, background work and resource-heavy web experiences. Compare equivalent outcomes at the same quality, access and reliability levels.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use approved redacted billing exports, local fixtures and existing aggregate metrics. Never buy capacity, change a live limit, remove a resource or disable a backup. Present proposed changes and uncertainties to the owner.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 5: Build a baseline

START: before making cost or environmental claims.

GOAL: state what is measured and which workloads are included.

- [ ] 1.1 **Scope.** Prepare a cost audit with the billing period, currency, environment, region and owner of each material service. DONE WHEN it includes compute, storage, transfer, paid APIs, observability, CI, backups and known exclusions.
- [ ] 1.2 **Billing basis.** Separate actual invoices, adjusted views, discounts, credits and estimates. DONE WHEN totals reconcile to an approved statement within an explained tolerance and missing data is explicit.
- [ ] 1.3 **Priorities.** Classify each later check and rank exposure by likely impact and confidence. DONE WHEN every ID is covered and each proposed change has an owner and retest.

## Task 2 of 5: Attribute usage

START: when cost or consumption can be measured.

GOAL: explain what changes the bill as demand varies.

- [ ] 2.1 **Allocation.** Map charges to products, environments and owners. Record how shared resources are divided. DONE WHEN assigned, shared and unknown amounts sum to the scoped total without double counting.
- [ ] 2.2 **Unit economics.** Choose an outcome such as a delivered order or successful export. Define numerator and denominator. DONE WHEN the calculation uses matching periods, includes failed attempts in cost and handles zero completions explicitly.
- [ ] 2.3 **Cost drivers.** Separate fixed commitments from requests, duration, storage, transfer, minimums and tiers. DONE WHEN a worked example matches each significant provider unit and distinguishes marginal from average cost.
- [ ] 2.4 **Scenarios.** Model a quiet period, expected demand, peak usage and a failed dependency with retries. DONE WHEN assumptions, plausible range and first limiting resource are documented for every scenario.

## Task 3 of 5: Control exposure

START: where usage can increase spend.

GOAL: limit avoidable work and detect unexpected costs early.

- [ ] 3.1 **Budget and warning.** Identify thresholds, refresh delay, recipients and any automated actions separately. DONE WHEN the audit labels each control as a notification or an enforced limit, states its refresh delay, and a test notification reaches the right destination.
- [ ] 3.2 **Enforced limits.** Place quotas and concurrency limits before high-cost work. Reserve enough capacity for critical paths. DONE WHEN a small concurrent test cannot exceed the simulated cap and unrelated critical operations still work.
- [ ] 3.3 **Anomalies.** Compare recent use to a seasonal baseline and planned launches. DONE WHEN a synthetic spike is attributed to a service and owner with a response path and a recovery signal.
- [ ] 3.4 **Retry cost.** Bound retries, fan-out and elapsed time across workers and providers. DONE WHEN a simulated failure stops within the stated attempts, duration and cost envelope.

## Task 4 of 5: Avoid unused work

START: when a measured workload has room for improvement.

GOAL: reduce waste without weakening safety, accessibility or availability.

- [ ] 4.1 **Idle resources.** Identify unused environments, unassigned storage, abandoned jobs and duplicate services. DONE WHEN each candidate has usage evidence, dependencies, retention constraints and an owner decision before removal.
- [ ] 4.2 **Capacity.** Compare utilisation across normal and peak demand with agreed service targets. DONE WHEN an isolated rehearsal demonstrates safe headroom, startup time and fallback under proposed settings.
- [ ] 4.3 **Storage lifecycle.** Identify growth, minimum retention, retrieval cost and recovery needs by data class. DONE WHEN the proposed lifecycle preserves holds and recovery targets and accounts for retrieval and transition charges.
- [ ] 4.4 **Transfer and client work.** Trace repeated downloads, unnecessary media, background polling and cross-region transfers. DONE WHEN comparable journeys show lower bytes or work while preserving visible quality and supported access.
- [ ] 4.5 **Scheduled work.** Inspect overlapping jobs, unused reports and recomputation of unchanged results. DONE WHEN a repeat run skips redundant work without missing corrections, late records or required monitoring.
- [ ] 4.6 **Commitments and discounts.** List each term commitment, reserved capacity, prepaid credit and promotional rate with its end date. Measure how much of each is used and how much steady usage it covers. DONE WHEN each has an owner and recorded utilisation and coverage figures, unused or expiring amounts are flagged, and the owner's decision to renew, resize or let it lapse is recorded before the end date.
- [ ] 4.7 **Licences and seats.** List paid third-party tools with plan, seat count, renewal date and owner. Compare assigned seats with recent sign-ins or usage. DONE WHEN inactive seats, overlapping tools and plans above actual use are listed with evidence, and the owner's decision for each is recorded before its renewal date.
- [ ] 4.8 **Telemetry volume.** Measure log, metric and trace volume by source, with the retention period and cost of each. Look for debug-level logging left on, metric labels with unbounded values and unsampled high-volume traces. DONE WHEN the largest sources have an owner, a stated purpose and a retention period, and a test setup shows that each proposed reduction keeps the alerts and investigations that depend on the data.

## Task 5 of 5: Verify results

START: after a proposed improvement and before reporting savings.

GOAL: show comparable evidence and explain uncertainty.

- [ ] 5.1 **Comparison.** Use the same workload, pricing basis, data volume and output quality for both runs. DONE WHEN the report separates usage effects, price changes, forecast savings and observed spend.
- [ ] 5.2 **Environmental estimates.** If reporting emissions, document the system boundary, functional unit, energy data, carbon intensity, embodied impact and estimation method. DONE WHEN each reported figure has a reproducible method, period, limitations and data sources. Label proxy-only metrics as such.
- [ ] 5.3 **Regression review.** Set a review date and compare cost per successful outcome with service quality and error rate. DONE WHEN the audit names the reviewer, budget, safety constraints and action if performance deteriorates.
- [ ] 5.4 **Hosting energy claims.** If the project makes or relies on a low-carbon hosting claim, collect the provider's published evidence for each region in use. DONE WHEN each claim names the region, the reporting period, the provider document it comes from and whether the figure describes the local grid or purchased certificates, and a claim without such evidence is removed or labelled unverified.
- [ ] 5.5 **Data saving and batch timing.** Where a browser signals a reduced-data preference, serve lighter media and skip optional downloads. Record the owner's decision on moving batch work with no user-facing deadline to hours when grid carbon intensity is lower. DONE WHEN a request carrying `Save-Data: on` transfers fewer bytes on a media-heavy page with every task still possible, and each batch job is listed with its deadline and either a tested lower-carbon schedule or a reason to stay.
