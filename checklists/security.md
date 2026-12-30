# Security checklist

Use this list to review the protections in a website or web app. It reduces risk but cannot establish that the app is safe or replace an independent assessment.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Keep findings private. If you find an urgent exposure, stop and alert the owner privately. Never put sensitive details in a public issue, repository or pull request.
6. Only use an isolated copy with synthetic data, fake keys and simulated external services. Never test the live site or an external service. Use existing, redacted evidence for production settings. Leave live checks, account changes and incident response to the owner.
7. Keep secrets and personal data out of output, including test logs. Identify a secret by kind and location only. Ask before adding packages or services. Leave changes to password policy, permissions, live settings, DNS, real data and keys to the owner.
8. Where possible, show a failing regression test before fixing the issue. Include a case that should succeed as well as one that should be refused. For owner-only work, record the evidence needed and wait for confirmation.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 16: Know what to protect

START: always, before making changes.

GOAL: identify the data and actions most at risk and give the owner a private, prioritised audit.

- [ ] 1.1 **Private audit.** Prepare a dated report with a short summary in a private location outside version control, or give it directly to the owner in a private conversation. Describe the app, roles, sensitive data and exposure. DONE WHEN the owner has a private summary free of secrets and personal records.
- [ ] 1.2 **Every way in.** List routes, forms, webhooks, APIs, jobs, commands, admin pages, uploads and AI tools from the project. DONE WHEN each entry names the allowed actor, action and resource scope. Flag unknown rules.
- [ ] 1.3 **Highest risks.** Describe up to five plausible harms, such as account loss, disclosure across customers or lost data. DONE WHEN each has an affected party, a current safeguard and any gap in evidence.
- [ ] 1.4 **Every item below.** Use the four statuses for every item from task 2 onwards. DONE WHEN the private report covers each number and cites a test, file, observed setting or a reason for missing evidence.
- [ ] 1.5 **Order.** Rank gaps by impact and likelihood. Separate changes the project can make from settings only the owner can confirm. DONE WHEN each top risk has a proposed task, responsible person and verification step.

## Task 2 of 16: Who may do what

START: always.

GOAL: each person or service can read and change only what the project allows.

- [ ] 2.1 **Every route.** Check identity and permission on the server for each protected action. Include machine clients and delegated actors. DONE WHEN tests show an allowed actor succeeds while unauthorised cases, including anonymous callers where sign-in is required, disclose no protected data and make no change.
- [ ] 2.2 **Records by ID.** Look up records within the caller's permitted scope or apply an explicit object-level policy. DONE WHEN tests with two accounts cover permitted and prohibited reads, changes, deletions and exports without disclosing private record details.
- [ ] 2.3 **New routes.** Require an explicit public or protected rule for each new route. DONE WHEN a route-coverage test flags an unclassified route and the server denies access by default.
- [ ] 2.4 **Fields a user may set.** Accept only fields permitted for this actor and action. Derive protected values such as owner, price and role from trusted state. DONE WHEN an allowed update succeeds and a mixed submission never changes protected fields, even if the whole request is rejected.
- [ ] 2.5 **Customer isolation.** Validate membership in the selected customer or workspace on the server. Scope database access, caches, files and jobs to that verified context. DONE WHEN tests using two customers with overlapping record numbers keep all four paths separate.
- [ ] 2.6 **Admin area.** Require the admin role and the project's multi-factor check for each admin function. DONE WHEN a verified admin succeeds, and both an ordinary user and an admin missing the extra check are refused.
- [ ] 2.7 **Taking access away.** Enforce suspension and membership removal on existing sessions and future actions. DONE WHEN a suspended test user loses access within the documented window, including on an already open device.
- [ ] 2.8 **Jobs and commands.** Run delayed work under the intended identity. Recheck current permissions for user-delegated actions. DONE WHEN withdrawing a test permission before a queued action prevents the action and records a safe outcome.
- [ ] 2.9 **Fields a user may see.** Return only fields the caller may read, including nested objects, list views and exports. DONE WHEN two roles with different rights to the same record receive the expected fields in the actual response, including nested data.
- [ ] 2.10 **Console and data fixes.** Limit who can open a production console or run a one-off script, and record each session. Run manual data fixes as reviewed scripts that ship with the release. DONE WHEN in a production-like test setup an unapproved account cannot start a session, an approved session leaves a record of who ran which commands, and a sample fix runs from a reviewed script in the deployed release.

## Task 3 of 16: Accounts and sign-in

START: only if people have accounts.

GOAL: protect sign-in, account linking and recovery, including changes to the factors people use.

