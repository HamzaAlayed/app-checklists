# Launch checklist

Prepare a website or web app for its first users, make the launch decision and follow up in the first week.

## How to work

1. Start with task 1. Produce only the audit. Show up to three priority findings, then the full table. Ask the owner which tasks to do and wait before making changes.
2. Follow the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs. Note any conflicts. Each START line tells you when a task applies.
3. Record the date, revision and environment. Give every item from task 2 onwards one row with its number, location, status, evidence or reason, and next step. A confirmed failure takes priority over missing evidence.
4. Open one pull request per approved implementation task. Repeat the relevant checks and update the audit. Tick only Verified items. Don't merge or deploy without the owner's approval.
5. Use isolated test systems, test accounts and made-up data. Keep credentials, personal data and sensitive findings out of shared reports and version control. Use private, redacted evidence for owner-only checks.
6. Leave account changes, DNS, payments, legal decisions, outreach and public access to the owner. Use private test receivers only. Never contact users or publish during a review. Ask before adding tracking, services or tools.
7. Use existing evidence for live checks. Run load, failure and restore exercises only on approved test copies with external calls blocked or simulated. Leave future checks Unverified until evidence exists.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 15: Audit first

START: always, before making changes.

GOAL: give the owner a clear decision to make and a list of risks to address.

- [ ] 1.1 **Launch scope.** Describe the release, intended users, countries, languages, launch window and first useful result. DONE WHEN the audit identifies the build, entry point, intended users, countries, languages, launch window, user steps and expected outcome.
- [ ] 1.2 **Priorities.** Assess every later item and rank blockers, follow-ups and optional improvements by likely harm. DONE WHEN each item has a row and each priority names the affected users, evidence and proposed owner.
- [ ] 1.3 **Go or no go.** Propose measurable conditions for starting, pausing and reversing the launch. DONE WHEN the audit names a decision maker and links each condition to a threshold, check and fallback.
- [ ] 1.4 **Service limits.** Map critical providers, account status, quotas, regional restrictions and fallback options. DONE WHEN each service has a contact and a comparison of expected peak demand with confirmed limits or an explicit gap.
- [ ] 1.5 **Launch window.** Check proposed dates against staffing, provider maintenance and conflicting changes. DONE WHEN the audit lists time zones, coverage gaps, proposed change restrictions and tasks for the owner to choose.

## Task 2 of 15: First visit

START: for each journey offered at launch.

GOAL: help a new visitor reach the intended result without assistance.

- [ ] 2.1 **Fresh start.** Use clean sessions or new test accounts on supported phones and computers. DONE WHEN each run reaches the result in 1.1 without privileged access or preloaded data.
- [ ] 2.2 **Independent users.** Review the owner's usability findings from first-time users who agreed to participate. DONE WHEN participants complete the agreed tasks without coaching and any remaining friction has a follow-up.
- [ ] 2.3 **Languages.** Try each launch language, including messages, forms, dates and right-to-left text where applicable. DONE WHEN the path stays readable in the intended language and saves and displays local input correctly.
- [ ] 2.4 **First impression.** Review how new visitors describe the offer and the next step before receiving hints. DONE WHEN their observations match the intended audience, outcome and starting action in the brief.
- [ ] 2.5 **Recovery steps.** Try empty data, invalid input, a lost connection and a missing page. DONE WHEN each case offers a working next step and retrying a submission causes no duplicate result.
- [ ] 2.6 **Test content.** Inspect the candidate's public pages, seed settings and initial access list. DONE WHEN the release contains approved content and no active test accounts, invented reviews or placeholder links.
- [ ] 2.7 **Accessible journey.** Repeat the critical path by keyboard, at increased zoom and with a screen reader. DONE WHEN users can find controls, recover from errors and recognise success in every recorded run.

## Task 3 of 15: Domains and addresses

START: when the release has a web address.

GOAL: send users to the right site and keep private environments restricted.

