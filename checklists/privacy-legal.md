# Privacy and legal pages checklist

Map personal data, test the choices people have and prepare notices and terms for professional review. This is an engineering audit. Applicable laws, exemptions and final wording need qualified review for the actual markets and services.

## How to work

1. Start with task 1. Produce only a private audit. Give the owner up to three priority findings and the full table. Ask which tasks to start and wait for their answer.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Follow them and note conflicts. Use each START line to decide what applies.
3. Record the date, revision and environment. Give every later item one status, location, evidence or reason, and next step. A confirmed failure takes priority over missing evidence.
4. Use isolated test accounts, synthetic data, mock recipients and redacted settings. Never export, send or delete real personal data to test a check. Keep identifiers, secrets, legal advice and sensitive evidence out of repositories and reports.
5. Flag questions for the owner and counsel. Mark unresolved legal scope Unverified unless a specific failure is already clear. Label drafts as pending review, use original wording and publish nothing. Never sign, accept terms, contact a person or notify an authority on the owner's behalf.
6. For each approved implementation task, open one pull request, repeat the checks and update the audit. Tick only Verified items. Obtain separate approval for any merge or deployment.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 16: A map of the data

START: always, before changing code, text or settings.

GOAL: show what information the app handles, whose it is and why.

- [ ] 1.1 **Audit file.** Keep the data map in a restricted audit file. Map each flow by people affected, fields, source, purpose, systems, access, recipients and retention. DONE WHEN every collection point leads to a documented destination or a named gap.
- [ ] 1.2 **Hidden places.** Check schemas, settings and synthetic traces for logs, backups, support, mail, exports, test copies, analytics and error reports. DONE WHEN each location has a finding or a reason it could not be checked.
- [ ] 1.3 **Indirect sources.** Trace information from referrals, uploads, public sources, imports and inferred profiles. DONE WHEN the audit identifies affected groups and sources, including people who never signed up.
- [ ] 1.4 **Markets and roles.** List establishments, markets served, monitoring, sectors, audiences and each party's role. Use existing evidence without collecting new location data. DONE WHEN the owner can route each scenario for jurisdiction and threshold review.
- [ ] 1.5 **Questions for the lawyer.** For each unresolved duty, document the facts, market, decision needed, responsible reviewer and release impact. DONE WHEN the owner can distinguish confirmed scope from outstanding questions.
- [ ] 1.6 **Priorities.** Classify every later item and prioritise unexpected collection, exposed data, missed deadlines and inaccessible rights. DONE WHEN all numbers, including skipped ones, appear once and priorities point to tasks for the owner.

## Task 2 of 16: Keep less

START: when the app collects, infers or stores personal data.

GOAL: limit data to justified uses and appropriate defaults.

- [ ] 2.1 **Each field.** Map required and optional inputs to a necessary purpose. DONE WHEN the app omits unjustified fields and skipping optional ones leaves unrelated features available.
- [ ] 2.2 **New purposes.** Assess compatibility, legal grounds, notices and any fresh permission before reusing data. DONE WHEN a proposed secondary use stays off until the required decisions and safeguards are recorded.
- [ ] 2.3 **Data precision.** Reduce precision where it is unnecessary, including dates, location and identifiers. DONE WHEN a synthetic request carries only the detail needed for the feature.
- [ ] 2.4 **Unused data.** Find abandoned fields, tables, reports and exports. DONE WHEN each has a documented retention reason or a safe disposal plan with a responsible owner.
- [ ] 2.5 **Legal basis by use.** Record the legal basis approved for each purpose. Include any required balancing test or additional condition. DONE WHEN the record links each use to its justification and the notice reflects it.
- [ ] 2.6 **Private defaults.** Check initial visibility, permissions, discovery and optional sharing. DONE WHEN a new account shares data only with the approved audience and rejecting optional features leaves unrelated settings private.
- [ ] 2.7 **Impact review.** Screen planned processing for risk before release. DONE WHEN required assessments cover necessity, alternatives, harms, mitigations and any prior consultation, with unresolved high risks escalated.

## Task 3 of 16: The privacy page

START: where personal data may be collected directly or indirectly.