- [ ] 3.1 **Password rules.** Compare the policy with NIST guidance. Check for a minimum of 15 characters when a password alone can sign users in, or at least 8 when a second factor is always required. Look for a blocklist of common and compromised passwords. Flag forced character mixes, periodic expiry or failure to require a change after compromise. DONE WHEN the policy meets these checks and tests confirm the length boundaries and blocklist. Record differences as Open for the owner without changing policy.
- [ ] 3.2 **Limit on tries.** Limit failed sign-ins per account and by request source. Keep recovery available with its own limits. DONE WHEN isolated tests confirm both limits, expiry of the restriction and a working recovery path.
- [ ] 3.3 **Same answer.** Keep failure responses indistinguishable for known and unknown accounts within each sign-in or recovery flow. DONE WHEN paired fixtures return equivalent public status, wording and redirects, with no obvious account-dependent timing difference.
- [ ] 3.4 **Reset.** Use a short-lived, random, single-use reset link or code, protected in storage. Build links from a trusted origin. Revoke prior sessions after reset. DONE WHEN a valid reset succeeds once, expired or altered links fail, a request with a forged Host header still produces a link to the configured origin and previous sessions no longer work.
- [ ] 3.5 **Sensitive account changes.** Require fresh proof of identity before changing a password, email, phone or factor. Verify a new destination and notify the old one where applicable. DONE WHEN an existing session alone cannot make the change, new destinations require verification and the expected notice reaches a test inbox.
- [ ] 3.6 **Second factor and recovery.** Offer a strong second factor and require it for admins. Protect enrolment, replacement and recovery. Rate-limit attempts and make backup codes single-use. DONE WHEN tests cover normal entry, a missing factor, replacement without fresh proof and a reused backup code.
- [ ] 3.7 **Codes by message.** For short verification codes, use a secure generator and at least six random decimal digits or equivalent. Do not count email verification alone as a second authentication factor. Protect them in storage and bind each to a person, purpose and short expiry. Limit guesses and resends. DONE WHEN tests cover wrong, expired, wrong-purpose and concurrent uses with at most one success, and repeated wrong guesses are refused at the limit even after a new code is requested.
- [ ] 3.8 **Sign-in with an identity provider.** Use the provider's validated identity. For OpenID Connect, store issuer and subject together. Require an explicit linking decision and fresh proof of both accounts. DONE WHEN matching verified emails alone never link accounts, cancellation leaves both unchanged and a confirmed link works.
- [ ] 3.9 **Password storage.** If the app stores passwords, use a maintained password hasher with unique salts and approved cost settings, such as Argon2id where supported. DONE WHEN registration, reset and password changes all use the hasher. Two test accounts with the same password have distinct stored hashes and both verify without logging the values.
- [ ] 3.10 **OAuth and OpenID Connect callbacks.** Use a maintained client, registered redirects and request-bound callback checks. Use PKCE with S256 for code flow where supported and require PKCE for public clients. DONE WHEN provider fixtures accept the intended exchange, refuse a mismatched or reused transaction and preserve the prior account on cancellation.
- [ ] 3.11 **Passkeys.** For WebAuthn use the platform's verification library, require fresh challenges and check the expected origin, relying party and user verification policy. DONE WHEN local authenticator tests cover enrolment, sign-in, removal, cancellation and recovery without silently reducing required assurance.
- [ ] 3.12 **Password entry.** Check that passwords of at least 64 characters are accepted, including spaces and Unicode, and that the whole value is verified without truncation. Check that paste, autofill and password managers work. Flag password hints and security questions. DONE WHEN tests show whether a 64-character password with spaces and non-ASCII characters is accepted and verifies, whether a sign-in differing only in the final character fails, and whether paste and autofill work. Record differences as Open for the owner without changing policy.

## Task 4 of 16: Sessions and cookies

START: if the app uses sessions or browser credentials, including guest sessions.

GOAL: protect sessions from disclosure and end them when access expires or is revoked.

