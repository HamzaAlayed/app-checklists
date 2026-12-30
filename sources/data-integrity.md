# Data integrity and migrations checklist – reasons and sources

Find the same item number in the [Data integrity and migrations checklist](../checklists/data-integrity.md). Database examples use PostgreSQL. Confirm behaviour on the actual engine and version. Transactional outboxes and staged migrations are patterns to evaluate where writes span systems.

## 1. Map the records

- **1.1 Sources of truth.** Reconciling copies requires knowing which value has authority. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [Stripe, online migrations](https://stripe.com/blog/online-migrations)
- **1.2 Invariants.** A rule in one form misses other writers. [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- **1.3 Priorities.** The cost of recovery varies with the number of downstream copies. [Stripe, online migrations](https://stripe.com/blog/online-migrations)

## 2. Representation and relationships

- **2.1 Identity.** A generated ID does not enforce business uniqueness. [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- **2.2 Missing values.** Nulls can behave differently under checks and unique constraints. [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- **2.3 Precision.** Approximate numeric types cannot represent all decimal amounts exactly. [PostgreSQL, numeric types](https://www.postgresql.org/docs/current/datatype-numeric.html)
- **2.4 Instants and local dates.** An offset alone cannot describe future changes to local time rules. [PostgreSQL, dates and times](https://www.postgresql.org/docs/current/datatype-datetime.html) · [RFC 3339, timestamps](https://www.rfc-editor.org/rfc/rfc3339.html)
- **2.5 Relationships.** A valid parent ID can still point to the wrong customer. [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) · [OWASP, tenant isolation](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- **2.6 Deletion behaviour.** An unexpected cascade can erase a much larger set than the user selected. [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- **2.7 Integrity scan.** Rules applied at write time cannot find bad rows that older code, imports or manual fixes already left behind. [Google SRE, data integrity](https://sre.google/sre-book/data-integrity/)

## 3. Concurrent work

- **3.1 Atomic changes.** A partial change can transfer value without updating its counterpart. [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **3.2 Conflicting edits.** Separate reads can observe the same capacity before either writer commits. [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [PostgreSQL, locking](https://www.postgresql.org/docs/current/explicit-locking.html)
- **3.3 Retry boundaries.** Retrying only the last statement can reuse decisions based on an obsolete snapshot. [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **3.4 Lock contention.** Locks held while waiting on a remote service can stall unrelated writes. [PostgreSQL, locking](https://www.postgresql.org/docs/current/explicit-locking.html)

## 4. Events and projections

- **4.1 Durable handoff.** A separate publish step can be lost between commit and enqueue. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **4.2 Duplicate delivery.** A successful consumer may fail before acknowledging delivery. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **4.3 Ordering.** Retry queues can reorder changes. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **4.4 Freshness.** A fast stale result can be wrong for decisions that require current state. [Google SRE, implementing SLOs](https://sre.google/workbook/implementing-slos/)
- **4.5 Rebuild.** Persisting expired or revoked data in a new index reintroduces an old problem. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) · [Stripe, online migrations](https://stripe.com/blog/online-migrations)

## 5. Imports and exports

- **5.1 Format contract.** CSV implementations differ on optional fields and escaping. [PostgreSQL, COPY](https://www.postgresql.org/docs/current/sql-copy.html) · [RFC 4180, CSV](https://www.rfc-editor.org/rfc/rfc4180.html)
- **5.2 Preflight.** A syntactically valid file can still contain invalid references. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [PostgreSQL, constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- **5.3 Partial failure.** Restarting an import without stable identity can silently duplicate records. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **5.4 Scope and export safety.** A file designed for a spreadsheet may differ from a lossless interchange file. [OWASP, CSV exports](https://community.owasp.org/attacks/CSV_Injection) · [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
- **5.5 Reconciliation.** An unchanged count can hide a missing record and a duplicate. [Stripe, online migrations](https://stripe.com/blog/online-migrations)

## 6. Schema changes and recovery

- **6.1 Expansion.** Old workers can process queued requests after a deployment. [Stripe, online migrations](https://stripe.com/blog/online-migrations) · [Google AIP-180, compatibility](https://google.aip.dev/180)
- **6.2 Backfill.** Historical copying and live writes can reach the same row in either order. [Stripe, online migrations](https://stripe.com/blog/online-migrations) · [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- **6.3 Resource limits.** Online changes can still consume space and delay other queries. [PostgreSQL, building indexes](https://www.postgresql.org/docs/current/sql-createindex.html) · [PostgreSQL, locking](https://www.postgresql.org/docs/current/explicit-locking.html)
- **6.4 Cutover.** A successful data copy cannot establish application-level equivalence. [Stripe, online migrations](https://stripe.com/blog/online-migrations)
- **6.5 Recovery choice.** Restoring an old snapshot can discard work users did after the snapshot. [Stripe, online migrations](https://stripe.com/blog/online-migrations) · [AWS, recovery drills](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)
- **6.6 Retirement.** Removing the old form can eliminate the last rollback path. [Stripe, online migrations](https://stripe.com/blog/online-migrations)
- **6.7 Close the audit.** A migration plan needs the observed limits of the tested case. [Stripe, online migrations](https://stripe.com/blog/online-migrations)
- **6.8 Lock-heavy statements.** A schema change that waits for a table lock makes every later query on that table wait behind it. [PostgreSQL, ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) · [PostgreSQL, building indexes](https://www.postgresql.org/docs/current/sql-createindex.html) · [PostgreSQL, lock timeout](https://www.postgresql.org/docs/current/runtime-config-client.html)
