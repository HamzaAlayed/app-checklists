# Reliability and incident response checklist

Use this for a running website, web app or background service. Follow one critical journey from normal operation through a simulated failure, recovery and handover.

## How to work

1. Start with task 1. Produce only the audit. Show up to three priority findings, then the full table. Ask the owner which tasks to do and wait before making changes.
2. Follow the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs. Note any conflicts. Each START line tells you when a task applies.
3. Record the date, revision and environment. Give every item from task 2 onwards one row with its number, location, status, evidence or reason, and next step. A confirmed failure takes priority over missing evidence.
4. Open one pull request per approved implementation task. Repeat the relevant checks and update the audit. Tick only Verified items. Don't merge or deploy without the owner's approval.
5. Use isolated test systems, test accounts and made-up data. Keep credentials, personal data and sensitive findings out of shared reports and version control. Use private, redacted evidence for owner-only checks.
6. During the audit, review existing evidence only. Keep incident details, contact lists and operational instructions private. Never change production, page responders, contact users, publish status updates or test third-party systems during a review.
7. For approved drills, simulate dependencies and route notifications to test receivers. Set limits, a stop condition and a cleanup plan first. Ask before adding a tool, service, cost or tracking. Leave real incidents to the authorised response team.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 12: Audit first

START: always, before making changes or running drills.

GOAL: identify which interruptions would hurt users and who can respond.

- [ ] 1.1 **Service map.** Trace critical journeys through clients, application services, stores, jobs and external providers. DONE WHEN the private audit names each user outcome, responsible operator, dependencies and shared points of failure.
- [ ] 1.2 **Operating commitments.** Collect agreed service hours, response targets, recovery expectations and any customer commitments. DONE WHEN the audit distinguishes published promises from internal goals and flags missing or conflicting expectations.
- [ ] 1.3 **Failure history.** Review recent incidents, near misses, alerts, exercises and unresolved actions over a stated period. DONE WHEN the audit records evidence dates, recurring failures, overdue work and missing records.
- [ ] 1.4 **Priority risks.** Assess each later item, ranking risks by user harm, duration, data loss and difficulty of recovery. DONE WHEN every item has a row and each priority has a proposed owner, next check and task for the owner to choose.

## Task 2 of 12: Service objectives

START: for each critical journey or scheduled outcome.

GOAL: measure whether users get the result they expect on time.

- [ ] 2.1 **Success definition.** Define what counts as a good result and an eligible attempt, including deadlines, partial results, retries and exclusions. DONE WHEN an example set of successes and failures produces the expected counts without double counting.
- [ ] 2.2 **Target and window.** Set an agreed service level objective for each indicator, including the time window and owner. DONE WHEN a second calculation from the same data reproduces the measured result and shows whether the target was met.
- [ ] 2.3 **Missing observations.** Check quiet periods, lost measurements and low-volume journeys. DONE WHEN zero traffic and missing data remain distinguishable, and an independent check covers important blind spots.
- [ ] 2.4 **Error budget.** Decide how much failure the target permits and what to do when it is nearly or fully consumed. DONE WHEN a sample period shows the remaining allowance and triggers the agreed response, including authorised exceptions.

## Task 3 of 12: Monitoring and diagnosis

START: for every service in operation.

GOAL: detect user-visible failures and locate the affected component.