GOAL: tell people what happens in time to make an informed choice.

- [ ] 3.1 **What to include.** Check identity, contacts, purposes, grounds, data categories, recipients, transfers, retention, required fields, rights, complaints and significant automated decisions. DONE WHEN all applicable disclosures and exceptions are mapped to reviewed text.
- [ ] 3.2 **Accuracy.** Compare claims with the data map, code, active configuration and synthetic traffic. DONE WHEN each claim has evidence and every reportable flow has an accurate disclosure.
- [ ] 3.3 **Data from elsewhere.** State categories and sources and plan notice timing, including exceptions. DONE WHEN simulated imports trigger notice by the applicable deadline or a reviewed exception is documented.
- [ ] 3.4 **Plain language.** Put key uses, choices and consequences first, with detail easy to reach. DONE WHEN a reviewer can locate the reason for a sample field, its recipients and how to exercise a right.
- [ ] 3.5 **Languages.** Check required languages and accessible formats for the audience. DONE WHEN each supported version matches the reviewed purposes, choices and contact routes.
- [ ] 3.6 **Where it appears.** Make the notice easy to reach without signing in and provide relevant information at collection. DONE WHEN a first-time visitor can read it before submitting data or triggering an optional use.
- [ ] 3.7 **Versions.** Retain dated versions and track changes in purpose, recipients and rights. DONE WHEN a reviewer can recover the version shown on a sample date and verify the required change notice.
- [ ] 3.8 **Store disclosures.** For distributed apps, check store privacy declarations, SDK behaviour and platform permission prompts. DONE WHEN every applicable store answer matches a tested build, including third-party collection.

## Task 4 of 16: The terms page

START: when the service offers contractual terms, accounts, subscriptions or sales.

GOAL: make commitments visible before acceptance and traceable afterwards.

- [ ] 4.1 **Coverage.** Check contracting entity, service, limits, charges, renewal, ending, refunds, usage rules, ownership, liability, dispute routes and governing law. DONE WHEN a reviewed coverage list maps to text or a reason for exclusion.
- [ ] 4.2 **Fits the app.** Compare limits, trials, pricing, delivery, cancellation and remedies across the offer, checkout and terms. DONE WHEN a test transaction follows the commitments shown to that buyer.
- [ ] 4.3 **Fair terms.** Flag unexpected restrictions, unilateral changes, penalties and rights waivers for review. DONE WHEN the reviewer records a decision for each clause and approved material limits appear at the point of choice.
- [ ] 4.4 **Real agreement.** Display the applicable version before acceptance. Separate contract agreement, optional marketing and any explicit renewal choice. DONE WHEN declining an optional use leaves the contract path intact and required acceptance records the action, version and time.
- [ ] 4.5 **Changes.** Check the approved notice, effective date and any renewed agreement or exit rights for material changes. DONE WHEN a staged revision follows those rules for existing and new customers.
- [ ] 4.6 **Legal review.** Have qualified counsel review the affected markets, versions and unresolved clauses. DONE WHEN the private record identifies scope, date, reviewer role and resolved release conditions without publishing advice.

## Task 5 of 16: Cookies, trackers and preferences

START: when the app stores or reads device data, measures use, shares identifiers or supports privacy choices.

GOAL: honour each choice before collection and after it changes.