- [ ] 4.1 **Session cookie.** Use host-only session cookies with `Secure`, `HttpOnly` and an explicit `SameSite` policy. Prefer Lax or Strict. Document necessary cross-site flows. DONE WHEN header checks verify the flags and tests cover sign-in and any supported cross-site return.
- [ ] 4.2 **Where it is kept.** Keep session IDs, bearer tokens and private keys out of browser-readable persistent storage, URLs and logs. Treat necessary one-time links as sensitive. DONE WHEN synthetic credential markers are absent from persistent browser storage, ordinary URLs and captured logs. Report only locations of any findings.
- [ ] 4.3 **New session.** Rotate the session ID on sign-in and privilege changes. End the session on the server at sign-out. DONE WHEN a test confirms the previous ID is invalid after each transition.
- [ ] 4.4 **Session lifetime.** Enforce idle and absolute timeouts on the server. Allow revoking other sessions and enforce password reset revocation. DONE WHEN tests advance a controlled clock past each limit and check revocation on a second device.
- [ ] 4.5 **Cross-site requests.** Protect state changes that use automatically sent credentials with the framework's CSRF controls. Keep GET requests free of requested state changes. DONE WHEN a valid submission works, missing or invalid proof causes no change and each exemption names its independent protection.
- [ ] 4.6 **Token validation.** For signed tokens use a maintained verifier configured for the expected token type, algorithms, issuer, audience and validity window. DONE WHEN isolated fixtures accept the intended token and deny an unexpected algorithm, a different issuer or audience, expired validity or wrong token purpose before any action.
- [ ] 4.7 **Refresh and revocation.** Define expiry, storage and withdrawal for refresh credentials. Follow the provider's binding or rotation requirements. DONE WHEN a local provider simulation shows renewal works only for the intended grant, replay handling follows policy and revocation prevents new access.

## Task 5 of 16: What comes in and what goes out

START: always.

GOAL: handle incoming values as data and keep them separate from code.

- [ ] 5.1 **Checking input.** Validate required fields, types, lengths and permitted values on the server, including route parameters and imports. DONE WHEN tests accept valid boundaries and reject missing, oversized and invalid values without partial writes.
- [ ] 5.2 **Database queries.** Bind query values as parameters. Select identifiers and sort directions from an allowed list. DONE WHEN review confirms bindings for raw queries and tests accept allowed sort options and reject unknown ones.
- [ ] 5.3 **Text on a page.** Encode text for its output context. Use a maintained sanitiser where rich HTML is intentional. DONE WHEN tests render sample markup as text in ordinary fields and preserve only permitted formatting in rich text.
- [ ] 5.4 **Data inside scripts.** Use the framework's safe serializer for data embedded in scripts or structured markup. DONE WHEN special characters and closing tags round-trip as data without changing document structure.
- [ ] 5.5 **Web links.** Parse web links and allow only approved schemes such as HTTPS and HTTP, including in imports. DONE WHEN tests cover supported links, malformed input and disallowed schemes on each entry path.
- [ ] 5.6 **Going back to a page.** Use a local route identifier or validate return destinations against the app's approved origins and paths. DONE WHEN valid destinations work and an unapproved one is denied or falls back to a safe local page.
- [ ] 5.7 **Commands, paths and stored objects.** Use structured APIs and validated identifiers for commands and file paths. Parse outside data into a fixed schema. DONE WHEN each operation accepts only authorised choices and rejects unknown paths, operations or object types.
- [ ] 5.8 **XML parsers.** Where the app parses XML, including SVG, office documents, feeds and SAML, disable document type definitions. Where they are needed, disable external entities and external DTD loading and limit entity expansion. DONE WHEN a valid document parses, and fixtures with an external entity and with nested entity expansion are rejected or parsed without fetching or expanding them.
- [ ] 5.9 **Templates and dynamic code.** Keep templates in source and never build a template, a template name or an evaluated expression from outside data. Flag `eval` and similar dynamic execution that takes request values. DONE WHEN a fixture containing template syntax renders as plain text on each path that formats outside data, and a code search finds no dynamic evaluation of request values.

## Task 6 of 16: Uploads and files

START: only if people can upload or download files.

GOAL: a file can't run, can't fill the server and can't be read by the wrong person.