- [ ] 3.1 **Domain renewal.** Have the owner verify registrar access, multifactor protection, recovery contacts, renewal method and expiry reminders. DONE WHEN dated owner evidence confirms account protection, working reminders and who can renew and recover each domain.
- [ ] 3.2 **Public addresses.** Check DNS, HTTPS, certificate names and renewal for each advertised hostname and redirect alias. DONE WHEN each entry URL reaches the intended secure page without a loop or certificate error and renewal is monitored.
- [ ] 3.3 **Private environments.** Review staging, previews and retired sites from a signed-out session. DONE WHEN private pages and files require permission, and retired addresses redirect safely or no longer serve content.
- [ ] 3.4 **DNS changes.** For a DNS move, compare existing and planned records, cache lifetimes and rollback steps. DONE WHEN the owner confirms web, mail, verification and any DNSSEC records are accounted for, with checks during propagation.
- [ ] 3.5 **Certificate authority records.** Query CAA records for each launch hostname and its parent domain, following aliases. Compare them with the certificate authority that the host and any CDN use for issue and renewal. DONE WHEN each existing CAA set authorises every authority in use, including for wildcards, and for names with no CAA set the owner records whether to publish one.
- [ ] 3.6 **DNS resilience.** Query the name servers and cache lifetimes for each launch domain. Check that the name servers do not all depend on one network or site, and that each lifetime suits how fast that record may need to change. DONE WHEN every listed name server answers authoritatively with matching records, provider or owner evidence shows the servers are on separate networks and sites, and the cache lifetime of each launch record has a recorded reason.

## Task 4 of 15: Email delivery

START: if the service sends email.

GOAL: deliver expected messages and respect recipient preferences.

- [ ] 4.1 **Sender authentication.** Check each sender against mailbox provider rules for SPF, DKIM, DMARC, DNS and TLS. DONE WHEN redacted headers and provider records show the required authentication, alignment, DNS and transport checks pass.
- [ ] 4.2 **Inbox checks.** Review owner-controlled test inboxes at common recipient providers for each important template. DONE WHEN messages arrive within their useful lifetime, display on mobile and open the intended trusted links.
- [ ] 4.3 **Production access.** Have the owner check verified senders, sandbox restrictions and sustained and burst limits. DONE WHEN provider evidence shows permission to send to intended recipients at the forecast rate and volume.
- [ ] 4.4 **Replies.** Check the reply path or an explicit alternative for unattended addresses. DONE WHEN a controlled test reaches the monitored support queue with enough context to respond.
- [ ] 4.5 **Unsubscribe.** Test the visible opt-out and any required one-click headers using a test subscription. DONE WHEN the body link works, any required one-click POST succeeds without sign-in and further sends respect the applicable deadline.
- [ ] 4.6 **Delivery failures.** Simulate a permanent bounce and a spam complaint. DONE WHEN the correct address is suppressed under provider policy and failed deliveries are visible to support.

## Task 5 of 15: Backups

START: when losing stored state would affect users or the business.

GOAL: prove that the launch data can be recovered on time.

- [ ] 5.1 **Backup coverage.** Compare database, file and configuration backups with agreed data loss and retention limits. DONE WHEN protected copies survive loss of the primary system and the latest recovery point meets the target for each store.
- [ ] 5.2 **Restore rehearsal.** Restore an isolated test backup with known records and files. DONE WHEN the app reads consistent data and completes the main path within the recovery time and data loss targets.
- [ ] 5.3 **Missed backups.** Simulate a failed job and a missing scheduled run. DONE WHEN both conditions reach the designated test channel in time to protect the agreed recovery point.
- [ ] 5.4 **Recovery owner.** Check the recovery procedure and access with the responsible operator and backup contact. DONE WHEN an authorised responder can find the instructions and obtain the required test permissions during each support window.

## Task 6 of 15: Monitoring at launch

START: for all launches.

GOAL: spot failures in the first user journeys and route them to a responder.

- [ ] 6.1 **Error reports.** Trigger controlled browser and server errors where those layers exist. DONE WHEN reports identify the release and failed operation without credentials, personal details or submitted content.
- [ ] 6.2 **External checks.** From outside the app, check an entry page and a safe result that depends on a working service. DONE WHEN a simulated outage and recovery change the monitor state and deliver the expected test alert.
- [ ] 6.3 **Background work.** Pause a scheduled task or queue consumer in a test system. DONE WHEN a missed completion or excessive wait triggers the correct alert, which clears after catch-up.
- [ ] 6.4 **Remaining capacity.** Review storage, memory, worker and provider limits against launch demand. DONE WHEN a test warning arrives with enough time to complete the planned response before exhaustion.
- [ ] 6.5 **Alert routing.** Review urgent alerts with the launch responder and test the escalation path privately. DONE WHEN each urgent alert identifies impact, next action and fallback recipient, and routine notices stay out of the urgent channel.

## Task 7 of 15: Traffic and costs

START: when the launch can change demand.

GOAL: keep critical operations available within the project's limits.