- [ ] 5.1 **Inventory.** Trace cookies, local storage, device identifiers, pixels, embedded content, SDKs and server forwarding. DONE WHEN clean and returning test sessions map each item to its operator, purpose, recipients and lifetime.
- [ ] 5.2 **Exemptions.** Have each purpose and market classified for consent, notice, opt-out or exemption. DONE WHEN every pre-choice use has a specific reviewed justification and configuration evidence.
- [ ] 5.3 **Prior consent.** Block uses that need consent until the relevant choice. DONE WHEN no such storage, request or forwarded event occurs on arrival, after refusal or when the person ignores the prompt or the consent service fails.
- [ ] 5.4 **Equal choices.** Make accepting, declining and selecting purposes easy to find and use without preselected optional choices. DONE WHEN phone and keyboard tests show comparable effort and visibility for acceptance and refusal.
- [ ] 5.5 **Change your mind.** Provide a persistent settings route. Propagate withdrawal to affected tags and partners and handle existing identifiers as approved. DONE WHEN the affected activity stops in the current session, stays off after reload and the mock partner endpoint receives the withdrawal.
- [ ] 5.6 **When a banner is unnecessary.** If prior consent is unnecessary, check remaining notices and controls before omitting a prompt. DONE WHEN the reviewed scope matches actual network activity and required opt-outs stay available.
- [ ] 5.7 **Evidence of choice.** Record the choice, purpose, version, time and scope as needed without adding a tracking identifier. DONE WHEN selective agreement, refusal, expiry and withdrawal survive navigation and are honoured by affected services.
- [ ] 5.8 **Browser opt-outs.** Where applicable, honour recognised signals such as Global Privacy Control, including on first load. DONE WHEN signed-out and signed-in tests stop covered sales or sharing and downstream partners receive the right choice.
- [ ] 5.9 **Signal status.** Where a recognised opt-out signal applies, show the visitor whether it was processed, and show the same state in the privacy choices control. DONE WHEN a test browser sending the signal sees the opt-out shown as applied on first load, and a browser without the signal does not.

## Task 6 of 16: Messages to people

START: when the app sends email, texts, calls or other notifications.

GOAL: send appropriate messages and honour refusals.

- [ ] 6.1 **Two kinds.** Classify templates by purpose, channel, recipient and market, including messages that mix service and marketing content. DONE WHEN marketing restrictions apply to every template the approved rules treat as promotional.
- [ ] 6.2 **Marketing permission.** Check required opt-ins or documented exceptions by channel. Keep optional boxes empty and separate. DONE WHEN the sending rule can show the applicable evidence and blocks an ineligible recipient.
- [ ] 6.3 **Opt out.** Include the required sender details and a working channel-appropriate refusal route. DONE WHEN a synthetic opt-out reaches all sending lists by the applicable deadline without an unnecessary login or loss of essential notices.
- [ ] 6.4 **Imported lists.** Trace address source, authority to share and permission to use for this sender and purpose. DONE WHEN unproven entries are blocked and an import cannot silently restore suppressed contacts.
- [ ] 6.5 **Scheduled campaigns.** Recheck permission at delivery time across queued jobs and marketing providers. DONE WHEN an opt-out after scheduling prevents a later send once suppression takes effect, including retries.

## Task 7 of 16: When people ask about their data

START: whenever personal data may be held, including about non-users.

GOAL: recognise valid requests, answer safely and meet the applicable deadline.

- [ ] 7.1 **Intake.** Check that published contact routes and support procedures cover all required channels. DONE WHEN a synthetic request sent through each published route reaches the assigned owner with its original receipt date.
- [ ] 7.2 **Access and portability.** Separate a copy of personal data and related information from a request for portable data. DONE WHEN test responses cover each applicable source, required format and justified omission.
- [ ] 7.3 **Correction.** Trace inaccurate records to their authoritative source and affected recipients. DONE WHEN the test change reaches the required records and recipients, with reasons and a review route for exceptions.
- [ ] 7.4 **Identity and authority.** Use proportionate identity checks and validate representatives where needed. DONE WHEN a legitimate requester can proceed without unnecessary documents and an unverified third party cannot obtain a copy.
- [ ] 7.5 **Third-party information.** Review third-party information, protected material and redactions before release. DONE WHEN a mixed test record reveals only approved content and the rationale for withholding parts is recorded.
- [ ] 7.6 **Deadlines.** Record receipt, applicable clock, due date, extensions, response and outcome. DONE WHEN test cases around weekends and month ends produce the correct deadline and required extension notice.
- [ ] 7.7 **Objection and restriction.** Handle objections, restriction, marketing stops and applicable limits on sale, sharing, sensitive use, profiling or targeted ads. DONE WHEN each eligible test request changes the relevant processing and preserves unrelated services.
- [ ] 7.8 **Refusal and appeal.** Map partial denials, explanations, complaint routes and required appeals. DONE WHEN a mock denial reaches a reviewer and the response gives applicable reasons, options and dates.
- [ ] 7.9 **Safe delivery.** Protect exports in storage and transit and expire temporary copies. DONE WHEN the intended test recipient can retrieve the file and another account or an expired link cannot.
- [ ] 7.10 **No cost or penalty.** Check that making a request is free unless a reviewed exception applies, and that it changes price, service level or access only as the request itself requires. DONE WHEN test requests complete without payment and the test account keeps the same price, features and limits afterwards, or each difference maps to a reviewed exception.