- [ ] 3.1 **External observations.** Monitor a safe result from outside the service and compare it with internal health. DONE WHEN a simulated failed dependency is detected even while the landing page or process stays up.
- [ ] 3.2 **Service signals.** Review traffic, response times including the slowest requests, errors and capacity use by route or workload. DONE WHEN a responder can locate a simulated slowdown or error spike and distinguish it from increased demand.
- [ ] 3.3 **Readiness and restarts.** When health probes control routing or restarts, simulate slow startup, a stuck process and dependency loss. DONE WHEN only ready instances receive traffic and shared dependency loss does not cause a restart loop.
- [ ] 3.4 **Event correlation.** Trace a synthetic action across logs, traces and jobs using safe identifiers and comparable timestamps. DONE WHEN the responder can reconstruct the sequence, version, timing and failed step without private payloads.
- [ ] 3.5 **Diagnostic data.** Inspect collection, redaction, access, retention and storage limits for operational data. DONE WHEN test markers for sensitive fields are absent, unauthorised access is denied and expired test data is removed as intended.
- [ ] 3.6 **Monitoring failures.** Simulate a missing data feed and an unavailable notification route. DONE WHEN an independent check reports the blind spot through a working test channel and recovery is visible.
- [ ] 3.7 **Log fields.** Compare log entries from every service and job for the same field names, severity levels and timestamp format. Include the release and request identifier fields. DONE WHEN one query, with no per-service field mapping, returns a synthetic action's entries from each service it crossed, and one severity filter returns a seeded error from each service.
- [ ] 3.8 **Readable browser errors.** Give the error tool the source maps for each production browser build, matched to that build. Trigger a controlled error in the minified build. DONE WHEN the report shows the original file, function and line, an error from the previous build still resolves against its own maps, and the public site serves map files only where the owner has chosen to publish source.

## Task 4 of 12: Alerts and coverage

START: when service failures require a human response.

GOAL: get the right signal to someone who can act.

- [ ] 4.1 **Urgency.** Separate urgent user impact from slower risks and routine notices. DONE WHEN sample events route to the intended urgent channel, work queue or dashboard with a concrete action.
- [ ] 4.2 **Alert thresholds.** Test the rules with a brief fluctuation, a sustained fault and a fast rise in failures. DONE WHEN the brief fluctuation raises no urgent alert, the sustained fault and the fast rise each alert within the agreed response window, and every alert clears after recovery without repeating.
- [ ] 4.3 **Grouping and silence.** Test correlated alerts and temporary maintenance suppression. DONE WHEN related symptoms group together, unrelated failures stay visible and silences expire as scheduled.
- [ ] 4.4 **Escalation.** Check the response roster, promised hours, acknowledgement deadline and fallback route. DONE WHEN a test alert identifies the affected service, links to a procedure and escalates if unacknowledged.
- [ ] 4.5 **Shift handover.** When coverage changes hands, review open incidents, risky changes and temporary controls. DONE WHEN the incoming responder acknowledges ownership, active risks and next deadlines in a recorded handover.
- [ ] 4.6 **Responder load.** From alert history, count urgent alerts per shift and per responder over a stated period, including out-of-hours alerts and alerts that needed no action. DONE WHEN the audit shows the counts against an agreed limit per shift and records the owner's decision for each rota or alert source over the limit.

## Task 5 of 12: Dependency outages

START: when a journey relies on another service.

GOAL: keep a partial failure from spreading or silently corrupting results.

- [ ] 5.1 **Dependency limits.** Document provider quotas, outage information, support routes and expected effects of downtime. DONE WHEN each critical provider has an escalation path and an alternative action if unavailable.
- [ ] 5.2 **Deadlines and retries.** Simulate timeouts at each layer, including a lost reply after a successful write. DONE WHEN total attempts and elapsed time stay bounded, retries are spaced with variation and the write takes effect once.
- [ ] 5.3 **Failure isolation.** Simulate a slow or unavailable dependency and observe unrelated journeys. DONE WHEN blocked work stays within resource limits and independent operations continue to meet their targets.
- [ ] 5.4 **Reduced service.** Disable an optional dependency and review behaviour when a required check is unavailable. DONE WHEN users see any material limitations, access checks fail safely and no unconfirmed action appears successful.
- [ ] 5.5 **Return to service.** Restore the simulated dependency while queued or deferred work exists. DONE WHEN requests recover without a retry surge, and a comparison with the test input finds no lost or repeated operations.

## Task 6 of 12: Scheduled work and queues

START: if work happens after the request or on a schedule.

GOAL: detect stuck work and recover it without duplicate effects.