- [ ] 7.1 **Demand estimate.** Estimate normal and burst traffic by journey, request rate, concurrency and duration. DONE WHEN the forecast records assumptions, dependencies and a credible high-demand scenario.
- [ ] 7.2 **Load rehearsal.** Set stop conditions, then test forecast demand with realistic synthetic data. DONE WHEN error rate and response time meet agreed targets, capacity margins are recorded and queues drain afterwards.
- [ ] 7.3 **Usage limits.** Try normal and excessive use of expensive or abuse-prone actions in isolation. DONE WHEN normal users succeed, excessive work is bounded and the effect on other users is recorded.
- [ ] 7.4 **Overload response.** Simulate a busy dependency and repeated submissions. DONE WHEN users see an accurate status, retries have a limit and delays, and one intended action has at most one effect.
- [ ] 7.5 **Optional work.** Rehearse disabling an expensive optional feature during a spike. DONE WHEN the main path still works, operators can restore the feature and no accepted work disappears.
- [ ] 7.6 **Spending controls.** Compare peak costs with available caps, quotas and alerts for metered services. DONE WHEN the plan records which limits stop usage, who receives warnings and how to reduce uncapped spend.

## Task 8 of 15: Deployment and reversal

START: for every launch.

GOAL: rehearse the rollout and choose a safe fallback.

- [ ] 8.1 **Release procedure.** Follow the release instructions in an isolated environment. DONE WHEN an authorised operator can reproduce the release from a named build and verify the running version.
- [ ] 8.2 **Fallback.** Rehearse the previous version, a safe holding page or another approved recovery path for a first release. DONE WHEN the fallback restores the agreed service state within the target time and protects writes.
- [ ] 8.3 **Data compatibility.** If storage changes, exercise reads and writes across supported versions and recovery steps. DONE WHEN new records survive the rehearsal and each version in the recovery plan handles them correctly.
- [ ] 8.4 **Rollout stages.** Choose the first audience and conditions for expanding access or stopping. DONE WHEN each stage has an owner, observation period, health criteria and tested pause mechanism.
- [ ] 8.5 **Production secrets.** Review secret storage, environment boundaries and scan results for history, client bundles and logs. DONE WHEN secret values stay in authorised systems, exposed credentials no longer work and the owner has investigated any exposure.
- [ ] 8.6 **Production settings.** Check hosts, sign-in callbacks, webhooks, debug settings and scheduled work in the release configuration. DONE WHEN each integration uses its intended environment, debug mode is off and scheduled actions run only as intended.

## Task 9 of 15: Trust and safety

START: for the launch markets and features in scope.

GOAL: check that public commitments and access controls match the service.

- [ ] 9.1 **Privacy information.** Compare approved notices with actual data collection, purposes, recipients, retention and contact routes. DONE WHEN the owner confirms market-specific review and users can find the current notice when data is collected.
- [ ] 9.2 **Terms and policies.** Check applicable terms, acceptable use, pricing, renewal, cancellation and refund language with the owner. DONE WHEN the reviewed versions match checkout and product behaviour and are available before commitment.
- [ ] 9.3 **Tracking choices.** Test a fresh visit, rejection, acceptance and withdrawal where consent is required. DONE WHEN network requests and storage show covered tracking starts only after consent and stops on withdrawal.
- [ ] 9.4 **Business contact.** Verify required identity details and contact links in each launch market. DONE WHEN the owner confirms the disclosures and a controlled inquiry reaches the stated destination.
- [ ] 9.5 **Security review.** Review evidence for sign-in, account recovery, permissions, private data and exposed configuration. DONE WHEN applicable tests passed, launch blockers are resolved and remaining risks have documented decisions and owners.

## Task 10 of 15: Payments

START: when users can pay.

GOAL: confirm provider readiness and follow money and access through a test purchase.

- [ ] 10.1 **Provider readiness.** Have the owner check verification, charge and payout capabilities, settlement settings and outstanding requests. DONE WHEN provider evidence shows required capabilities are active with no blocking restrictions.
- [ ] 10.2 **Test purchase and refund.** Use the provider's sandbox to exercise success, decline and refund. DONE WHEN amounts, order state, receipt and access follow policy in each case, with no real charge or message.
- [ ] 10.3 **Prices and promises.** Compare representative offers across the site, checkout, receipt and terms. DONE WHEN currency, applicable taxes, fees, discounts, renewal dates and totals agree for each case.
- [ ] 10.4 **Payment notifications.** Review live endpoint configuration privately and simulate signed, invalid, repeated and delayed events in test mode. DONE WHEN only valid events affect orders, each benefit is granted once and the final state matches the provider.

## Task 11 of 15: Discovery and measurement

START: when pages are public, shared or measured.

GOAL: check what visitors and search engines can see and what the app records.

