# Tests and releases checklist

Check whether tests catch costly mistakes and whether the team can release and recover safely. Apply the checks to a specific revision and release path.

## How to work

1. Start with task 1. Produce only the audit. Show up to three priority findings, then the full table. Ask the owner which tasks to do and wait before making changes.
2. Follow the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs. Note any conflicts. Each START line tells you when a task applies.
3. Record the date, revision and environment. Give every item from task 2 onwards one row with its number, location, status, evidence or reason, and next step. A confirmed failure takes priority over missing evidence.
4. Open one pull request per approved implementation task. Repeat the relevant checks and update the audit. Tick only Verified items. Don't merge or deploy without the owner's approval.
5. Use isolated test systems, test accounts and made-up data. Keep credentials, personal data and sensitive findings out of shared reports and version control. Use private, redacted evidence for owner-only checks.
6. Use the project's test tools. Ask before adding packages or services. Block live credentials and side effects. Use approved sandboxes or local substitutes for external services. Review existing owner evidence for production checks.
7. Never bypass a check or weaken a test to get a passing build. Show the relevant command, exit status, test counts and redacted results, including skipped cases, retries and failures.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 17: Audit first

START: always, before making changes.

GOAL: identify which failures matter most and which checks can detect them.

- [ ] 1.1 **Current workflow.** Trace the documented test, build, deployment and recovery steps using available run records. DONE WHEN the audit names commands, environments, timings, failures, retries and unknowns for the revision.
- [ ] 1.2 **Critical outcomes.** List the journeys and rules whose failure could harm users, expose data, lose work or charge the wrong amount. DONE WHEN each risk has an expected result, a description of the harm and test evidence or a named gap.
- [ ] 1.3 **Escaped defects.** Review recent user-visible defects and incidents over a stated period. DONE WHEN the audit identifies missed scenarios and possible detection points or records that history is unavailable.
- [ ] 1.4 **Audit and priorities.** Assess every later item and rank gaps by impact, likelihood and exposure. DONE WHEN each item has one row and the owner can see which risks each proposed task would reduce.

## Task 2 of 17: Repeatable test runs

START: for every project.

GOAL: make a clean run and its failures easy to reproduce.

- [ ] 2.1 **Documented command.** Follow setup instructions in a fresh isolated checkout, then run the documented test command. DONE WHEN the command finds the intended suites, runs the expected tests and returns the correct exit status on success and failure.
- [ ] 2.2 **Feedback time.** Time routine local and continuous integration (CI) runs and identify slower suites. DONE WHEN normal runs meet the team's budget and slower checks have a documented trigger and release gate where needed.
- [ ] 2.3 **Failure details.** Inspect a controlled failure for a representative test. DONE WHEN the output identifies the case, location, expected and actual behaviour, and a way to rerun it without exposing secrets.
- [ ] 2.4 **Comparable environments.** Compare supported runtimes, dependency locks, database versions, locale and test configuration locally and in CI. DONE WHEN the same revision reproduces the expected results and any intentional differences are documented and covered.

## Task 3 of 17: Critical behaviour

START: for each risk identified in task 1.

GOAL: prove the important outcomes and failure cases.

- [ ] 3.1 **Main path.** Run each critical journey from a clean start through the real application layers in scope. DONE WHEN the test verifies the user-visible result and any durable effect after a fresh read.
- [ ] 3.2 **Access boundaries.** Use synthetic accounts to check allowed and denied reads and changes across roles and tenants, including signed-out access. DONE WHEN authorised cases work and denied cases reveal no protected data and cause no change.
- [ ] 3.3 **Money.** Test price, discount, tax, rounding and currency boundaries plus repeated and out-of-order payment events. DONE WHEN totals match independently calculated examples and each accepted payment creates the intended benefit once.
- [ ] 3.4 **Dates and time.** Control the clock and time zone around relevant expiry, month-end, leap-day and daylight-saving boundaries. DONE WHEN each fixture produces the agreed instant, local display and number of scheduled actions.
- [ ] 3.5 **Provider failure.** Simulate slow, malformed and unavailable responses for critical external calls. DONE WHEN each run ends within its deadline, shows the expected state and avoids duplicate effects on retry.
- [ ] 3.6 **Languages.** Save and display representative names and text for supported scripts and writing directions. DONE WHEN values survive the round trip under the stated normalisation rules and display in the intended direction.
- [ ] 3.7 **Concurrent actions.** Submit competing changes to the same test record and repeat a timed-out request. DONE WHEN the final state respects the business rule, conflicts are reported and no accepted change silently disappears.

## Task 4 of 17: Test scope

START: for every suite.

