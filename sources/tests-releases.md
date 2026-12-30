# Tests and releases checklist: reasons and sources

Each number matches the [tests and releases checklist](../checklists/tests-releases.md). Use references as examples within their documented scope. The project sets its support matrix, risk thresholds, review rules and release policy.

## 1. Audit first

- **1.1 Current workflow.** A baseline connects code changes with what the delivery process actually exercises. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/) · [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)
- **1.2 Critical outcomes.** Organising evidence by risk reveals unprotected behaviour even in a large suite. [DORA on test automation](https://dora.dev/capabilities/test-automation/) · [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html)
- **1.3 Escaped defects.** A production defect can expose gaps in monitoring, configuration or test coverage. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/) · [DORA on test automation](https://dora.dev/capabilities/test-automation/)
- **1.4 Audit and priorities.** Prioritisation is a project decision informed by failure impact and available evidence. [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html)

## 2. Repeatable test runs

- **2.1 Documented command.** A single documented entry point is a convenience. The important property is a repeatable build and test path. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **2.2 Feedback time.** DORA suggests fast feedback, with ten minutes as a benchmark. Agree budgets for each stage. [DORA on test automation](https://dora.dev/capabilities/test-automation/) · [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **2.3 Failure details.** Specific failure messages let the next reader diagnose the mismatch. [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html) · [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **2.4 Comparable environments.** Version and configuration drift can explain divergent results. Support matrices may deliberately include several versions. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/) · [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)

## 3. Critical behaviour

- **3.1 Main path.** A successful click or response alone can miss failed persistence or integration. [Google on larger tests](https://abseil.io/resources/swe-book/html/ch14.html) · [DORA on test automation](https://dora.dev/capabilities/test-automation/)
- **3.2 Access boundaries.** Authorisation should be enforced at each protected operation. Exercise both decisions. [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **3.3 Money.** Currency precision and limits vary. Payment event ordering and delivery can vary too. [Stripe currency rules](https://docs.stripe.com/currencies) · [Stripe webhook guidance](https://docs.stripe.com/webhooks)
- **3.4 Dates and time.** A fixed clock and explicit zone make boundary failures repeatable. Product rules determine the expected time. [Playwright clock controls](https://playwright.dev/docs/clock) · [Playwright device emulation](https://playwright.dev/docs/emulation)
- **3.5 Provider failure.** A delayed reply can arrive after the caller has given up. Define safe retry behaviour. [AWS, timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [AWS Well-Architected, idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)
- **3.6 Languages.** Unicode storage and bidirectional layout must both work for multilingual input. [W3C internationalization tips](https://www.w3.org/International/quicktips/)
- **3.7 Concurrent actions.** Isolation behaviour depends on the database. A sequential test may miss conflicting writes. [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [AWS Well-Architected, idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)

## 4. Test scope

- **4.1 Small tests.** A narrow test can isolate a calculation or decision quickly. Some risks require a larger environment. [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html)
- **4.2 Database integration.** A substitute database can differ in syntax, constraints and transaction behaviour. [Google on larger tests](https://abseil.io/resources/swe-book/html/ch14.html) · [PostgreSQL isolation levels](https://www.postgresql.org/docs/current/transaction-iso.html)
- **4.3 End-to-end tests.** Large tests provide realism at a maintenance and runtime cost. [Google on larger tests](https://abseil.io/resources/swe-book/html/ch14.html)
- **4.4 Gaps between layers.** The right mix depends on architecture. Fixed percentages cannot reveal missing connections. [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html) · [Google on test doubles](https://abseil.io/resources/swe-book/html/ch13.html)
- **4.5 Service contracts.** A contract test checks the shared assumptions of producer and consumer. [Pact contract testing](https://docs.pact.io/)
- **4.6 Exploratory testing.** Manual exploration complements automated regression checks, especially when the team is learning a workflow. [DORA on test automation](https://dora.dev/capabilities/test-automation/)

## 5. Useful assertions

- **5.1 Public behaviour.** Checking incidental implementation details makes harmless refactoring expensive. [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html)
- **5.2 Failure demonstration.** A negative example exposes a test that cannot distinguish good and bad behaviour. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **5.3 Observable result.** Merely executing code does not check its result. Assertions may include expected failures. [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html) · [Playwright assertions](https://playwright.dev/docs/test-assertions)
- **5.4 Isolation.** Shared state can make failures depend on which case ran first. [Playwright testing practices](https://playwright.dev/docs/best-practices)
- **5.5 Test substitutes.** A substitute can become inaccurate while the code under test continues to pass. [Google on test doubles](https://abseil.io/resources/swe-book/html/ch13.html) · [Pact contract testing](https://docs.pact.io/)
- **5.6 Case names.** Descriptive names help distinguish failures in nearby cases. [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html)
- **5.7 Coverage gaps.** A line can execute without a useful assertion. A project coverage threshold is only one signal. [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html)

## 6. Intermittent failures

- **6.1 Failure history.** Passing a rerun helps classify a failure. A fixed run count cannot prove stability. [Playwright on retries](https://playwright.dev/docs/test-retries)
- **6.2 Underlying cause.** Uncontrolled inputs can mask actual application races. Check both the test and the product. [pytest on flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html) · [Playwright clock controls](https://playwright.dev/docs/clock)
- **6.3 Visible retries.** Separate flaky results keep automatic retries from hiding intermittent failures. [Playwright on retries](https://playwright.dev/docs/test-retries)
- **6.4 Quarantined tests.** Quarantine is a project exception. Dropping a test merely to get a passing result leaves the underlying risk. [pytest on flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html) · [DORA on test automation](https://dora.dev/capabilities/test-automation/)

## 7. Browser behaviour

- **7.1 Stable locators.** User-facing locators often survive layout changes and can expose naming problems. [Playwright testing practices](https://playwright.dev/docs/best-practices)
- **7.2 Wait conditions.** Fixed delays are unreliable synchronisation. Simulated time can still be useful when testing timers. [Playwright assertions](https://playwright.dev/docs/test-assertions) · [Playwright clock controls](https://playwright.dev/docs/clock)
- **7.3 Device coverage.** Emulation can reproduce selected browser properties. It cannot establish all hardware behaviour. [Playwright device emulation](https://playwright.dev/docs/emulation)
- **7.4 Failure evidence.** A trace may contain network payloads and page contents. Restrict access and minimise capture. [Playwright Trace Viewer](https://playwright.dev/docs/trace-viewer) · [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **7.5 Visual changes.** Operating system, browser and fonts can affect images. Compare equivalent environments. [Playwright on visual comparisons](https://playwright.dev/docs/test-snapshots)
- **7.6 Accessibility regressions.** Automated scans detect only some accessibility failures. [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing) · [W3C accessibility checks](https://www.w3.org/WAI/test-evaluate/preliminary/)
- **7.7 Blocked scripts.** Scripts can fail to load or run because of network errors, browser extensions such as ad blockers or a supplier's downtime. A test can abort chosen requests to simulate this. [GOV.UK, progressive enhancement](https://www.gov.uk/service-manual/technology/using-progressive-enhancement) · [Playwright network controls](https://playwright.dev/docs/network)

## 8. Test data and services

- **8.1 Synthetic data.** Realistic relationships and distributions can be generated without copying private records. [DORA on test data](https://dora.dev/capabilities/test-data-management/) · [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **8.2 Environment guard.** A preflight check and separate permissions reduce the impact of a misconfigured test. Use a dummy endpoint. [OWASP on CI and deployment security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **8.3 External calls.** Third-party behaviour can make a suite unreliable and cause unintended side effects. [Playwright testing practices](https://playwright.dev/docs/best-practices) · [Stripe test environments](https://docs.stripe.com/testing)
- **8.4 Realistic scale.** Skew, record size and relationships may affect behaviour as much as row count. [DORA on test data](https://dora.dev/capabilities/test-data-management/)

## 9. Regression tests

- **9.1 Reproduce the defect.** A before-and-after result helps show the fix addressed the reported behaviour. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **9.2 Earliest effective check.** Use integration or browser coverage when a smaller test cannot reproduce the defect. [DORA on test automation](https://dora.dev/capabilities/test-automation/) · [Google on testing strategy](https://abseil.io/resources/swe-book/html/ch11.html)
- **9.3 Related cases.** Looking for related cases is a project practice for catching repeated assumptions. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)

## 10. Before merging

- **10.1 Required checks.** GitHub may accept a skipped or neutral status. Verify that expected jobs actually ran, including in a merge queue if used. [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [GitHub on required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
- **10.2 Protected branches.** Administrators may be exempt from a branch protection rule by default, and rulesets apply alongside it with their own bypass lists. Review effective permissions for this repository. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [GitHub, about rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- **10.3 Focused changes.** Smaller batches shorten feedback loops. A universal line-count cutoff ignores context. [DORA on small batches](https://dora.dev/capabilities/working-in-small-batches/)
- **10.4 Review description.** A useful description connects the diff to its intent and evidence. [GitHub, helping others review your changes](https://docs.github.com/en/pull-requests/concepts/helping-others-review-your-changes)
- **10.5 CI permissions.** Privileged workflows that execute untrusted changes can expose credentials and modify the repository. [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use) · [OWASP on CI and deployment security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)
- **10.6 Build inputs.** A moving dependency can change the build without a change in application code. GitHub now names a workflow dependency lockfile as the strongest protection for actions, with full-length commit SHA pins for reusable workflows and for repositories that cannot adopt one. [GitHub, secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use) · [GitHub, workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles) · [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **10.7 Merge result.** With loose required checks a branch that passed before other changes merged is not retested, and GitHub warns that status checks may then fail after the merge. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [GitHub, troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
- **10.8 Untrusted text in workflows.** A user-controlled value used to generate an inline script can run as a command with the job's token and secrets. [GitHub, secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- **10.9 Broken shared branch.** A failing shared branch blocks everyone and hides new failures, so DORA asks teams to fix or revert a breaking change before other work. [DORA, continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **10.10 Fresh approval.** Without stale-approval dismissal or last-push approval, a reviewed pull request can gain unreviewed commits before it merges. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

## 11. Agent-authored changes

- **11.1 Reproducible verification.** Executable checks let reviewers verify an agent's claims. [Claude Code verification practices](https://code.claude.com/docs/en/best-practices) · [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **11.2 Changes to checks.** A change can affect both implementation and the mechanism that judges it. [GitHub on coding agent risks](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) · [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use)
- **11.3 Weakened coverage.** A passing result loses value if the test no longer enforces the requirement. Approval is a project safeguard. [Google, unit testing](https://abseil.io/resources/swe-book/html/ch12.html) · [GitHub, review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- **11.4 Independent expectations.** A test computed from the same implementation can repeat its mistake. [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html) · [Claude Code verification practices](https://code.claude.com/docs/en/best-practices)
- **11.5 New dependencies.** Checking package origin and version helps avoid similarly named, invented or untrusted dependencies. [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) · [GitHub, review AI-generated code](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code)
- **11.6 Human review.** Automated review can assist. This checklist requires accountable human review for generated changes. [GitHub on coding agent risks](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)
- **11.7 Blocked work.** A retry limit is a project choice. Escalate when more attempts require authority or information the agent lacks. [Claude Code verification practices](https://code.claude.com/docs/en/best-practices)

## 12. Database changes

- **12.1 Compatible stages.** An additive phase lets code versions coexist. The sequence depends on the database and deployment model. [DORA on database changes](https://dora.dev/capabilities/database-change-management/) · [AWS on compatible schema changes](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/dl.ads.5-ensure-backwards-compatibility-for-data-store-and-schema-changes.html)
- **12.2 Retiring fields.** Older processes can outlive a deployment. A fixed delay of one release may be insufficient. [GitLab on migration downtime](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/)
- **12.3 Locking and runtime.** A short migration can still block work while waiting for a lock. Check the engine's lock semantics. [PostgreSQL locking semantics](https://www.postgresql.org/docs/current/explicit-locking.html) · [GitLab database review](https://docs.gitlab.com/development/database_review/)
- **12.4 Recovery point.** A backup location alone cannot show whether lost records can be recovered in time. [AWS Well-Architected, periodic recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html) · [AWS Well-Architected, secure and encrypt backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html)
- **12.5 Recovery method.** Reversing schema changes cannot recreate deleted data. Verify how later writes will be reconciled. [GitLab, avoiding downtime in migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/) · [AWS Well-Architected, periodic recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)
- **12.6 Interrupted migrations.** Restartable batches reduce the risk of long migrations and repeated work after interruption. [GitLab on batched migrations](https://docs.gitlab.com/development/database/batched_background_migrations/)
- **12.7 Applied migrations.** A change made by hand or a migration skipped in one environment makes later migrations and rollbacks behave differently there than in tests. [DORA, database change management](https://dora.dev/capabilities/database-change-management/)

## 13. Feature flags

- **13.1 Safe defaults.** A flag controls rollout. Protected actions still need server-side authorisation. [Microsoft on feature flags](https://learn.microsoft.com/en-us/devops/operate/progressive-experimentation-feature-flags) · [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **13.2 Enabled and disabled.** Testing likely combinations and the fallback targets risk without requiring every theoretical permutation. [Pete Hodgson on feature flags](https://martinfowler.com/articles/feature-toggles.html)
- **13.3 Gradual exposure.** A gradual rollout is valuable only when health signals can guide the next decision. [Microsoft on feature flags](https://learn.microsoft.com/en-us/devops/operate/progressive-experimentation-feature-flags) · [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)
- **13.4 Flag lifecycle.** Release flags and permanent operational controls have different lifetimes. [Pete Hodgson on feature flags](https://martinfowler.com/articles/feature-toggles.html)

## 14. Release procedure

- **14.1 Repeatable deployment.** Documented, repeatable steps reduce environment-specific surprises. [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)
- **14.2 Same build.** Rebuilding between environments can introduce changes after tests finish. [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/) · [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)
- **14.3 Active sessions.** Draining active work is one technique. The team defines session and maintenance expectations. [Kubernetes on draining connections](https://kubernetes.io/docs/tutorials/services/pods-and-endpoint-termination-flow/) · [Microsoft on versioned updates](https://learn.microsoft.com/en-us/devops/operate/achieving-no-downtime-versioned-service-updates)
- **14.4 Deployment smoke test.** A short smoke test detects routing and configuration issues before deeper tests finish. [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)
- **14.5 Release health.** A preceding hour can have a different traffic mix. Compare equivalent signals and account for limited traffic. [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)
- **14.6 Release coverage.** Coverage requirements depend on operational risk and automation. [Google SRE on call](https://sre.google/workbook/on-call/)
- **14.7 Build provenance.** An attestation can identify a build's source and process. Verification must enforce the expected identity and revision. [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations)
- **14.8 Deployment permissions.** Environment protection and deployment coordination address different risks. A GitHub concurrency group runs deployments one at a time but does not guarantee their order, so also check that an older revision cannot deploy after a newer one. [GitHub, deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) · [GitHub, workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
- **14.9 Configuration changes.** Configuration often ships faster and with less testing than code, and Google reports configuration changes as the leading cause of its major outages. [Google, larger testing](https://abseil.io/resources/swe-book/html/ch14.html) · [DORA, version control](https://dora.dev/capabilities/version-control/)
- **14.10 Urgent fixes.** An emergency path that skips review or tests can cause a second failure, and a fix applied only to the release can be lost in the next one. [Microsoft, safe deployment practices](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments) · [Google SRE, release engineering](https://sre.google/sre-book/release-engineering/)
- **14.11 Deployment credentials.** A stored long-lived cloud secret can be copied and reused outside the pipeline, while OpenID Connect lets a workflow authenticate to the provider without one. [GitHub, secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- **14.12 Queued work across versions.** During an update a job can be queued by one version and run by another, and a job with new arguments fails on an older worker. [GitLab, Sidekiq compatibility across updates](https://docs.gitlab.com/development/sidekiq/compatibility_across_updates/)

## 15. Stopping a release

- **15.1 Recovery rehearsal.** An older binary alone may be incompatible with current state. Rehearse the entire recovery plan. [Microsoft on safe rollback](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments) · [AWS on compatible schema changes](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/dl.ads.5-ensure-backwards-compatibility-for-data-store-and-schema-changes.html)
- **15.2 Decision authority.** A pre-agreed decision path reduces delay during an incident. [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/) · [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)
- **15.3 Unsafe rollout.** A pause can be safer than automatic rollback when state has changed irreversibly. [Microsoft on safe rollback](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments) · [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)

## 16. After a release failure

- **16.1 Failure review.** A blameless account improves understanding of the system and the conditions around the release. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)
- **16.2 Prevent recurrence.** A task list is useful when someone can verify that the change would alter the outcome. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)

## 17. Suite maintenance

- **17.1 Health trends.** Monitoring the feedback process helps detect deteriorating tests. Review frequency is a local decision. [DORA on test automation](https://dora.dev/capabilities/test-automation/) · [DORA on continuous integration](https://dora.dev/capabilities/continuous-integration/)
- **17.2 Retired cases.** Requirements evolve. Keeping redundant tests has a maintenance cost, while removing unique coverage creates a gap. [DORA on test automation](https://dora.dev/capabilities/test-automation/) · [Google on unit tests](https://abseil.io/resources/swe-book/html/ch12.html)
- **17.3 Delivery measures.** DORA's five delivery metrics show whether releases are getting faster and more stable, which suite health alone cannot show. [DORA, software delivery performance metrics](https://dora.dev/guides/dora-metrics/)
