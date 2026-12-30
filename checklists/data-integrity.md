# Data integrity and migrations checklist

Use when an app stores, imports, transforms or synchronises records. Trace one critical fact from its source through each copy, including events, indexes and exports.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use a disposable database with realistic synthetic distributions. Never run a migration, restore or deletion on live data. Flag retention, irreversible transformations and rollout decisions for the owner.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 6: Map the records

START: before changing writers, storage or data formats.

GOAL: identify critical invariants, their owners and every path that could change a fact.

- [ ] 1.1 **Sources of truth.** Write a data audit with the canonical owner of each critical fact, its writers, copies, retention and consumers. DONE WHEN the map covers the app, jobs, integrations, imports and support tools that can change each fact.
- [ ] 1.2 **Invariants.** Name the properties that must hold, such as one active membership per user and team. DONE WHEN each property has a success case, a forbidden state and a named enforcement point.
- [ ] 1.3 **Priorities.** Classify all later items, ranking silent loss, cross-customer changes and irreversible edits first. DONE WHEN the owner receives an evidence-backed list with open decisions and test fixtures.

## Task 2 of 6: Representation and relationships

START: where records persist.

GOAL: preserve meaning across storage, updates, exports and re-imports.

- [ ] 2.1 **Identity.** Specify stable identifiers and the business keys that must be unique within each scope. DONE WHEN repeated creation cannot introduce duplicate identities and allowed duplicates in other scopes still work.
- [ ] 2.2 **Missing values.** Define omitted, null, empty, zero and default values separately. DONE WHEN each round-trips according to the field contract, including updates to older records.
- [ ] 2.3 **Precision.** Specify currency, unit, precision and rounding point for exact quantities. DONE WHEN fractions, negative adjustments, zero and maximum values reconcile to expected totals without floating-point drift.
- [ ] 2.4 **Instants and local dates.** Distinguish a calendar date, a future local appointment and a recorded instant. Store the zone identity when needed. DONE WHEN cross-zone, daylight-saving gap and repeated-time fixtures yield the documented date or explicit disambiguation.
- [ ] 2.5 **Relationships.** Enforce parent, tenant and lifecycle relationships in shared storage or equivalent guarantees. DONE WHEN orphaned and cross-tenant references fail while legitimate parent changes preserve the intended children.
- [ ] 2.6 **Deletion behaviour.** Define how deletion, restoration and cascades affect children and derived records. DONE WHEN a fixture confirms related records are retained, detached or removed exactly as agreed and no unrelated customer is affected.
- [ ] 2.7 **Integrity scan.** Schedule a read-only check of the named invariants and of each copy against its source of truth. DONE WHEN a seeded orphan, duplicate and mismatched copy are each reported by a safe reference, a clean fixture reports nothing and the report reaches a named owner.

## Task 3 of 6: Concurrent work

START: when writes can overlap or be retried.

GOAL: avoid lost changes and half-finished business actions.

- [ ] 3.1 **Atomic changes.** Group changes that must succeed together within an appropriate transaction or compensation workflow. DONE WHEN an interruption between steps leaves a valid state and a traceable outcome.
- [ ] 3.2 **Conflicting edits.** Use suitable isolation, version checks or locks to protect contested state. DONE WHEN two independent writers racing on the same fixture preserve the invariant and receive clear outcomes.
- [ ] 3.3 **Retry boundaries.** Classify retryable conflicts and retry the complete safe unit within a limit. DONE WHEN a forced conflict ends in one correct result or a clear terminal failure without duplicate notifications.
- [ ] 3.4 **Lock contention.** Review lock order, duration and timeouts on high-contention paths. DONE WHEN a bounded parallel fixture completes or fails safely and leaves no abandoned transaction.

## Task 4 of 6: Events and projections

START: when state is replicated, cached or published.

GOAL: recover when only one of several systems acknowledges a change.