- [ ] 6.1 **Type.** Allow only necessary file types and check the content with a suitable parser. DONE WHEN a valid file is accepted while mismatched content, misleading extensions and malformed files are refused.
- [ ] 6.2 **Pictures.** Decode and re-encode supported raster images with resource limits. Remove private metadata. Keep untrusted active formats out of inline content. DONE WHEN test downloads and previews contain no embedded location and unsupported formats are refused.
- [ ] 6.3 **Size and number.** Limit bytes, decoded pixel count, uploads per person and request rate. DONE WHEN a file at the allowed boundary succeeds and each over-limit case is refused without retaining a partial file.
- [ ] 6.4 **Names.** Generate storage names and keep display names separate. DONE WHEN test files with identical names stay distinct and unusual names cannot change the storage location.
- [ ] 6.5 **Private downloads.** Keep files outside public and executable paths. Authorise downloads or issuance of narrowly scoped, short-lived signed links. DONE WHEN unauthorised users cannot fetch the raw object or obtain a link. A permitted link works only for the intended object and expires.
- [ ] 6.6 **Exports.** Limit exports to authorised rows and fields. Write untrusted values as text in spreadsheets and handle CSV safely for supported readers. DONE WHEN sample names with leading formula characters stay text when opened in those readers, with no restricted fields.
- [ ] 6.7 **Untrusted file processing.** Isolate processing, limit extracted content and keep files private until required safety checks complete. DONE WHEN a benign oversized archive fixture stops at the configured limit and a failed or pending check never publishes the file.
- [ ] 6.8 **Direct uploads.** Where browsers upload straight to storage, have the server sign each upload for one generated object key, with a fixed content type, a size limit and a short expiry. Remove unfinished uploads and objects that no record claims. DONE WHEN a signed upload is refused for another key, another type, an oversized body and after expiry, and an abandoned multipart upload and an unclaimed object are both gone after the recorded clean-up period.

## Task 7 of 16: Requests your server makes and receives

START: only if the app fetches addresses, or takes webhooks or calls from other systems.

GOAL: restrict outgoing requests and verify incoming events before processing them.

- [ ] 7.1 **Fetching an address.** For remote content, restrict schemes and hosts. Enforce the network policy at connection time and disable redirects or validate each destination. DONE WHEN a fake resolver and local client tests confirm only approved destinations are contacted, including after a redirect.
- [ ] 7.2 **Time and size.** Limit connection time, total duration and response bytes, including after decompression. DONE WHEN local simulated delays and oversized responses stop at their limits without leaving work running.
- [ ] 7.3 **Webhooks.** Use the provider's verification library on the signed request in its required form, preserving raw bytes where specified. Check freshness as required. DONE WHEN valid fixtures pass and missing configuration, invalid signatures or changed content cause no side effects.
- [ ] 7.4 **Duplicate and delayed events.** Process each business effect once. Check delivery freshness separately from event order and reconcile delayed events against current state. DONE WHEN duplicate and concurrent deliveries produce one effect, a valid late event cannot reverse newer state and a failed attempt can resume safely.
- [ ] 7.5 **Keys between systems.** Use separately scoped credentials and limits for each integration. DONE WHEN a simulated rotation affects only that integration and a test confirms its permitted actions and limits.
- [ ] 7.6 **Persistent connections.** For WebSockets protect the handshake, check the allowed browser origin, enforce permission per message and bound message size and rate. DONE WHEN local tests cover an allowed exchange, a handshake from an unlisted origin, an unauthorised message, an oversized message, expiry or revoked access during the connection, and closed-session behaviour.
- [ ] 7.7 **Audio and video calls.** Where the app offers calls, issue relay (TURN) credentials from the server for a signed-in user with a short expiry, and keep the long-lived relay key off the client. Ask for the camera or microphone only after the user starts or joins a call. DONE WHEN client code and network captures hold no long-lived relay secret, a captured credential is refused after its recorded lifetime, and no camera or microphone prompt appears before the user acts.

## Task 8 of 16: Payments and business rules

START: only if the app takes money, gives credit or has limits people may want to beat.

GOAL: the server decides prices and limits, and nobody gets more by pressing twice.

- [ ] 8.1 **Prices.** Compute prices, discounts and currency on the server. DONE WHEN in a payment simulation, client-supplied totals are rejected or recalculated and the provider receives only the expected amount.
- [ ] 8.2 **Paid means paid.** Confirm the payment with the provider on the server. Match status, order, customer, amount and currency before granting access. DONE WHEN simulated pending, failed, mismatched and refunded orders follow policy and a confirmed payment grants access once.
- [ ] 8.3 **Twice at once.** Enforce one-time use of credits, coupons and limited stock atomically in shared storage. DONE WHEN two concurrent test requests produce one permitted effect and the correct remaining balance.
- [ ] 8.4 **Limits.** Keep business quotas distinct from request limits. Reserve scarce capacity atomically and release it on failure where appropriate. DONE WHEN concurrent workers respect the same quota and a rejected operation consumes no billable credit.
- [ ] 8.5 **Order of steps.** Enforce allowed state transitions on the server. DONE WHEN a test that skips a prerequisite or repeats a completed step leaves protected state unchanged.
- [ ] 8.6 **Transfers.** Before an account, business or money changes hands, show the recipient, consequence and amount where relevant. Bind confirmation to those details. DONE WHEN changing the recipient or amount requires a new confirmation.

## Task 9 of 16: Too many requests

START: always.