## Task 8 of 16: Deleting data and accounts

START: when identifiable data can be held, including for people without accounts.

GOAL: remove what should go, protect what must remain and avoid unexpected billing.

- [ ] 8.1 **In the app.** Check account deletion entry points and required web routes. Explain the effect, timing and exceptions before confirmation. DONE WHEN each required route creates a test request for deletion and a deactivation alone cannot complete it.
- [ ] 8.2 **Everywhere.** Follow a test deletion through databases, files, search, caches, sessions, analytics and exports under your control. DONE WHEN remaining copies match documented restrictions and the deleted account cannot regain access.
- [ ] 8.3 **Backups.** Check backup expiry, restricted use and the handling of deletions on restore. DONE WHEN a synthetic restore reapplies deletions before service resumes and obsolete copies have a documented disposal path.
- [ ] 8.4 **Must stay.** Separate records covered by a legal hold, required retention or another reviewed exception. DONE WHEN each category has a reason, restricted access, expiry or review date and disposal procedure.
- [ ] 8.5 **Others who received it.** Determine which processors and other recipients need instructions or notification. DONE WHEN a simulated request traces each required contact, exception, failed delivery and follow-up.
- [ ] 8.6 **Proof.** Draft the response covering the outcome, what remains, why and any further options. DONE WHEN the test response reflects actual progress and unresolved failures cannot generate false completion notices.
- [ ] 8.7 **No account.** Support erasure requests for identifiable data such as guest orders, invitations and imported profiles. DONE WHEN a test non-user can request review without creating an account.
- [ ] 8.8 **Subscriptions.** Explain what account deletion does to active charges and how to stop any separate subscription. DONE WHEN a test subscriber can reach both processes and the final message accurately states any remaining billing.

## Task 9 of 16: Retention and disposal

START: whenever the app or its suppliers keep data.

GOAL: enforce a justified lifetime for each record and copy.

- [ ] 9.1 **A time for each.** Set a purpose, start event, duration or end condition, exceptions and owner for each category. DONE WHEN data stores, processors and published periods or criteria agree.
- [ ] 9.2 **Disposal.** Test scheduled or documented manual disposal in isolation. Include held, expired and current records. DONE WHEN a dry run predicts the right set and a repeatable test removes only eligible data and reports failures.
- [ ] 9.3 **Inactive accounts.** Decide how inactivity affects storage, advance notice and recovery. DONE WHEN a timed test covers a still-active account, an inactive one and a return during any grace period.
- [ ] 9.4 **Logs.** Limit diagnostic fields and apply retention to logs, tracing, monitoring and archives. DONE WHEN synthetic secrets and unnecessary identifiers stay out and aged entries expire as scheduled.
- [ ] 9.5 **De-identification.** Where records are kept in de-identified form, review linkage risk, retained keys and possible re-identification. DONE WHEN the reviewer records the assessment and linkable records retain applicable protections.

## Task 10 of 16: Companies that get the data

START: when third parties store, access or process information.

GOAL: understand who acts for whom, what crosses borders and how access ends.