- [ ] 4.1 **Durable handoff.** Use a durable link between committing data and scheduling downstream effects where both must occur. DONE WHEN a crash after commit still permits delivery and a rollback publishes nothing.
- [ ] 4.2 **Duplicate delivery.** Track stable event identity and make consumers safe to repeat. DONE WHEN replaying the same event after a worker restart leaves one effect.
- [ ] 4.3 **Ordering.** Version updates or reconcile against authoritative state where ordering matters. DONE WHEN a late older message cannot restore a superseded value or resurrect a deleted record.
- [ ] 4.4 **Freshness.** Set a maximum lag for each derived view and define how stale data appears. DONE WHEN an intentionally delayed consumer makes the lag visible and catches up to the expected result.
- [ ] 4.5 **Rebuild.** Prepare a repeatable way to rebuild a derived view with current authorisation and retention rules. DONE WHEN a clean rebuild from synthetic history matches expected state, including revisions, deletions and permission changes.

## Task 5 of 6: Imports and exports

START: when data enters or leaves in bulk.

GOAL: reject invalid records clearly and make a corrected run safe.

- [ ] 5.1 **Format contract.** Declare version, encoding, delimiters, header names, newline handling and null representation. DONE WHEN fixtures cover quotation marks, embedded line breaks, empty fields, non-Latin text and unknown columns.
- [ ] 5.2 **Preflight.** Check access, schema, field types, row limits and relationships before committing. DONE WHEN a preview identifies invalid rows by safe references and causes no durable writes.
- [ ] 5.3 **Partial failure.** Document atomic or per-row handling and define retry identity and checkpoints. DONE WHEN interruption and resubmission produce the expected records once, with accepted, rejected and skipped counts matching the input.
- [ ] 5.4 **Scope and export safety.** Export permitted columns and rows only. Apply spreadsheet safety where intended for human readers. DONE WHEN two roles receive the correct subsets, formula-like text stays inert and documented transformations are visible.
- [ ] 5.5 **Reconciliation.** Compare row counts, key sets, totals and a sample of field values across the transfer. DONE WHEN a fixture with the same row count but a substituted record is detected.

## Task 6 of 6: Schema changes and recovery

START: before deploying a schema change, large backfill or storage move.

GOAL: support mixed versions and a safe exit before removing the old representation.

- [ ] 6.1 **Expansion.** Stage compatible additions before requiring new fields or removing old ones. DONE WHEN both old and new application versions can read and write the expanded schema.
- [ ] 6.2 **Backfill.** Bound batches, persist progress and protect newer concurrent writes. DONE WHEN a stopped run resumes without duplicates and never overwrites a newer value.
- [ ] 6.3 **Resource limits.** Measure elapsed time, disk use, lock waits and any replica lag against agreed limits. DONE WHEN a representative rehearsal meets budgets and a deliberate threshold breach pauses safely.
- [ ] 6.4 **Cutover.** Compare old and new reads and confirm how mismatches will be resolved before switching. DONE WHEN unexpected differences block the rehearsal and the corrected run reaches documented tolerances.
- [ ] 6.5 **Recovery choice.** Prepare rollback or forward repair and explain what happens to new writes during recovery. DONE WHEN a rehearsal recovers a known checkpoint and accounts for changes after it without silent loss.
- [ ] 6.6 **Retirement.** Check clients, jobs, replicas and reports before proposing old-field removal. DONE WHEN the owner has evidence of no remaining consumers, a retention decision and a recorded recovery boundary.
- [ ] 6.7 **Close the audit.** Record rehearsal results, outstanding risks and responsible owners. DONE WHEN all applicable checks have evidence and unresolved items stay open or unverified before approval.
- [ ] 6.8 **Lock-heavy statements.** Look up each schema statement in the engine's documentation for the lock it takes and whether it rewrites or scans the table. Set a lock wait limit, and use staged forms where they exist, such as adding a constraint unvalidated and validating it afterwards or building an index concurrently. DONE WHEN each statement has its lock and rewrite behaviour recorded, a rehearsal with an open transaction on the table makes the migration stop at the wait limit so that no other query waits behind it for longer than that limit, and no invalid index or unvalidated constraint is left afterwards.
