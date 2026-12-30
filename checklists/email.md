# Email delivery checklist

Review account, transactional and subscription email from trigger to delivery or suppression. Check the rules for the actual mailbox providers, sender domains and traffic levels.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use local capture or a dedicated simulator with synthetic recipients. Never send test mail to a real person, edit DNS, remove real suppressions or change live sending controls. Ask the owner for redacted configuration and delivery evidence.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 5: Inventory

START: when the app sends email.

GOAL: identify each message's purpose, route, owner and failure impact.

- [ ] 1.1 **Classes.** Prepare an email audit listing each trigger, purpose, recipient source, template and responsible team. DONE WHEN the inventory distinguishes account protection, transactional and promotional messages and flags mixed content.
- [ ] 1.2 **Sending paths.** Map services, visible sender domains, return paths, reply addresses, expected volumes and bounce handlers. DONE WHEN every active path has an owner and dated configuration evidence or a named gap.
- [ ] 1.3 **Priorities.** Classify every later item and rank lost account access, disclosure and duplicate financial messages first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 5: Identity and transport

START: for every sending service.

GOAL: confirm that recipients can attribute mail to the intended sender.

- [ ] 2.1 **Provider scope.** Record current provider rules, domain-level volume and message categories. Include subdomains when evaluating Gmail's bulk rules, and treat a domain that has ever reached the bulk level as a bulk sender. DONE WHEN a dated decision identifies applicable sender requirements and unknown volumes stay Unverified.
- [ ] 2.2 **Authentication.** Review redacted authentication results per sender. For personal Gmail, check SPF or DKIM for all senders, and SPF, DKIM and DMARC for bulk senders. DONE WHEN the relevant mechanisms pass on representative messages and direct bulk mail aligns its From domain with authenticated SPF or DKIM.
- [ ] 2.3 **Infrastructure.** Review provider-managed or self-hosted sending IPs, forward and reverse DNS, TLS and reputation evidence as applicable. DONE WHEN owner evidence covers each active route and any shared-IP responsibility is explicit.
- [ ] 2.4 **Header identity.** Set a recognisable sender and subject, a monitored reply route or clear alternative and a unique message identifier for each distinct message. DONE WHEN captured raw messages parse correctly and reply behaviour reaches the intended test inbox.
- [ ] 2.5 **Recipient isolation.** Resolve authorised recipients at send time, including queued and group messages. DONE WHEN one test user never sees another user's address or personalised content and a changed destination is handled by policy.
- [ ] 2.6 **DMARC policy and reports.** Check that each sending domain publishes one valid DMARC record with a policy and an aggregate report address that someone reads. Record the owner's decision on moving the policy from none towards quarantine or reject. DONE WHEN owner evidence or a DNS lookup shows one valid record per domain, a named owner has reviewed a recent aggregate report and the enforcement decision is dated.
- [ ] 2.7 **DKIM keys.** Check the length of every active DKIM signing key. DONE WHEN each selector in use has a key of at least 1024 bits and the owner has recorded a decision on moving any key shorter than 2048 bits.

## Task 3 of 5: Purpose and choice

START: for optional, promotional or subscription traffic.

GOAL: honour the recipient's current choice across all senders.

- [ ] 3.1 **Permission.** Check the approved purpose and evidence required for each list before enrolment or import. DONE WHEN a fixture missing required permission cannot enter the send queue and an allowed subscription works.
- [ ] 3.2 **Visible opt-out.** Provide a clear, accessible body link for applicable subscriptions and identify what it stops. DONE WHEN a synthetic user can opt out without unrelated steps and sees accurate confirmation.
- [ ] 3.3 **One-click headers.** For applicable traffic including Gmail bulk marketing and subscribed mail, implement RFC 8058 with HTTPS, the required POST header and DKIM coverage of both list headers. DONE WHEN a captured message passes header inspection, the scoped POST works without login and a preview GET leaves the choice unchanged.
- [ ] 3.4 **Suppression propagation.** Apply preference changes before dispatch and synchronise affected lists and providers within the applicable deadline. Gmail and Yahoo expect unsubscribes to be honoured within two days. DONE WHEN an already queued promotion is suppressed on opt-out, a test opt-out reaches every list and provider copy within the recorded deadline, a repeat request is safe and authorised recovery mail remains separate.

## Task 4 of 5: Content and private links

START: for templated messages.

GOAL: keep critical instructions understandable and safe outside the app.

- [ ] 4.1 **Template completeness.** Render every supported template with missing optional fields, long names, special characters and localised amounts and dates. DONE WHEN no raw placeholder appears and variable text cannot change markup or headers.
- [ ] 4.2 **Readable alternatives.** Test the HTML and plain-text alternatives provided by the service with images off and at phone width. DONE WHEN the purpose, amount where relevant, action and fallback are available without images and both versions agree.
- [ ] 4.3 **Action links.** Build sensitive links from approved HTTPS origins, with limited scope, validity and safe handling of preview requests. DONE WHEN valid, expired, reused and wrong-account fixtures behave as intended and sensitive values stay out of tracking and logs.
- [ ] 4.4 **Durable events.** Queue after a committed change, deduplicate the intended business event and recheck time-sensitive content. DONE WHEN a rolled-back event sends nothing, retrying a worker produces one intended delivery and stale codes are withheld.

## Task 5 of 5: Delivery and recovery

START: as soon as a provider handles delivery.

GOAL: recognise problems before retrying or resending.

- [ ] 5.1 **Outcome states.** Separate queued, provider accepted, delivered to a recipient server, delayed, bounced and complained states. DONE WHEN simulated events update the right message without claiming the recipient read it.
- [ ] 5.2 **Transient and permanent failures.** Classify provider results and bound retries. Respect provider-managed retries. DONE WHEN a temporary failure recovers within the budget and an irreversible address failure stops blind retries.
- [ ] 5.3 **Complaints and bounces.** Route verified provider events into suppression and investigation paths. DONE WHEN a simulated hard bounce or complaint updates the correct scope once and prevents disallowed future delivery.
- [ ] 5.4 **Observability.** Track queue age, delivery delays, complaints, bounces and critical failures by message class with redacted identifiers. DONE WHEN a simulated failure reaches a test responder and a delayed recovery email can be traced without its contents.
- [ ] 5.5 **Release rehearsal.** Capture a successful message, a bounce and a complaint. Recheck the audit after sender or template changes. DONE WHEN fixtures pass, unresolved production evidence remains explicit and no test goes to a real inbox.
- [ ] 5.6 **Spam complaint rate.** Ask the owner for the user-reported spam rate of each sending domain from the mailbox providers' sender tools, such as Gmail Postmaster Tools. Compare it with each provider's limit: for Gmail stay below 0.1% and never reach 0.3%, and for Yahoo stay below 0.3%. DONE WHEN dated owner evidence shows each domain's rate against those limits, a simulated rise warns a test responder before 0.3% and missing evidence stays Unverified.
- [ ] 5.7 **Volume changes.** Before using a new sender domain, sending address or message format, or sending a much larger campaign, plan a gradual increase with a stop condition. Record the owner's decision on the schedule. DONE WHEN the plan states the starting volume, the steps and the deferral or bounce level that pauses sending, and a simulated run of temporary rejections lowers the send rate instead of retrying at full speed.