- [ ] 10.1 **Vendor inventory.** Map vendors, SDKs, advisers and partners to data, purpose, role, locations and support access. DONE WHEN each observed recipient and contracted service is accounted for.
- [ ] 10.2 **Agreement.** Check role-specific contracts, instructions, safeguards, assistance, audit rights and incident terms. DONE WHEN the owner has dated evidence for each required arrangement and no required term is missing.
- [ ] 10.3 **Their suppliers.** Track subprocessors, permitted locations, required authorisations and change notices. DONE WHEN a mock supplier change reaches the responsible reviewer before the applicable objection deadline.
- [ ] 10.4 **Other countries.** Review transfer scope for hosting, remote access and onward sharing. DONE WHEN each covered flow has a current mechanism, necessary assessments and safeguards or a documented block.
- [ ] 10.5 **Send less.** Inspect synthetic requests, URLs, events, headers and support payloads. DONE WHEN each recipient gets only allowed fields and prohibited identifiers are removed before transmission.
- [ ] 10.6 **Leaving.** Plan access revocation, return or deletion, remaining copies and exceptions when a supplier leaves. DONE WHEN a simulated contract end removes access and records the required confirmation or scheduled expiry.
- [ ] 10.7 **Vendor review.** Check security evidence, incident contacts, rights assistance and retention capabilities before onboarding and after material changes. DONE WHEN a simulated request identifies the correct contact, response deadline and evidence for each safeguard.

## Task 11 of 16: AI and automated decisions

START: when models process personal information or interact with people, or rules make significant decisions.

GOAL: show people how automation is used and protect the information it handles.

- [ ] 11.1 **Disclosure.** Check where users encounter AI, generated media or other covered outputs. DONE WHEN the reviewed notices or labels appear accessibly at the applicable time, with any exceptions recorded.
- [ ] 11.2 **Provider use.** Trace prompts, files, outputs and feedback through model providers and logs. Verify retention, human review and training settings. DONE WHEN the notice matches the actual product tier, contract and tested configuration.
- [ ] 11.3 **Important decisions.** Identify fully automated decisions, profiling and human involvement. DONE WHEN the reviewer confirms scope, permitted grounds and safeguards and a test person can obtain any required explanation, meaningful review or challenge.
- [ ] 11.4 **Model data lifecycle.** Include prompt history, retrieved documents, search indexes, embeddings and training datasets in rights and retention reviews. DONE WHEN a synthetic correction or deletion reaches applicable copies and technical limits are escalated accurately.

## Task 12 of 16: Children and sensitive data

START: when children may use the service or the data needs heightened protection.

GOAL: identify who needs protection and apply the right safeguards first.

- [ ] 12.1 **Necessity.** Compare less intrusive ways to provide the feature, including local processing or reduced precision. DONE WHEN each sensitive field has a documented purpose and the selected alternative is justified.
- [ ] 12.2 **Prior review.** Check market-specific child, health, biometric, financial and other sensitive-data rules before introducing the use. DONE WHEN the reviewer records applicable conditions, restrictions and any required assessment for each category.
- [ ] 12.3 **Restricted access.** Test approved roles, encryption, access records, exports and support access with synthetic sensitive values. DONE WHEN unauthorised roles are blocked and permitted access is auditable without logging the contents.
- [ ] 12.4 **Age.** Assess the intended and actual audience, applicable age thresholds and proportionate age checks. DONE WHEN test age bands receive the required notices and protections without unnecessary identity collection.
- [ ] 12.5 **Parent and child choices.** Where required, verify parental authority, separate permissions, withdrawal and deletion routes. DONE WHEN test flows block unapproved collection or disclosure and honour later revocation.

## Task 13 of 16: What users post

START: when people upload or publish content or describe other people.

GOAL: make rules, reporting, review and remedies work in practice.

- [ ] 13.1 **Rules.** Check for clear published content limits, moderation methods and consequences in the relevant languages. DONE WHEN the posting flow links to the current rules and examples match actual handling.
- [ ] 13.2 **Report.** Offer a usable reporting route, including for affected non-members where required. DONE WHEN a synthetic report identifies the content, reaches the right queue and produces the expected acknowledgement.
- [ ] 13.3 **Act.** Assign review deadlines, urgent escalation, reasons and any complaint or appeal steps. DONE WHEN a simulated case reaches a documented decision and an eligible challenge can change the outcome.
- [ ] 13.4 **Content rights.** Explain who owns uploads, which permissions the service needs and how to raise a rights complaint. DONE WHEN upload text, licences and the tested complaint route match counsel's review.
- [ ] 13.5 **Wrong facts.** Let affected people report inaccuracies, including without an account. DONE WHEN a synthetic claim follows the applicable correction, moderation or dispute path with a reasoned outcome.
- [ ] 13.6 **Contact point.** Where platform rules apply, publish a direct electronic contact route for users that does not rely only on automated tools. DONE WHEN a signed-out visitor can find the route and a synthetic message reaches a named human queue.
- [ ] 13.7 **Adverts and ranking.** Where the service shows adverts or recommended content, label each advert, say who placed it and why this person sees it, and explain the main ranking parameters. Keep profiling-based adverts away from known minors and from sensitive data. DONE WHEN a test adult sees the label and reasons on each sampled advert, and a test minor account and a sensitive-data segment receive no profiled advert.
- [ ] 13.8 **Copyright agent.** Where the service hosts user uploads and serves the United States, record the owner's decision on designating a copyright agent. Check that the agent's contact details and a repeat-infringer policy are published. DONE WHEN the published details match the owner's record of the register entry and a synthetic notice to the test copy of that address reaches the rights queue.