- [ ] 11.1 **Search visibility.** Check intended indexable routes, crawler access, response codes, canonical URLs and any sitemap. DONE WHEN routes intended for search serve indexable content, canonical URLs and any sitemap agree, and private routes stay protected.
- [ ] 11.2 **Link previews.** Inspect public sharing metadata and previews for key pages in supported channels. DONE WHEN title, URL, description and image identify the intended public page without revealing private information.
- [ ] 11.3 **Site icons.** Check icons in supported browsers and installation modes. DONE WHEN the intended icon loads at each supported size and is recognisable in the browser or launcher.
- [ ] 11.4 **Launch events.** Use approved analytics in test mode to trace entry, sign-up and the first result where measured. DONE WHEN each intended event appears once with the correct source when available and respects tracking choices.

## Task 12 of 15: Support readiness

START: when people will use the service.

GOAL: route requests for help and prepare for interruptions.

- [ ] 12.1 **Help route.** Follow the help link from the app and from a signed-out state. DONE WHEN a sample request reaches a monitored queue and the user sees the expected response time.
- [ ] 12.2 **Common questions.** Check responses for likely topics including price, data use, limits and known issues. DONE WHEN answers match current behaviour and link to working self-service or escalation routes.
- [ ] 12.3 **Incident messages.** Prepare investigation, disruption and recovery drafts in a location independent of the app. DONE WHEN responders can find the drafts during an outage and identify impact, workaround, update time and approval route.
- [ ] 12.4 **Launch coverage.** Check who monitors support and service health through the launch window. DONE WHEN the schedule covers promised hours, handoffs and escalation when the first responder is unavailable.

## Task 13 of 15: Announcements

START: when the owner plans a pilot or public outreach.

GOAL: prepare accurate messages for audiences the owner may contact.

- [ ] 13.1 **Pilot feedback.** Review the owner's limited release with intended users where a pilot is planned. DONE WHEN the review links feedback to fixes, deferrals and a decision on wider access.
- [ ] 13.2 **Channels.** Check where the intended audience looks for this service and review current posting rules. DONE WHEN each proposed channel has an audience reason, applicable rules and a responsible publisher.
- [ ] 13.3 **Announcement drafts.** Prepare channel-specific copy describing the audience, benefit, limitations and next step. DONE WHEN the owner approves each draft and confirms its destination link works.
- [ ] 13.4 **Claims and endorsements.** Check statistics, testimonials, incentives and requests for votes against evidence and channel rules. DONE WHEN claims are substantiated, endorsements are authorised, material connections are disclosed as required and prohibited requests are absent.
- [ ] 13.5 **Mailing audience.** Have the owner check permission records and suppression rules without sharing the list. DONE WHEN a dry run selects only intended opt-in recipients and excludes withdrawals, complaints and suppressed addresses.

## Task 14 of 15: Launch day

START: when the owner reaches the launch window.

GOAL: make a recorded decision and catch regressions during rollout.

- [ ] 14.1 **Final decision.** Review each launch gate, recent backups where needed, active alerts and a fresh main-path result. DONE WHEN the decision maker records the time, evidence and decision, and any unresolved blocker puts the launch on hold.
- [ ] 14.2 **Change control.** Review changes during the agreed launch window. DONE WHEN each change has a reason, approval, build identifier and recovery plan consistent with the agreed restrictions.
- [ ] 14.3 **Support response.** Review launch requests against the promised response target. DONE WHEN each request has a timely response or escalation under the agreed support policy.
- [ ] 14.4 **Launch log.** Record decisions, rollout times, observations, incidents and questions without personal details. DONE WHEN the timeline links each significant event to an action and owner.
- [ ] 14.5 **Live verification.** Review authorised read-only smoke checks and health data after each stage. DONE WHEN the expected version serves the main route and the owner records whether to continue, pause or recover against the thresholds.

## Task 15 of 15: First week

START: after users gain access.

GOAL: learn from the first users and hand the service over to ongoing support.

- [ ] 15.1 **Reported problems.** Review the support queue and the owner's follow-up decisions. DONE WHEN each report has an owner, severity, decision and response where appropriate, and claimed fixes have passed a retest.
- [ ] 15.2 **Journey results.** Compare eligible starts, completions and returns using approved aggregate data. DONE WHEN the review shows counts, denominators, observation windows and drop-offs, with limitations stated.
- [ ] 15.3 **Channel results.** If attribution is available, compare results for similar audiences and observation periods. DONE WHEN the owner records missing sources, sample limitations and which decisions the evidence supports.
- [ ] 15.4 **Temporary changes.** Review extra permissions, flags, debug settings and temporary limits. DONE WHEN unneeded exceptions are removed and retained exceptions have a reason, owner and review date.
- [ ] 15.5 **Next launch.** Review lessons, operating ownership and conditions for any further rollout. DONE WHEN the owner records follow-up actions, due dates and a decision to proceed, wait or stop.