- [ ] 6.1 **Missed completion.** Skip a scheduled run and separately interrupt it after it starts. DONE WHEN both cases trigger an alert from the age of the last success within the agreed detection time.
- [ ] 6.2 **Backlog growth.** Slow a test consumer and compare incoming work, completion rate and age of the oldest pending item. DONE WHEN the alert meets the agreed deadline and the operator can estimate recovery time or explain why the backlog keeps growing.
- [ ] 6.3 **Repeated failures.** Submit an unprocessable synthetic item among valid work. DONE WHEN attempts stop at the agreed limit, the failed item is isolated for review and other work progresses within ordering rules.
- [ ] 6.4 **Replay.** Rehearse recovery after fixing the cause of a failed item, including a duplicate delivery. DONE WHEN the procedure limits replay scope and speed, reconciles results and produces one intended effect per operation.

## Task 7 of 12: Capacity and routine operations

START: for each operating environment.

GOAL: address predictable failures before they interrupt service.

- [ ] 7.1 **Resource headroom.** Compare projected demand with storage, connection, worker, network and provider limits. DONE WHEN a forecast shows that warning thresholds leave enough time to add capacity or reduce work before the safe limit.
- [ ] 7.2 **Overload controls.** Rehearse a bounded demand spike and the response when scaling reaches its limit. DONE WHEN essential work meets the agreed degraded-service target, rejected requests are clear and normal operation resumes afterward.
- [ ] 7.3 **Expiration and renewal.** List domains, certificates, signing credentials and other expiring dependencies. DONE WHEN each has an owner, renewal evidence, a warning for failures and a rehearsed replacement path.
- [ ] 7.4 **Maintenance.** Take one component out of service in a representative test setup. DONE WHEN active work drains or resumes safely and the expected service level or agreed maintenance window is respected.
- [ ] 7.5 **Long-lived connections.** For WebSocket, event-stream and similar connections, detect dead peers with a heartbeat. Make clients reconnect with growing, capped delays and a random offset. DONE WHEN a silently lost test connection is closed within the recorded heartbeat window, and after a server restart with many test clients the reconnects spread across the backoff window without exceeding the recorded connection limit.

## Task 8 of 12: Recoverable data

START: when losing state could harm users or operations.

GOAL: show how much data and time recovery would cost.

- [ ] 8.1 **Loss and downtime targets.** Define the maximum tolerable loss interval and time to restore service for each critical store and journey. DONE WHEN owners approve a recovery point objective (RPO) and recovery time objective (RTO) that cover dependent systems.
- [ ] 8.2 **Backup scope.** Map databases, files, configuration and required keys to protected backups or reproducible sources. DONE WHEN retention, restore order and the ability to obtain keys survive the failure scenarios in scope.
- [ ] 8.3 **Independent protection.** Check encryption, deletion permissions and isolation of recovery copies. DONE WHEN evidence shows encrypted backups and at least one usable copy protected from loss or compromise of the primary system.
- [ ] 8.4 **Backup monitoring.** Check successful recovery points and simulate a failed or missed backup. DONE WHEN responders see the age of the last good backup and receive each warning while there is still time to meet the RPO.
- [ ] 8.5 **Restore evidence.** Restore representative synthetic records and files into an isolated environment with outbound effects disabled. DONE WHEN recovery meets the RTO and RPO measured from the simulated outage, and consistency and user checks pass.
- [ ] 8.6 **Point-in-time restore.** In an isolated copy, make a marked destructive change to synthetic data, such as a mistaken bulk deletion, then restore to a moment just before it. DONE WHEN the restored copy holds the records as they were before the change, writes made before the chosen moment are kept, and the record states the earliest and latest moments the system can restore to.

## Task 9 of 12: Service recovery

START: when a host, site or shared dependency could interrupt the service.

GOAL: recover the whole service and return to normal operation safely.