GOAL: test each risk at a level that can reveal the bug.

- [ ] 4.1 **Small tests.** Exercise rules with focused input, boundary and invalid cases where they can run independently. DONE WHEN a wrong result is caught without starting unrelated services.
- [ ] 4.2 **Database integration.** Run representative queries, constraints, transactions and migrations against a disposable supported database engine. DONE WHEN invalid records are rejected, expected data persists and failed transactions leave the agreed state.
- [ ] 4.3 **End-to-end tests.** Run the journeys that depend on several components working together. DONE WHEN each full test names an integration risk and checks the result across the relevant boundaries.
- [ ] 4.4 **Gaps between layers.** Map unit, integration and full-path checks to the critical outcomes. DONE WHEN every critical outcome has evidence at a suitable level and critical integrations are checked against actual contracts or test environments.
- [ ] 4.5 **Service contracts.** For independently released components, compare requests, responses and events with supported consumer expectations. DONE WHEN compatible changes pass and an incompatible sample is detected before release.
- [ ] 4.6 **Exploratory testing.** For high-risk changes, investigate unfamiliar paths and recovery cases outside scripted tests. DONE WHEN a dated session identifies the build, scenarios, observations and actions for any findings.

## Task 5 of 17: Useful assertions

START: when writing or maintaining tests.

GOAL: make failures reflect real behaviour changes.

- [ ] 5.1 **Public behaviour.** Inspect assertions and selectors for reliance on internal names or call order. DONE WHEN each assertion reflects a documented output, side effect or required interaction.
- [ ] 5.2 **Failure demonstration.** For important new checks, run a known failing example or the pre-fix version in isolation. DONE WHEN the check fails for the intended reason and passes on the correct version.
- [ ] 5.3 **Observable result.** Inspect tests for meaningful assertions, including awaited asynchronous work. DONE WHEN each case checks its outcome before exit and unexpected errors fail the run.
- [ ] 5.4 **Isolation.** Repeat representative tests alone, in a changed order and in parallel where supported. DONE WHEN results agree and no test inherits another's mutable state, session or records.
- [ ] 5.5 **Test substitutes.** Review mocks and fakes against the behaviour they replace. DONE WHEN critical assumptions match a real contract or separate integration test and the behaviour under review still runs.
- [ ] 5.6 **Case names.** Review test names and parameter labels in a failure report. DONE WHEN a reader can identify the scenario and expected behaviour without reading the implementation.
- [ ] 5.7 **Coverage gaps.** Inspect changed paths, error branches and risk coverage, using coverage reports where available. DONE WHEN critical paths have meaningful assertions and each remaining coverage gap has an owner and a next step.

## Task 6 of 17: Intermittent failures

START: when a test sometimes passes and sometimes fails on comparable runs.

GOAL: separate product defects from unreliable tests and infrastructure.

- [ ] 6.1 **Failure history.** Review run history and repeat affected cases under recorded conditions. DONE WHEN each suspected case has initial and repeat outcomes, revision, environment and relevant timing or seed information.
- [ ] 6.2 **Underlying cause.** Investigate shared state, timers, race conditions, network calls, resources and ordering. DONE WHEN the cause is supported by evidence and the original failing conditions pass repeatedly after the fix.
- [ ] 6.3 **Visible retries.** Inspect retry settings and CI reporting. DONE WHEN first failures remain visible, retries are bounded and recurring failures trigger follow-up even after a passing retry.
- [ ] 6.4 **Quarantined tests.** Review any temporary exclusion with the owner and keep running affected cases separately. DONE WHEN each exclusion has approval, an owner, a deadline, visible results and equivalent protection for critical behaviour.

## Task 7 of 17: Browser behaviour

START: when the app has a web interface.

GOAL: check supported journeys as a user would experience them.

- [ ] 7.1 **Stable locators.** Prefer accessible roles, names and labels, or a deliberate test identifier for ambiguous controls. DONE WHEN each locator selects the intended element without relying on incidental styling or position.
- [ ] 7.2 **Wait conditions.** Wait for actual page state or completion signals with a timeout. DONE WHEN the test works at different response speeds and fails clearly when the expected state never arrives.
- [ ] 7.3 **Device coverage.** Run critical paths on the supported browser, device and viewport matrix. DONE WHEN the record shows a pass for every supported combination and identifies which checks ran on real hardware or emulators.
- [ ] 7.4 **Failure evidence.** Inspect what CI retains after a controlled failure. DONE WHEN authorised reviewers can see the failing step and relevant redacted trace or screenshot within the retention window.
- [ ] 7.5 **Visual changes.** Compare stable screens in a controlled rendering environment where layout matters. DONE WHEN a reviewer inspects each meaningful difference before approving baseline changes.
- [ ] 7.6 **Accessibility regressions.** Combine available automated checks with keyboard and screen reader runs of affected journeys. DONE WHEN controls, errors and completion are reachable and announced as expected, with findings checked against the project's target.
- [ ] 7.7 **Blocked scripts.** Run the main path with third-party scripts blocked, with one of the app's own scripts failing to load, and in a content-blocking profile and an in-app browser where those are supported. DONE WHEN each run either completes the path or shows a clear message with a next step, and no control is left unresponsive without explanation.

