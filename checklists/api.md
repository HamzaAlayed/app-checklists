# HTTP APIs checklist

Use for an HTTP service with browser, mobile, partner or machine clients. Apply the contract checks to each supported version and document where another protocol has different rules.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Keep private endpoint inventories outside version control. Check changes against existing clients before publishing documentation or retiring a version. Use local fixtures for network failures and external APIs.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 7: Inventory and scope

START: when clients depend on an HTTP interface.

GOAL: know who calls each operation and what they rely on.

- [ ] 1.1 **Consumers.** Prepare a private API audit listing active versions, operations, owners and consumers. DONE WHEN routes and documented operations reconcile and unknown consumers are flagged.
- [ ] 1.2 **Critical paths.** Record a valid example, actor, effect and recovery path for each essential workflow. DONE WHEN examples use synthetic data and specify expected final state.
- [ ] 1.3 **Priorities.** Classify each later item and rank risks to data, access and client compatibility. DONE WHEN all IDs have evidence or a reason and the owner can choose remediation tasks.

## Task 2 of 7: Contract

START: always.

GOAL: let a client integrate using only the published description.

- [ ] 2.1 **Operation definition.** Define methods, routes, parameter locations, media types, security and response shapes in the project's contract format. DONE WHEN a contract comparison finds no unintended difference between service and specification.
- [ ] 2.2 **Examples.** Exercise one complete documented request and failure case per operation family. DONE WHEN examples run against the isolated build and contain only synthetic values.
- [ ] 2.3 **Optional fields.** Define omission, explicit null, zero and empty values separately, particularly for partial updates. DONE WHEN tests confirm missing values stay unchanged where promised and explicit removal is deliberate.
- [ ] 2.4 **Types and units.** Define identifier representation, numeric ranges, units, precision, timestamps and timezone treatment. DONE WHEN boundary values survive a round trip through supported clients, including large identifiers and offsets.
- [ ] 2.5 **Media negotiation.** Document accepted and returned content types and unsupported combinations. DONE WHEN tests check payloads, response headers and the declared behaviour for unsupported formats.
- [ ] 2.6 **HTTP semantics.** Choose methods and status codes appropriate to safety, creation, acceptance, deletion and empty responses. DONE WHEN a GET or HEAD causes no requested state change, a repeated PUT or DELETE leaves the same state as a single one, a 201 response identifies the created resource, 202 is treated as pending and 204 has no body.
- [ ] 2.7 **Unsupported methods.** Accept only the methods each route documents. DONE WHEN an undocumented method on one route of each operation family returns 405 with an `Allow` header listing the supported methods and changes nothing.

## Task 3 of 7: Authorisation and exposure

START: for protected, personalised or limited operations.

GOAL: apply policy at operation, record and field level.

- [ ] 3.1 **Auth contract.** Specify caller identity, permissions, expiry and revocation behaviour per operation. DONE WHEN a permitted caller succeeds and missing, expired or under-scoped credentials produce the documented safe result.
- [ ] 3.2 **Record scope.** Enforce tenant and resource policy on direct reads, nested lists, search, counts, bulk changes and exports. DONE WHEN two accounts see only their own allowed records and aggregate counts.
- [ ] 3.3 **Fields.** Define permitted input and output fields independently per role. DONE WHEN protected fields cannot be set or observed through nested records, filters or error details.
- [ ] 3.4 **Browser and transport.** Use HTTPS and explicit browser sharing rules. Protect changes made with automatically sent credentials. DONE WHEN local tests cover allowed and disallowed browser origins, valid and absent CSRF protection and independent server access checks where applicable.
- [ ] 3.5 **Logs and secrets.** Keep secrets and private values out of query strings, logs, traces and shared caches. DONE WHEN synthetic markers are absent from diagnostic outputs and another test account cannot reuse a private response.

## Task 4 of 7: Collections and resource limits

START: for list, search, bulk or upload endpoints.

GOAL: bound costs while keeping every authorised result reachable.

- [ ] 4.1 **Pagination.** Define default and maximum page sizes, stable order, end condition and invalid cursor behaviour. DONE WHEN a fixed fixture with tied sort values traverses each permitted row once and invalid inputs follow the contract.
- [ ] 4.2 **Cursor scope.** Recheck access at each page and bind continuation to the appropriate filters and order. DONE WHEN a changed account, filter or permission cannot reveal stale or unauthorised rows.
- [ ] 4.3 **Selection and limits.** Bound expensive combinations of fields, joins, sort orders, page sizes, payloads and execution time. DONE WHEN boundary fixtures enforce documented limits before excess work is scheduled.
- [ ] 4.4 **Throttling.** Document the quota unit, sharing scope and wait behaviour. DONE WHEN a reduced test quota produces the agreed response, such as 429 with retry guidance, and service resumes after the interval.
- [ ] 4.5 **Concurrent changes.** Describe whether traversal sees a snapshot or live collection. DONE WHEN tests insert and remove rows between pages and match the documented consistency model.