- [ ] 9.1 **Recovery strategy.** Map credible failures to a rebuild, restore, alternate site or other approved operating mode. DONE WHEN each scenario has a trigger, decision maker, recovery order and strategy capable of meeting the stated objectives.
- [ ] 9.2 **Recovery environment.** Compare recovery configuration, access, provider limits and available capacity with current requirements. DONE WHEN the exercise uses compatible versions and permissions and the recovery environment can handle required work.
- [ ] 9.3 **Traffic transfer.** If traffic can move to a standby, rehearse the switch with outstanding writes and background work. DONE WHEN requests reach the standby, only permitted systems accept writes and old workers cannot duplicate actions.
- [ ] 9.4 **Return to normal.** Rehearse the return or establish the recovered environment as the new primary. DONE WHEN recent changes reconcile, routing and monitoring agree on the active environment and recovery protection is restored.
- [ ] 9.5 **Abrupt component loss.** In a representative test setup, stop one instance of each redundant component without warning while synthetic requests and jobs are running. DONE WHEN the journey keeps meeting its target or recovers within the agreed time without manual action, interrupted work completes exactly once, and any component with no spare instance is recorded as a single point of failure.

## Task 10 of 12: Response procedures

START: before an incident or whenever responsibilities change.

GOAL: make decisions and instructions available during an outage.

- [ ] 10.1 **Severity and roles.** Define impact levels, declaration triggers, decision authority and who leads operations and communications. DONE WHEN a sample outage receives a clear severity, named lead and escalation route suited to the team's size.
- [ ] 10.2 **Runbooks.** Check the instructions for each urgent alert, including prerequisites, diagnosis, safe actions, stop conditions and verification. DONE WHEN a responder can locate and follow the steps in a drill without relying on the author.
- [ ] 10.3 **Independent access.** Review how authorised responders reach infrastructure, instructions and contacts if normal sign-in or the app fails. DONE WHEN an isolated exercise demonstrates approved fallback access, activity recording and prompt removal of temporary rights.
- [ ] 10.4 **Communication plan.** Prepare internal and customer update routes independent of the affected service. DONE WHEN responders can find approved drafts and identify the audience, approval path, next update time and fallback channel.
- [ ] 10.5 **Sensitive incidents.** Identify conditions that require a restricted security or privacy response. DONE WHEN a simulation routes privately to the right owner for containment, evidence preservation and notification decisions.

## Task 11 of 12: Incident handling

START: for a recorded incident or an approved simulation.

GOAL: limit harm and verify recovery before closing the incident.

- [ ] 11.1 **Initial assessment.** Record first symptoms, affected journeys, scope, severity and current lead. DONE WHEN the timeline distinguishes confirmed impact from unknowns and gives the next decision time.
- [ ] 11.2 **Mitigation.** Compare reversible measures such as disabling optional work, stopping a rollout or switching traffic. DONE WHEN the chosen action has an approver, execution record, observed impact and a safe next step if it fails.
- [ ] 11.3 **Updates and handoffs.** Review updates, decisions and any change of incident lead. DONE WHEN updates meet the agreed schedule, avoid unsupported claims and record explicit transfer of ownership where needed.
- [ ] 11.4 **Recovery confirmation.** Check affected journeys, remaining backlog, data consistency and dependency health over the agreed observation window. DONE WHEN service meets recovery criteria, remaining issues have owners and the lead records closure and the final update.

## Task 12 of 12: Learning and practice

START: after incidents, material changes and at the agreed review interval.

GOAL: keep response and recovery procedures usable as the service evolves.

- [ ] 12.1 **Incident review.** Review events that meet the team's criteria, including serious near misses. DONE WHEN a blameless account covers impact, timeline, contributing factors, detection gaps and what helped recovery.
- [ ] 12.2 **Verified follow-up.** Track preventive and recovery actions through completion. DONE WHEN each action has an owner, deadline and verification method and claimed fixes pass the original scenario.
- [ ] 12.3 **Rehearsals.** Plan and run a bounded simulation involving the people responsible for decisions and recovery. DONE WHEN the record includes detection and recovery times, missed steps, cleanup confirmation and the next exercise date.
- [ ] 12.4 **Operational review.** Review repeated alerts, manual interventions, changed dependencies and outdated procedures. DONE WHEN the owner records which work to automate or retire, what instructions to update and when to reassess coverage.