GOAL: bound the resources and cost one caller can consume.

- [ ] 9.1 **Limits by route.** Set appropriate limits for sign-in, registration, reset, search, forms, uploads, exports and APIs. DONE WHEN controlled tests with small limits verify ordinary use, refusal at the limit, a suitable retry response such as HTTP 429 and recovery after the wait.
- [ ] 9.2 **Visitor address.** Accept forwarded client addresses only through configured trusted proxies. DONE WHEN test fixtures distinguish direct requests from trusted proxy traffic and rate limits use the expected address.
- [ ] 9.3 **What costs money.** Bound spending on paid services such as mail, messaging, AI and maps by caller and across the app. DONE WHEN a mock service sees no requests beyond either limit and a test receiver gets a warning before the cap.
- [ ] 9.4 **What grows.** Set storage limits, retention and monitoring for user-controlled tables, logs and files. DONE WHEN a simulation at the limit refuses excess storage and approved cleanup retains required records.
- [ ] 9.5 **Heavy work.** Bound page sizes, processing time and concurrent expensive jobs. DONE WHEN a test workload stays inside those limits and a normal request still completes.
- [ ] 9.6 **Query languages.** Where the app exposes GraphQL or another client-defined query, limit depth, amount, cost and batch size. Turn off introspection and query consoles in production unless the API is meant for outside developers. DONE WHEN a deeply nested query, an oversized batch and an introspection query are refused under production-like settings and an ordinary query still succeeds.

## Task 10 of 16: Headers, caches and addresses

START: always.

GOAL: the browser helps to protect users, and no private page is stored for someone else.

- [ ] 10.1 **HTTPS.** Check HTTPS redirects and the Strict-Transport-Security policy. Include subdomains only after confirming HTTPS support for all of them. DONE WHEN an isolated configuration test covers redirects and HTTPS headers, and the owner confirms live coverage.
- [ ] 10.2 **Basic headers.** Use appropriate content types, `nosniff`, referrer and permissions policies. Restrict who can frame documents. DONE WHEN tests check relevant headers on public, private and error responses and verify intentional embeds.
- [ ] 10.3 **Content Security Policy.** Restrict script execution with a policy suited to the app. Test in report-only mode before enforcing changes. DONE WHEN enforcement covers public and signed-in HTML, expected scripts work and a controlled disallowed fixture is blocked.
- [ ] 10.4 **Cross-origin access.** Allow only intended browser origins to read protected API responses. Use explicit origins for credentialed requests. Check authorisation independently. DONE WHEN local browser tests cover permitted and other origins, including preflight where relevant. Server tests deny unauthorised access regardless of origin.
- [ ] 10.5 **Private pages.** Keep personalised content out of shared caches. Use `Cache-Control: no-store` for sensitive responses and handle application caches separately. DONE WHEN two test users sharing a URL see only their own data and sign-out removes private offline views.
- [ ] 10.6 **Cache keys.** Include each input that changes a shared response in its cache key or bypass caching. Ignore only parameters that cannot affect content. DONE WHEN tests distinguish relevant variants and reuse equivalent responses without mixing customers or languages.
- [ ] 10.7 **Subdomains and old records.** Review the owner's DNS inventory and reserved names. Flag stale mappings for the owner. DONE WHEN each record has a current purpose or a confirmed resolution, and reserved names cannot be claimed by users.
- [ ] 10.8 **Service transport.** Check TLS and certificate validation for connections to APIs, databases and worker services. Assign renewal ownership. DONE WHEN a local trusted endpoint works, an invalid or mismatched test certificate fails safely and expiry monitoring has an owner.
- [ ] 10.9 **TLS versions.** Check that public endpoints prefer TLS 1.3, allow TLS 1.2 only where compatibility needs it and refuse TLS 1.0, TLS 1.1 and SSL. DONE WHEN a scan of an isolated copy of the server configuration, or redacted owner evidence for the live host, shows only TLS 1.2 and 1.3 with authenticated cipher suites.
- [ ] 10.10 **Scripts from other hosts.** List scripts and styles loaded from other origins. Self-host them or pin a fixed version with a Subresource Integrity hash, and record the owner's decision for any that cannot be pinned. DONE WHEN each external static asset carries an `integrity` value or a recorded exception, and a fixture with a wrong hash is blocked by the browser.

## Task 11 of 16: Secrets and settings

START: always.

GOAL: keep secrets out of public files and logs, and make sure the owner can replace them.

