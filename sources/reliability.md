# Reliability and incident response checklist: reasons and sources

Each number matches the [reliability and incident response checklist](../checklists/reliability.md). The project chooses service targets, response hours and recovery priorities. Google SRE and provider guidance illustrate techniques at different scales. These checks use isolated rehearsals and owner-supplied production evidence.

## 1. Audit first

- **1.1 Service map.** A dependency map helps explain which user actions fail together. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/) · [Google SRE on reliable launches](https://sre.google/sre-book/reliable-product-launches/)
- **1.2 Operating commitments.** Users and operators can have different expectations about acceptable delay and downtime. [Google SRE, implementing SLOs](https://sre.google/workbook/implementing-slos/) · [AWS, recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html)
- **1.3 Failure history.** Repeated failures can point to a response or prevention gap even if individual incidents were resolved. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)
- **1.4 Priority risks.** Risk ranking is a project decision. Recovery needs depend on the impact of losing service or data. [AWS, recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html)

## 2. Service objectives

- **2.1 Success definition.** A service level indicator needs a clear population and success rule. A technically successful response can contain a wrong result. [Google SRE on service objectives](https://sre.google/workbook/implementing-slos/)
- **2.2 Target and window.** A target needs an evaluation window. For example, a team might count the share of successful saves within two seconds over 28 days. [Google SRE on service objectives](https://sre.google/workbook/implementing-slos/)
- **2.3 Missing observations.** A rate calculated from very few events can mislead. Synthetic checks may help when real traffic is sparse. [Google SRE on alerting](https://sre.google/workbook/alerting-on-slos/)
- **2.4 Error budget.** For a 99% success target and 10,000 eligible events, the allowance is 100 failures. The response when the allowance runs out is a project decision. [Google SRE sample error budget policy](https://sre.google/workbook/error-budget-policy/)

## 3. Monitoring and diagnosis

- **3.1 External observations.** A check that verifies the result can detect an outage missed by a process heartbeat. [Microsoft on health endpoints](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) · [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- **3.2 Service signals.** User symptoms and resource saturation together help explain slow or failed operations. [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- **3.3 Readiness and restarts.** Readiness controls traffic while liveness may trigger replacement. Confusing them can amplify failures. [Kubernetes, liveness, readiness and startup probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- **3.4 Event correlation.** A trace identifier can link related work across services. Smaller systems may need only structured logs. [OpenTelemetry on tracing](https://opentelemetry.io/docs/concepts/signals/traces/) · [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **3.5 Diagnostic data.** Logs may contain confidential data and can consume resources needed by the application. [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **3.6 Monitoring failures.** Monitoring components can fail along with the application or independently of it. [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/)
- **3.7 Log fields.** Consistent logging lets one system consume, correlate and analyse events from every application. A structured log has stable field names, types and meanings. [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [OpenTelemetry on logs](https://opentelemetry.io/docs/concepts/signals/logs/)
- **3.8 Readable browser errors.** Compressed code is harder to debug, and an error tool needs the build's source maps to show a readable stack trace. [Sentry on source maps](https://docs.sentry.io/platforms/javascript/sourcemaps/) · [web.dev on source maps](https://web.dev/articles/source-maps)

## 4. Alerts and coverage

- **4.1 Urgency.** Interruptions should correspond to situations where a timely response changes the outcome. [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/)
- **4.2 Alert thresholds.** Different windows can detect rapid and gradual consumption of the allowed failures. [Google SRE on alerting](https://sre.google/workbook/alerting-on-slos/)
- **4.3 Grouping and silence.** Grouping and time-limited suppression reduce duplicate messages without hiding unrelated incidents. [Prometheus Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/)
- **4.4 Escalation.** A working first contact alone cannot cover an unavailable responder. [Google SRE on call](https://sre.google/workbook/on-call/)
- **4.5 Shift handover.** Explicit transfer prevents both responders from assuming the other is in charge. [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/) · [Google SRE on call](https://sre.google/workbook/on-call/)
- **4.6 Responder load.** A responder who is paged too often cannot investigate each alert properly or finish the follow-up work. [Google SRE, being on-call](https://sre.google/sre-book/being-on-call/) · [Google SRE, on-call](https://sre.google/workbook/on-call/)

## 5. Dependency outages

- **5.1 Dependency limits.** A dependency failure can exceed local recovery time even when the app itself is healthy. [Google SRE on reliable launches](https://sre.google/sre-book/reliable-product-launches/) · [AWS on monitoring quotas](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel01-bp04.html)
- **5.2 Deadlines and retries.** Retries at several layers can multiply traffic. Repeated writes require a safe way to recognise prior success. [AWS, timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [AWS, idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)
- **5.3 Failure isolation.** Separate pools or concurrency limits can contain failures that would otherwise consume all capacity. [Microsoft on isolating dependencies](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) · [Google SRE on cascading failures](https://sre.google/sre-book/addressing-cascading-failures/)
- **5.4 Reduced service.** Fallback behaviour depends on the action. Access decisions must remain safe during failure. [Google SRE on overload](https://sre.google/sre-book/handling-overload/) · [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **5.5 Return to service.** Immediately resuming all traffic may overwhelm a recovering dependency. [Microsoft, circuit breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) · [AWS, avoiding queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)

## 6. Scheduled work and queues

- **6.1 Missed completion.** A start event cannot prove that a batch completed. [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/)
- **6.2 Backlog growth.** Queue length alone cannot distinguish a short burst from a backlog that will keep growing. [AWS, avoiding queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)
- **6.3 Repeated failures.** A separate failure queue can prevent endless retries. Strict ordering may require pausing the affected group instead. [Amazon SQS on failed messages](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)
- **6.4 Replay.** Replay can repeat earlier side effects or overload a dependency if work is released too quickly. [AWS, idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html) · [AWS, avoiding queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)

## 7. Capacity and routine operations

- **7.1 Resource headroom.** A provider may need time to grant a quota increase. Plan against growth and peak use. [AWS on monitoring quotas](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel01-bp04.html) · [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- **7.2 Overload controls.** At maximum capacity, dropping nonessential work can protect higher-priority requests. [Google SRE on overload](https://sre.google/sre-book/handling-overload/) · [AWS on emergency controls](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp07.html)
- **7.3 Expiration and renewal.** Automated renewal needs monitoring. Different credentials have different rotation and recovery procedures. [Let’s Encrypt integration guide](https://letsencrypt.org/docs/integration-guide/) · [ICANN on domain renewal](https://www.icann.org/resources/pages/domain-name-renewal-expiration-faqs-2018-12-07-en) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **7.4 Maintenance.** Graceful shutdown lets work finish during maintenance. The mechanism depends on the hosting platform. [Kubernetes on draining connections](https://kubernetes.io/docs/tutorials/services/pods-and-endpoint-termination-flow/)
- **7.5 Long-lived connections.** Retries are ineffective when all clients retry at the same time, and a random delay spreads them out. A WebSocket ping must be answered with a pong, which lets one side check that the other is still connected. [AWS, timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [MDN on WebSocket pings and pongs](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API/Writing_WebSocket_servers)

## 8. Recoverable data

- **8.1 Loss and downtime targets.** RPO measures acceptable data loss in time. RTO measures how long service recovery may take from interruption. [AWS, recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html)
- **8.2 Backup scope.** Recovering data without the configuration or key access needed to use it may leave service unavailable. [AWS, backup scope](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp01.html) · [AWS, protecting backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html)
- **8.3 Independent protection.** An independent recovery copy limits damage from accidental deletion or compromised access. [AWS on protecting backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html)
- **8.4 Backup monitoring.** Backup scheduling needs independent monitoring of successful completion and freshness. [AWS on automated backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp03.html) · [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/)
- **8.5 Restore evidence.** Measure RTO from interruption until service works. For RPO, compare the interruption time with the last consistent point restored. [AWS, restore drills](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)
- **8.6 Point-in-time restore.** A replica or the latest backup may already contain a mistaken deletion, so recovery needs a way back to a moment before it. [PostgreSQL, continuous archiving and point-in-time recovery](https://www.postgresql.org/docs/current/continuous-archiving.html) · [Google SRE, data integrity](https://sre.google/sre-book/data-integrity/)

## 9. Service recovery

- **9.1 Recovery strategy.** Redundancy and backup address different failure modes. A replica may also contain corrupted data. [AWS on recovery strategies](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp02.html)
- **9.2 Recovery environment.** A standby can become unusable when updates reach only the primary environment. [AWS, recovery site drift](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp04.html) · [AWS, disaster recovery tests](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp03.html)
- **9.3 Traffic transfer.** Testing a switchover must include active work and data consistency as well as routing. [AWS, disaster recovery tests](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp03.html) · [AWS, idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)
- **9.4 Return to normal.** Failback can require a second synchronisation and cutover. Some designs keep the recovered site active. [AWS on failback](https://docs.aws.amazon.com/drs/latest/userguide/failback.html) · [AWS on recovery strategies](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp02.html)
- **9.5 Abrupt component loss.** A planned drain does not show what happens to requests in flight when an instance disappears without warning. [AWS, chaos engineering](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp04.html) · [AWS, automated healing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel11-bp03.html)

## 10. Response procedures

- **10.1 Severity and roles.** Separating coordination from technical work helps during larger incidents. A small team may combine roles. [Google SRE on incident response](https://sre.google/workbook/incident-response/)
- **10.2 Runbooks.** A playbook guides investigation. A runbook gives repeatable steps for a specific operation. [AWS on playbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp01.html) · [AWS on runbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops05-bp01.html)
- **10.3 Independent access.** Emergency access needs independent recovery, accountability and a way to end elevated permissions. [AWS on emergency access](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/ag.sad.5-implement-break-glass-procedures.html) · [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/)
- **10.4 Communication plan.** An unavailable app should not prevent responders from coordinating or informing affected users. [Atlassian incident message templates](https://www.atlassian.com/incident-management/incident-communication/templates) · [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/)
- **10.5 Sensitive incidents.** Specialist responders need a clear handover. Reporting duties depend on the incident and applicable rules. [AWS on security incident playbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/sec10-bp03.html)

## 11. Incident handling

- **11.1 Initial assessment.** Early information may be incomplete. A shared incident record helps teams coordinate despite uncertainty. [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/)
- **11.2 Mitigation.** A rehearsed mitigation can restore service while investigation continues. [AWS on emergency controls](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp07.html) · [Google SRE on incident response](https://sre.google/workbook/incident-response/)
- **11.3 Updates and handoffs.** Regular updates and acknowledged handoffs keep responders and affected audiences informed. [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/) · [Atlassian incident message templates](https://www.atlassian.com/incident-management/incident-communication/templates)
- **11.4 Recovery confirmation.** A cleared alert may precede actual user recovery, especially when delayed work remains. [Google SRE, incident response](https://sre.google/workbook/incident-response/) · [AWS, avoiding queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)

## 12. Learning and practice

- **12.1 Incident review.** A review should explain the conditions behind decisions so the team can improve the system. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)
- **12.2 Verified follow-up.** An action record should make it possible to determine whether the risk was reduced. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/)
- **12.3 Rehearsals.** A realistic exercise checks coordination and technical procedures together without requiring a production outage. [AWS on recovery exercises](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp05.html)
- **12.4 Operational review.** Frequent manual interventions can consume the time needed for lasting reliability improvements. [Google SRE on repetitive work](https://sre.google/sre-book/eliminating-toil/) · [Google SRE on call](https://sre.google/workbook/on-call/)