## Task 14 of 16: When data is compromised

START: whenever the service or its suppliers handle personal data.

GOAL: contain a breach and reach the right decision-makers in time.

- [ ] 14.1 **Response plan.** Prepare offline contacts and steps for containment, evidence protection, continuity, assessment and notifications. DONE WHEN a simulation routes alerts to the correct test contacts for the owner, privacy lead and suppliers while the app is unavailable.
- [ ] 14.2 **First notes.** Record detection, awareness, timeline, affected records and people, likely consequences, containment and contact details. DONE WHEN a mock case tracks estimates, unknowns and updates without copying exposed data.
- [ ] 14.3 **Every case.** Keep a restricted incident record with risk analysis, actions and reasons for reporting or withholding notice. DONE WHEN both reportable and lower-risk examples have dated decisions and follow-up owners.
- [ ] 14.4 **Individual notices.** Prepare clear drafts describing the incident, likely effects, mitigation, protective steps and contact route. DONE WHEN a test recipient can identify what to do and the authorised reviewer confirms delivery options.
- [ ] 14.5 **Notification deadlines.** Map supplier, controller, regulator and individual notices by market, trigger and deadline. DONE WHEN a timed drill assigns each decision, escalates before expiry and records any phased updates or delay reasons.

## Task 15 of 16: Selling and who you are

START: when selling to consumers or offering a regulated service.

GOAL: make commitments, identity and remedies easy to find and use.

- [ ] 15.1 **Seller identity.** Check the required trading identity, registration, address, contact channels and seller or marketplace role. DONE WHEN each applicable disclosure is visible before commitment and contact routes work in a sandbox.
- [ ] 15.2 **Withdrawing.** Check scope, exceptions, time limits and reimbursement rules. DONE WHEN the required route stays prominent throughout the period and a test withdrawal has a separate confirmation, a prompt receipt the buyer can keep with content, date and time, and correct refund handling.
- [ ] 15.3 **Accessible services.** Have the owner review applicable accessibility rules, service categories, exemptions and required information. DONE WHEN a reviewed scope decision links to tests, disclosures and remediation for covered journeys.
- [ ] 15.4 **Honest claims.** Verify scarcity, timers, reviews, incentives, discounts and mandatory charges against supporting records. DONE WHEN test pages show genuine conditions, disclosed material relationships and complete prices.
- [ ] 15.5 **Ordering and confirmation.** Show delivery, payment obligations, renewal, returns and relevant digital-content conditions before commitment. DONE WHEN the test order, recorded permissions and retrievable confirmation match the presented terms.

## Task 16 of 16: Ongoing review

START: whenever data flows, markets, settings or services can change.

GOAL: catch changes before published promises become inaccurate.

- [ ] 16.1 **Review each change.** Ask about new data, uses, recipients, trackers, automated decisions, retention or regions in change reviews. DONE WHEN an example change leads to an updated map and affected reviews before release.
- [ ] 16.2 **Periodic review.** Set a risk-based review schedule for the map, notices, suppliers, choices and retention. DONE WHEN a completed review records the date, findings, owner and next review or trigger.
- [ ] 16.3 **Accountability.** Review whether formal records, a data protection officer, a representative or other designated contacts are required. DONE WHEN responsibilities, contact paths and any exemptions are documented and the contact route works.