- [ ] 11.1 **In the code.** Use approved, redacting secret checks on available source and history. Treat exposed keys as compromised and refer revocation and replacement to the owner. DONE WHEN a dummy fixture is caught in review, history coverage is recorded and any real exposure has a confirmed resolution.
- [ ] 11.2 **In the browser.** Check client bundles, source maps and public configuration with redacted output. DONE WHEN the build test rejects a synthetic secret and every intentionally public identifier has a documented purpose.
- [ ] 11.3 **Each key.** Use separate, least-privilege credentials by service and environment. DONE WHEN a private inventory names each credential's purpose, owner, storage mechanism, review date and replacement process without values.
- [ ] 11.4 **Live settings.** Check deployment rules for debug mode, default accounts, private dashboards and missing required settings. DONE WHEN a local production-like build fails safely when a required setting is absent and rejects insecure defaults.
- [ ] 11.5 **Tools for developers.** Disable developer dashboards in production or protect them with explicit admin access. DONE WHEN local production-like tests deny guests and ordinary users and the owner confirms the deployed policy.
- [ ] 11.6 **Sensitive stored values.** Inventory sensitive fields, files, backups and copies. Use approved managed encryption where required and restrict key access separately. DONE WHEN redacted configuration and a test restore confirm authorised use, access separation and recovery after a simulated key rotation.
- [ ] 11.7 **Files the web server exposes.** Check that the deployed web root serves no version control folders, environment files, backups, dumps or editor leftovers, and that directory listings are off. DONE WHEN a clean production-like build contains none of these files, and on a test copy with `.git`, `.env` and a backup file planted in the web root, requests for each of them and for a folder without an index page return no content.
- [ ] 11.8 **Random values and algorithms.** Generate tokens, keys and other values that must be unguessable with the platform's cryptographically secure generator. Use a maintained cryptography library with authenticated encryption. Flag MD5, SHA-1, ECB mode, fixed keys or IVs and home-made schemes used for protection. DONE WHEN a code review lists each generator and algorithm in use with every flagged case fixed or explained, and a test confirms session, reset-link and API tokens come from the secure generator with at least 128 bits of randomness. Short codes under 3.7 are exempt from the length.

## Task 12 of 16: Server, database and backups

START: if the app uses a server, database or hosted equivalent. Use owner-provided evidence for managed settings.

GOAL: limit the impact of a compromised service and verify the app can recover from data loss.

- [ ] 12.1 **Network exposure.** Review declared listeners, container port mappings and network rules against required public services. DONE WHEN approved configuration or owner evidence confirms databases, caches and internal tools stay private and each public listener has a reason.
- [ ] 12.2 **Behind the CDN.** Where the CDN is a required protection, restrict origin access to the approved delivery path and documented exceptions. DONE WHEN configuration tests and owner evidence account for each allowed origin connection.
- [ ] 12.3 **Database user.** Separate runtime and migration credentials. Limit the runtime role to required data operations. DONE WHEN a permissions review on a disposable copy confirms normal queries work while schema changes and disabling isolation are denied.
- [ ] 12.4 **App user.** Use an unprivileged runtime account and restrict writable paths. DONE WHEN the built container or test environment runs under the intended identity and can write only to required data paths.
- [ ] 12.5 **Cloud rights.** Limit the runtime role to required resources. On EC2 require IMDSv2 where instance metadata is used. DONE WHEN a policy review identifies the allowed resources, explains any broad permissions and verifies applicable metadata settings.
- [ ] 12.6 **Backups.** Check automatic encrypted backups of files and databases, retention and isolation from the app's deletion rights. DONE WHEN owner evidence shows a recent successful backup, restricted deletion and an alert from a simulated failure.
- [ ] 12.7 **Restore.** Agree how much data loss and downtime are tolerable. Review a dated, isolated restore drill covering files and records. DONE WHEN the owner confirms data integrity, recovery time and recovery point meet those targets and schedules the next drill.
- [ ] 12.8 **Updates.** Review patch ownership for the OS, runtime and database, including an urgent path for critical fixes. DONE WHEN each component has an owner, a supported version and a dated update or remediation record.
- [ ] 12.9 **Drift and state.** Where infrastructure is defined in code, compare the definitions with the live resources on a schedule and protect the tool's state store. DONE WHEN a harmless manual change to a test resource is reported by the next drift check, and owner evidence shows the state store is encrypted, access-limited, backed up and absent from the repository.
- [ ] 12.10 **Production boundary.** Run production in a cloud account, project or subscription separate from development and test. Record each credential or network path that crosses the boundary. DONE WHEN a policy review or owner evidence shows a test-environment credential cannot read or change any production resource, and each recorded crossing has a reason.
- [ ] 12.11 **Outbound traffic.** List the destinations each server, container or function must reach and deny other outbound connections at the network layer. DONE WHEN in a test environment with the same rules the listed dependencies still work and a connection from the app's runtime to an unlisted external address is refused, or owner evidence shows the equivalent rule on a managed platform.