## Task 5 of 7: Writes and long operations

START: when a request changes state or continues asynchronously.

GOAL: recover from duplicate, interrupted and overlapping requests.

- [ ] 5.1 **Repeat submission.** For retryable non-idempotent writes, scope a request identifier to one actor and operation and document its lifetime. DONE WHEN a lost response, retry and two concurrent submissions produce one effect while changed inputs cannot reuse that result.
- [ ] 5.2 **Conditional updates.** Protect edits that must detect stale state with a version or strong validator. DONE WHEN two readers update the same record and the stale edit gets the documented conflict without overwriting the first.
- [ ] 5.3 **Bulk outcome.** State whether a batch is atomic or can succeed in part. DONE WHEN one invalid row leads to the promised result, with safe item-level feedback and a retry that preserves completed work.
- [ ] 5.4 **Job lifecycle.** For deferred work expose a scoped status reference, transitions, result lifetime and failure response. DONE WHEN accepted, running, completed, failed and any supported cancelled or expired states are observable to the right actor.
- [ ] 5.5 **Polling and callbacks.** Bound polling and handle delivery retries. Authenticate callback messages where used. DONE WHEN polling faster than the documented interval is slowed or refused, a callback with a missing or invalid signature causes no change, two notifications for the same result yield one update and a late delivery cannot reverse the terminal state.
- [ ] 5.6 **Outbound webhooks.** Where the service sends webhooks, sign the message identifier, timestamp and body together, keep the identifier the same across retries and publish the retry schedule. Apply the outbound request policy to receiver addresses. DONE WHEN a local receiver verifies a captured delivery, rejects an altered or stale copy, sees the same identifier on a retry after a simulated failure, and a loopback or internal receiver address is refused.
- [ ] 5.7 **Failing receivers and secret rotation.** Where the service sends webhooks, stop delivery to an endpoint that keeps failing past the published limit and tell its owner through another channel. Let the receiver rotate the signing secret with an overlap in which both secrets verify. DONE WHEN a local receiver that always fails is disabled at the published limit, its owner gets a test notice and can re-enable it, and during a rotation deliveries verify with the old or the new secret until the old one expires.
- [ ] 5.8 **Delivery log and resend.** Give each webhook customer a list of their recent deliveries with status, response code and time, and a way to resend an event. DONE WHEN a failed test delivery appears in that customer's log with its reason, a resend reaches the receiver with the original message identifier, and another customer can neither see nor resend it.

## Task 6 of 7: Errors and recovery

START: always.

GOAL: make failures predictable for people and software.

- [ ] 6.1 **Error contract.** Give errors a stable machine-readable identity, actionable text and safe correlation reference. Use problem details if adopted. DONE WHEN clients handle errors without parsing a translated sentence and diagnostics disclose no internal details.
- [ ] 6.2 **Retry rules.** Classify transient, permanent and uncertain failures. Respect documented waits and enforce a total deadline. DONE WHEN a mock demonstrates bounded attempts, an immediate stop on permanent errors and reconciliation of unknown writes.
- [ ] 6.3 **Cache behaviour.** Define who can reuse a response, its freshness and any variation by request headers. DONE WHEN fixture requests test permitted reuse, invalidation on change, variant separation and conditional responses.
- [ ] 6.4 **Correlation.** Link safe request and job identifiers to outcomes, error classes, duration and release. DONE WHEN a simulated failed request can be followed through the worker and back without private payloads.

## Task 7 of 7: Evolution and release

START: before exposing a change or retiring a version.

GOAL: keep supported consumers working through a migration.

- [ ] 7.1 **Compatibility.** Compare field types, required fields, enum values, defaults, ordering, pagination and meaning. DONE WHEN old fixtures and supported client versions still behave as documented or a migration is approved.
- [ ] 7.2 **Deprecation.** Publish replacement instructions and distinguish deprecation from the date an endpoint may stop working. DONE WHEN a sample client can migrate, dates agree across notices and headers, and remaining callers have an owner.
- [ ] 7.3 **Release gate.** Exercise supported clients in CI and prepare a reversible rollout. DONE WHEN an incompatible fixture blocks promotion and recovery works with the current stored data.
- [ ] 7.4 **Close the audit.** Update the API audit with observed results, owners and deferred risks. DONE WHEN every later ID retains evidence or a reason and the version being tested is explicit.