## Task 8 of 17: Test data and services

START: for every test environment.

GOAL: keep tests separate from users and production systems.

- [ ] 8.1 **Synthetic data.** Review fixtures, seeds, recordings and generated artefacts. DONE WHEN data origins are documented and test inputs and retained output contain no real customer records or credentials.
- [ ] 8.2 **Environment guard.** Check the destination allowlist and credential boundary with a dummy disallowed configuration. DONE WHEN the run stops before making a connection or write and ordinary test credentials cannot reach production.
- [ ] 8.3 **External calls.** Use local substitutes by default and isolate explicitly approved sandbox checks. DONE WHEN the default suite runs with external traffic blocked and integration runs contact only named test endpoints.
- [ ] 8.4 **Realistic scale.** Generate a representative volume and distribution of synthetic records for scale-sensitive checks. DONE WHEN the documented setup reproduces key sizes and relationships and can be safely cleaned up.

## Task 9 of 17: Regression tests

START: when fixing a defect.

GOAL: make the same failure detectable on a future change.

- [ ] 9.1 **Reproduce the defect.** Capture a failing case on the old version, then repeat it with the fix. DONE WHEN the record shows the original failure and corrected behaviour under matching conditions.
- [ ] 9.2 **Earliest effective check.** Place the regression test at the smallest scope that reproduces the cause. DONE WHEN the normal pipeline runs the check before the affected change can ship.
- [ ] 9.3 **Related cases.** Inspect similar rules, callers and boundary conditions. DONE WHEN the review records which related paths were checked and how any additional failures are tracked.

## Task 10 of 17: Before merging

START: for changes to shared branches.

GOAL: make the required evidence visible and enforce the review policy.

- [ ] 10.1 **Required checks.** Compare CI triggers and branch requirements for tests, build, formatting, type and dependency checks in scope. DONE WHEN all required suites passed on this revision and a safe rehearsal blocks a merge if a critical suite fails or is skipped.
- [ ] 10.2 **Protected branches.** Review branch rules, approval requirements, force pushes and bypass permissions without attempting a live push. DONE WHEN ordinary users and automation cannot bypass required review and checks, and authorised exceptions are documented.
- [ ] 10.3 **Focused changes.** Review the change for unrelated edits and generated noise. DONE WHEN each change has one reviewable purpose and any unusually large or inseparable diff has an explanation.
- [ ] 10.4 **Review description.** Explain user impact, test evidence, migration steps and recovery instructions where relevant. DONE WHEN a reviewer can reproduce verification and identify how to respond if the change fails.
- [ ] 10.5 **CI permissions.** Inspect token permissions, runner isolation, logs and artefact access for trusted and untrusted jobs. DONE WHEN untrusted changes receive no deployment credentials or write privileges and captured output contains no secrets.
- [ ] 10.6 **Build inputs.** Review third-party workflow steps, dependency locks, build images and their update process. DONE WHEN sensitive jobs use approved, verifiable versions and input changes are reviewed before execution.
- [ ] 10.7 **Merge result.** Check whether required checks run against the change combined with the current shared branch, through an up-to-date requirement or a merge queue. DONE WHEN the settings report shows one of these is enforced for the shared branch, or the owner's decision to accept checks from an outdated branch is recorded.
- [ ] 10.8 **Untrusted text in workflows.** Search CI workflow scripts for pull request titles, branch names, issue text, commit messages and other user-controlled values inserted directly into inline commands. Pass them through an environment variable or an action input instead. DONE WHEN the search finds no direct insertion and a test value containing shell syntax is handled as plain text in an isolated run.
- [ ] 10.9 **Broken shared branch.** Review how the team responds when the shared branch fails its build or tests. DONE WHEN a written rule names who acts and the time limit for a fix or revert, and recent run history shows failures on the shared branch were resolved within that limit.
- [ ] 10.10 **Fresh approval.** Check what happens to an approval when new commits are pushed after review. DONE WHEN the settings report or a rehearsal on a test repository shows a change pushed after approval cannot merge until a reviewer other than the person who pushed it approves the latest push.