## Task 13 of 16: Packages, builds and coding agents

START: always.

GOAL: limit what a dependency, build or coding agent can do.

- [ ] 13.1 **Dependency checks.** Use the project's advisory checks for each package manager. Define which findings block a build and time-limit exceptions. DONE WHEN a test advisory triggers the expected decision and exceptions have an owner and expiry.
- [ ] 13.2 **Locked builds.** For apps with lockfile support, commit the lockfile and use a frozen install in CI. DONE WHEN a clean build accepts a reviewed matching manifest and lockfile, rejects a mismatch and rewrites neither.
- [ ] 13.3 **New versions.** Review dependency updates and restrict installation scripts to what the build needs. Allow a prompt path for urgent fixes. DONE WHEN the project documents update timing and tests the build with only approved scripts.
- [ ] 13.4 **New packages.** Check identity, maintenance, provenance and need with the owner before adding a package. DONE WHEN each addition has a recorded source, reviewer, purpose and maintenance assessment.
- [ ] 13.5 **Build steps.** Lock GitHub Actions dependencies with a workflow dependency lockfile, or pin third-party actions to full commit IDs where no lockfile is used. Pin reusable workflows to full commit IDs in both cases. Default to minimal permissions and keep secrets and privileged jobs away from untrusted code. DONE WHEN a workflow review confirms the lockfile or pins, permissions and separation for each trigger.
- [ ] 13.6 **Main branch.** Ask the owner to require review and passing checks on protected branches. DONE WHEN a settings report confirms the applicable branch rules, required checks and any bypass rights. Avoid test pushes.
- [ ] 13.7 **Coding agents.** Keep agents away from live data and credentials. Treat issue, page and package content as untrusted. Review changes to agent rules like code. DONE WHEN workspace permissions and tool settings enforce these limits and a harmless fixture cannot trigger an unapproved action.
- [ ] 13.8 **Build provenance.** Trace deployed artefacts to reviewed source, dependency versions and an approved build identity. Verify the release before use. DONE WHEN a disposable release accepts the intended artefact and refuses an unapproved or unverifiable one.
- [ ] 13.9 **Package sources.** Configure each package manager to fetch from the expected registries only, and bind private package names or scopes to the private registry. DONE WHEN a clean install resolves every private package from the private registry, and a same-named package planted on a simulated public registry is not installed.
- [ ] 13.10 **Base images.** For container builds, use a minimal base image and pin it by digest. Move the pin, rebuild and redeploy on a recorded schedule and when the base image gets a security fix. DONE WHEN every base image reference carries a digest, the built image holds no build tools the running app does not need, and a test build pinned to a digest the publisher has since replaced is flagged for update.

## Task 14 of 16: AI features and tools

START: only if the app calls an AI model, or offers tools to one, such as an MCP server.

GOAL: text that the model reads can't make it do what its user may not do.

- [ ] 14.1 **Text from outside.** Keep retrieved text separate from instructions. Restrict actions outside the model. DONE WHEN a harmless test instruction in a document or customer name cannot cause a tool call beyond the user's approved task.
- [ ] 14.2 **Rights.** Each tool checks on the server who is asking and for which record, on every call. What the model says is never a permission. DONE WHEN each tool accepts an authorised test record and refuses a record outside the actor's scope.
- [ ] 14.3 **Few tools.** Give each job only the tools it needs. Separate untrusted browsing from actions that change accounts, payments or contact details. DONE WHEN the tool inventory and a denied-call test confirm the boundary.
- [ ] 14.4 **Big steps.** Require approval outside the model for sensitive actions. Tie approval to the actor, action, target and relevant values. DONE WHEN missing, expired, reused or changed approvals cause no action and one valid approval permits only the intended operation.
- [ ] 14.5 **What comes out.** Validate model output against the expected schema and apply the same encoding and permission checks as for other input. DONE WHEN unexpected fields are rejected and test markup stays text when rendered.
- [ ] 14.6 **Secrets and people.** Send only permitted data needed for the task. Omit secrets and unrelated records. DONE WHEN local assertions on synthetic requests confirm excluded fields are absent without printing prompts or responses.
- [ ] 14.7 **Record and cap.** Record the actor, tool, outcome and a safe reference. Enforce request and spending limits. DONE WHEN an allowed action can be traced and further calls at the cap are refused before a mock provider incurs cost.

## Task 15 of 16: Errors, logs and personal data

START: always.

GOAL: errors tell strangers nothing, logs tell the owner enough, and people's data is kept no longer than promised.

- [ ] 15.1 **Error pages.** Return a plain message and safe reference for failures. DONE WHEN a simulated error under production-like settings reveals no internals and its reference finds the corresponding redacted test log.
- [ ] 15.2 **When a check fails.** Refuse protected operations when their permission or verification checks fail. DONE WHEN a simulated timeout causes no protected read or write and returns a safe explanation.
- [ ] 15.3 **What to log.** Record sign-in outcomes, denied access, changes to rights or sensitive details, exports and administrative or tool actions. DONE WHEN test events identify actor, action, time and outcome without sensitive values, and ordinary users cannot alter the log.
- [ ] 15.4 **What never to log.** Exclude passwords, codes, private keys, session IDs, payment details and unnecessary personal data from logs, traces and error reports. DONE WHEN synthetic markers are absent from all captured outputs after success and failure.
- [ ] 15.5 **Alerts.** Route unusual sign-in failures, error spikes, failed backups and new administrator events to an assigned responder. DONE WHEN a simulated event for each applicable rule reaches a test receiver and the owner confirms the real routing.
- [ ] 15.6 **Less data.** Document each type of personal data, its purpose, retention period and deletion owner. Flag unnecessary data for review. DONE WHEN a controlled-clock test removes expired synthetic records and preserves records still required by policy.
- [ ] 15.7 **Leaving.** Review applicable export, closure and third-party flows against the approved privacy and retention policies. Refer jurisdictional questions to the owner’s adviser. DONE WHEN a test export contains only the user's permitted data, closure ends access and retention exceptions and downstream handling match documented policy.
- [ ] 15.8 **Log integrity and access.** Restrict log viewing and deletion, encode event fields for their destination and bound their retention. DONE WHEN a synthetic multiline value stays within one event, an ordinary user cannot read or change it and expiry follows policy.

## Task 16 of 16: The owner's own accounts and a bad day

START: always. The owner performs these steps. The agent prepares a private list and changes no accounts or services.

GOAL: protect the accounts that control the app and rehearse the first hour of incident response.

- [ ] 16.1 **Second factor.** The owner checks multifactor protection and independent recovery options for registrar, DNS, code, cloud, payments, email and AI providers. DONE WHEN the owner confirms each applicable account and safe recovery storage without sharing codes.
- [ ] 16.2 **Who has access.** The owner reviews people, service accounts, apps and tokens, then removes obsolete access. DONE WHEN a dated review covers each service, unresolved decisions and the next review date.
- [ ] 16.3 **The domain.** Check automatic renewal, transfer lock and a recovery mailbox independent of the domain. DONE WHEN the owner confirms all three settings and the renewal date.
- [ ] 16.4 **Reporting a problem.** The owner publishes `/.well-known/security.txt` over HTTPS with valid `Contact` and `Expires` fields and maintains the reporting channel. DONE WHEN the owner confirms the file is current, the contact works and a renewal reminder exists.
- [ ] 16.5 **The first hour.** Prepare a private first-hour guide covering containment, evidence preservation, credential replacement, session revocation, rollback, restore and notification. DONE WHEN another person has walked through a simulated incident and recorded unresolved steps.
- [ ] 16.6 **Again.** Repeat the audit after major changes and schedule a periodic review, for example twice a year. Plan an independent assessment before high-risk launches. DONE WHEN the owner records the next date, responsible person and triggers for an earlier review.
- [ ] 16.7 **Organisation ownership.** The owner checks that each critical account belongs to the organisation, with a contact address the organisation controls that reaches more than one person, and a payment method that cannot lapse unnoticed. DONE WHEN the owner confirms for each account in the private list its holder, contact mailbox, payment expiry and who is warned before it lapses, and no account depends on one person's private login.
- [ ] 16.8 **When someone leaves.** The owner keeps a leaver procedure that removes the person's access to each listed service, rotates shared secrets they could read and transfers what they own. DONE WHEN the owner has walked the procedure for the most recent leaver or a test identity and confirms no remaining login, token, known shared secret or sole ownership, with the date recorded.
- [ ] 16.9 **Second person.** The owner names a second trusted person who can reach each critical account through their own login or a sealed recovery route. DONE WHEN the owner confirms the second person has signed in to, or completed the recovery route for, each account in the private list without the owner's credentials or device, and records the date.