## Task 11 of 17: Agent-authored changes

START: when a coding agent contributes to a change.

GOAL: keep acceptance criteria and review independent of the author.

- [ ] 11.1 **Reproducible verification.** Compare the agent's reported checks with the actual revision and independent CI run. DONE WHEN commands, revision, exit status and run evidence agree and missing checks are disclosed.
- [ ] 11.2 **Changes to checks.** Identify edits to tests, fixtures, snapshots, workflows and quality settings. DONE WHEN the review highlights each change and an authorised reviewer has assessed its effect on coverage and enforcement.
- [ ] 11.3 **Weakened coverage.** Look for removed assertions, broader tolerances, skipped cases and substituted results. DONE WHEN each justified correction has independent approval and preserves required protection, with no unexplained weakening.
- [ ] 11.4 **Independent expectations.** Derive important expected outcomes from approved requirements or examples. DONE WHEN every high-risk scenario has an expected value or rule independent of the generated implementation.
- [ ] 11.5 **New dependencies.** Verify proposed packages against their official registry and maintainer information. DONE WHEN each addition has an approved purpose, verified identity, reviewed version and recorded dependency changes.
- [ ] 11.6 **Human review.** Have a qualified reviewer independently examine the generated change and high-risk test results. DONE WHEN an independent reviewer confirms blocking findings are resolved and approves the tested revision.
- [ ] 11.7 **Blocked work.** Agree when the agent should stop retrying and ask for help. DONE WHEN instructions identify escalation conditions and any blocked attempt records evidence, remaining risk and the decision needed.

## Task 12 of 17: Database changes

START: when a release changes storage or stored data.

GOAL: keep active versions compatible and preserve accepted writes.

- [ ] 12.1 **Compatible stages.** Version the migration steps and rehearse adding, moving and later removing data where needed. DONE WHEN old and new application versions can read and write during each planned overlap.
- [ ] 12.2 **Retiring fields.** Review consumers, workers, reports, cached schemas and supported rollback versions before removal. DONE WHEN evidence shows no required reader or writer still depends on the field when removal runs.
- [ ] 12.3 **Locking and runtime.** Apply changes to a realistically sized synthetic database under representative concurrent work. DONE WHEN measured lock waits, error rates, runtime and resource use stay within the limits set before the rehearsal.
- [ ] 12.4 **Recovery point.** Review current recovery evidence before any destructive step. DONE WHEN a protected recovery point meets the agreed loss limit and a comparable restore has passed.
- [ ] 12.5 **Recovery method.** Classify reversible and irreversible steps and rehearse rollback, repair or restore as appropriate. DONE WHEN the tested procedure reaches a consistent state and accounts for writes accepted after the recovery point.
- [ ] 12.6 **Interrupted migrations.** Stop a long-running test backfill safely and resume it while records change. DONE WHEN the resumed job finishes without duplicating work or overwriting newer data, and reconciliation finds no missed records.
- [ ] 12.7 **Applied migrations.** Compare each environment's recorded migration history and schema with the migrations in version control, using owner-supplied reports for production. DONE WHEN every environment's applied list matches the repository for its release and a schema comparison shows no change made outside a migration, or each difference has an owner and a fix.

## Task 13 of 17: Feature flags

START: when flags control availability or rollout.

GOAL: test both paths and control exposure.

- [ ] 13.1 **Safe defaults.** Test an unfinished feature with its flag disabled and the flag service unavailable. DONE WHEN unreleased behaviour stays unavailable on screens and direct routes, and authorisation remains enforced independently.
- [ ] 13.2 **Enabled and disabled.** Run critical paths with the intended release configuration, its fallback and relevant flag combinations. DONE WHEN each supported state works with current data, including records created while the feature was enabled.
- [ ] 13.3 **Gradual exposure.** Define rollout groups, success measures, observation windows and stop conditions. DONE WHEN a rehearsal shows the intended group receives the feature and exposure can be paused or reduced.
- [ ] 13.4 **Flag lifecycle.** Inventory flag owners, purposes, defaults and retirement or review dates. DONE WHEN expired temporary flags are removed and long-lived controls have a tested purpose and next review.

## Task 14 of 17: Release procedure

START: for each release path.

GOAL: deploy a known build with evidence that it remains healthy.

- [ ] 14.1 **Repeatable deployment.** Exercise the approved deployment process in isolation, including configuration and permissions. DONE WHEN the run identifies its build, environment and operator, and needs no undocumented manual edits.
- [ ] 14.2 **Same build.** Compare the tested build with the release candidate using an immutable identifier or digest. DONE WHEN the promoted artefact matches the tested one, approved configuration differences are recorded and the main path passed in staging.
- [ ] 14.3 **Active sessions.** Rehearse deployment while requests, active sessions and drafts are in progress. DONE WHEN work completes or resumes as promised without silent loss, duplicate submissions or unexplained sign-outs.
- [ ] 14.4 **Deployment smoke test.** Review owner-approved, read-only post-deployment checks for the expected version and a key route. DONE WHEN the target environment reports the correct build and expected response, and a simulated failure stops progression.
- [ ] 14.5 **Release health.** Compare errors, latency and successful outcomes with a comparable baseline or unchanged group. DONE WHEN the release record shows sample size, observation window, threshold results and a justified continue or stop decision.
- [ ] 14.6 **Release coverage.** Check the rollout schedule against support and recovery availability. DONE WHEN a responsible operator can monitor each stage, respond and hand over without a gap.
- [ ] 14.7 **Build provenance.** Trace the candidate to its reviewed revision, trusted build job and verified output. DONE WHEN the deployment gate rejects a mismatched artefact or unapproved source in a safe test.
- [ ] 14.8 **Deployment permissions.** Inspect production approvals, allowed sources and handling of competing releases. DONE WHEN only authorised revisions and operators can deploy, and overlapping runs cannot overwrite a newer release unexpectedly.
- [ ] 14.9 **Configuration changes.** Trace how a change to environment settings, flag defaults or infrastructure configuration reaches production without a code release. DONE WHEN a rehearsal shows the change is versioned, reviewed, validated before use and reversible, and an invalid test value is rejected before it reaches users.
- [ ] 14.10 **Urgent fixes.** Trace the path an emergency fix takes to production and record which steps the owner allows to be shortened. DONE WHEN a rehearsal shows the fix is built from reviewed source, passes the required checks that remain, deploys through the normal mechanism and is also present on the main branch for the next release.
- [ ] 14.11 **Deployment credentials.** List the credentials the pipeline uses to reach deployment targets and mark which are stored long-lived secrets. Prefer short-lived credentials issued to the deploying workflow and limited to its branch or environment. DONE WHEN each deployment credential is short-lived, or has a recorded owner decision, scope and rotation date, and a job from an unapproved branch cannot obtain one in a safe test.
- [ ] 14.12 **Queued work across versions.** Rehearse a deployment while jobs, scheduled tasks and messages created by the previous version are still waiting, and while old and new workers run side by side. DONE WHEN each old job completes under the new code or lands in the retry or review path without data loss, and a job queued by the new version does not fail on an old worker.

## Task 15 of 17: Stopping a release

START: for each release path.

GOAL: restore safe service if the candidate fails.

- [ ] 15.1 **Recovery rehearsal.** Time a return to a known safe build or an approved forward repair on a test copy. DONE WHEN the recovery meets the target and checks of data, configuration, jobs and user journeys pass.
- [ ] 15.2 **Decision authority.** Define who can pause, reverse or repair a release and which symptoms trigger each action. DONE WHEN a scenario walk-through produces a clear decision, escalation path and recovery checks.
- [ ] 15.3 **Unsafe rollout.** Simulate a failed health gate and a missing signal. DONE WHEN the rollout stops pending a safe decision, and any automatic reversal is tested for compatibility and bounded retries.

## Task 16 of 17: After a release failure

START: after a failed rollout or user-impacting regression.

GOAL: learn which protections failed and verify improvements.

- [ ] 16.1 **Failure review.** Record user impact, timeline, contributing conditions, detection, mitigation and recovery evidence. DONE WHEN the review separates observed facts from open questions and identifies the missed release safeguards.
- [ ] 16.2 **Prevent recurrence.** Choose detection, testing or recovery improvements and track them through verification. DONE WHEN each action has an owner, deadline and pass condition, and completed actions link to fresh evidence.

## Task 17 of 17: Suite maintenance

START: at the team's review interval or after a material change.

GOAL: keep tests timely, relevant and trusted.

- [ ] 17.1 **Health trends.** Compare run time, intermittent failures, skipped tests and escaped defects over defined periods. DONE WHEN the report shows dated counts or rates with denominators where relevant and assigns action on regressions.
- [ ] 17.2 **Retired cases.** Identify duplicate or obsolete checks and confirm the behaviour they protect before changing them. DONE WHEN any removal has review evidence, required behaviour remains covered and routine runs stay within budget.
- [ ] 17.3 **Delivery measures.** Calculate change lead time, deployment frequency, change fail rate, failed deployment recovery time and deployment rework rate from release records over a stated period. DONE WHEN the report gives each figure with its data source and period, or names the missing data, and the owner has chosen what to improve next.
