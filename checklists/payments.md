# Payments and subscriptions checklist

Follow one-off orders and recurring charges from the first quote to delivery, refunds and settlement. Stripe is an example. Use your provider's rules, supported events and test tools.

## How to work

1. Start with task 1. Produce only the audit and show up to three priority findings before the full table. Ask the owner which tasks to start and wait for their answer.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs. Follow them and note conflicts. Use each START line to decide what applies.
3. Record the audit date, project revision and environment. Give each later item one status, location, evidence or reason, and next step. A confirmed failure takes priority over missing evidence.
4. Use isolated sandboxes, synthetic accounts, provider test identifiers and a test inbox. Never use real cards, live keys or customer exports. Never charge, refund or cancel real purchases, change live settings or send real messages. Ask for redacted owner evidence of production settings.
5. Keep customer details, tokens, signatures and raw payment data out of logs and reports. Prefer provider-hosted checkout and billing pages. Refer tax and legal questions to the owner's advisers and leave unresolved decisions Unverified.
6. For each approved implementation task, open one pull request, rerun the checks and update the audit. Tick only Verified items. Get separate approval before merging or deploying.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 15: Audit first

START: always, before changing code or settings.

GOAL: identify where money, orders and access could disagree.

- [ ] 1.1 **Audit file.** Prepare a private payments audit. Map sellers, offers, countries, currencies, providers and settlement accounts by role. DONE WHEN each purchase route names who charges, fulfils, handles refunds and bears losses.
- [ ] 1.2 **Payment states.** Trace order, payment, invoice and subscription states separately through access and delivery. DONE WHEN each transition has a trigger, expected effect and recovery path or an explicit gap.
- [ ] 1.3 **Event inventory.** List provider events, destinations, handlers and effects, including any polling fallback. DONE WHEN missing and intentionally ignored events are distinguishable for every transition.
- [ ] 1.4 **Sample reconciliation.** Compare synthetic paid and unpaid orders with access and delivery. Use only redacted owner summaries for production. DONE WHEN each mismatch has an explanation or a tracked finding, with the sample scope stated.
- [ ] 1.5 **Priorities.** Give every later item a status and rank losses, incorrect charges and unauthorised access first. DONE WHEN the table includes skipped items and the priorities point to tasks for the owner to choose.

## Task 2 of 15: Prices and plans

START: when the app quotes or collects money.

GOAL: charge the agreed amount and preserve past orders.

- [ ] 2.1 **Price source.** Trace displayed prices to a controlled catalogue and save the agreed quote for each order. DONE WHEN a price change affects new quotes while existing receipts retain their original totals.
- [ ] 2.2 **Server decides.** Recalculate totals on a trusted server or hosted checkout. Validate products, quantities, discounts, currency and buyer eligibility. DONE WHEN altered client values cannot buy an ineligible item or reduce the authorised price.
- [ ] 2.3 **Total price.** Show what is due now and later, including currency, taxes, fees, delivery and renewal terms. Explain variable charges. DONE WHEN the total on the buyer's final review step equals the amount charged at checkout and a changed total requires fresh confirmation.
- [ ] 2.4 **Currency and rounding.** Use exact arithmetic and each provider's currency units, amount limits and rounding rules. DONE WHEN totals and refunds reconcile for every supported currency, including fractional rates and boundary values where used.
- [ ] 2.5 **Active prices.** Map each active or legacy price to an offer and allowed buyers. DONE WHEN new purchases exclude retired prices and tests distinguish discounts from permanent price changes.
- [ ] 2.6 **Existing customers.** Check the approved renewal price and notice rules for existing contracts. DONE WHEN an old and a new test subscription renew at the expected rates after a price change.
- [ ] 2.7 **Metered use.** For usage billing, tie each event to a customer, quantity, time and stable identifier. DONE WHEN duplicate, late, corrected and events at a billing cutoff produce the expected invoice or a visible exception.

## Task 3 of 15: Paying

START: for every checkout route.

GOAL: complete one intended purchase without exposing payment details.

- [ ] 3.1 **Payment fields.** Trace provider-hosted fields or checkout through app requests, monitoring and support tools. DONE WHEN the app receives only necessary tokens and metadata and captures no full card numbers or security codes.
- [ ] 3.2 **Order confirmation.** Label the action with its financial effect. Show an order reference and the verified outcome on return. DONE WHEN a pending payment is clearly distinct from a completed or failed one.
- [ ] 3.3 **Duplicate charges.** Keep one stable order reference. Where supported, reuse the same idempotency key for retries with identical parameters. Reconcile uncertain outcomes before a new attempt. DONE WHEN parallel submits, reloads and a lost response produce one charge and one order.
- [ ] 3.4 **Bank authentication.** Handle required authentication, cancellation and timeouts. DONE WHEN success resumes the same payment and an abandoned or failed challenge grants no paid benefit.
- [ ] 3.5 **Refused card.** Keep safe order details, show an appropriate next step and let buyers change method where allowed. DONE WHEN a test decline keeps the order, offers a retry or another method where allowed, and exposes neither sensitive rejection reasons nor stored card details.
- [ ] 3.6 **Payment methods.** Check each enabled method by market, currency, device and recurring support. DONE WHEN supported combinations complete a sandbox purchase and unsupported ones are hidden or explained.
- [ ] 3.7 **Saved payment methods.** Explain storage, future use, frequency and how to stop charges. Capture required permission separately from unrelated options. DONE WHEN scope and version are recorded and a refused or withdrawn authorisation blocks the relevant use.
- [ ] 3.8 **Delivery.** Match provider-confirmed status, seller, amount and currency to the intended order before fulfilment. DONE WHEN the return URL cannot prove payment, a failed delayed payment grants no paid benefit and success without a return fulfils the order once.
- [ ] 3.9 **Authorisation holds.** For separate capture, track reserved amounts, capture limits, expiry and release. DONE WHEN test holds can expire or be cancelled safely and only captured amounts count as paid.
- [ ] 3.10 **Card compliance scope.** Have the owner confirm assessment scope with the acquirer or qualified reviewer. Include checkout scripts and embedded forms. DONE WHEN applicable controls, evidence and outstanding actions are recorded by integration type.
- [ ] 3.11 **Payment page scripts.** List every script that loads on pages that show or embed payment fields, with its owner and purpose. Check how an unauthorised script or a changed security header on those pages is detected, and record the owner's evidence of what the provider's embedded form already covers. DONE WHEN each script on a sandbox payment page is in the approved list, and an unlisted test script is blocked or raises an alert unless the recorded provider confirmation covers script attacks.

## Task 4 of 15: Messages from the payment company

START: when the app consumes payment events or relies on asynchronous status updates.

GOAL: keep local records correct through retries, delays and outages.

- [ ] 4.1 **Real sender.** Verify the provider's signature before trusting any field. For Stripe, use the raw body, endpoint secret and signed timestamp. DONE WHEN tampered payloads and bad signatures fail, replay rules work and valid redelivery succeeds.
- [ ] 4.2 **Safe acknowledgement.** Store accepted work durably, acknowledge as the provider requires and process slow steps separately. DONE WHEN storage failure allows retry and slow processing cannot delay a successful acknowledgement past the provider's deadline.
- [ ] 4.3 **Duplicate events.** Track deliveries and make each action safe under simultaneous retries. DONE WHEN repeated events, separate notifications for the same effect and concurrent workers create one delivery or credit.
- [ ] 4.4 **Any order.** Reconcile late or conflicting events against the provider's current record. DONE WHEN replaying them in reverse order cannot restore revoked access or undo a refund.
- [ ] 4.5 **Worker recovery.** Track work to completion with bounded retries, alerts and a safe replay path. DONE WHEN a crash after a partial update triggers recovery without repeating completed actions, and exhausted retries alert the owner.
- [ ] 4.6 **Unknown event types.** Handle unknown event types and incompatible versions explicitly. DONE WHEN a valid unknown type causes no business change, records safe metadata and avoids needless retries.
- [ ] 4.7 **Live destinations.** Compare redacted owner evidence of live destinations, subscribed events, access and secret separation with the tested configuration. DONE WHEN each destination maps to the right mode and account and sandbox delivery passes.
- [ ] 4.8 **Account boundaries.** For multiple accounts or environments, resolve the verified event context before looking up an order. DONE WHEN a valid event for another seller or mode cannot alter it.
- [ ] 4.9 **Missed events.** Rehearse recovery from a disabled listener or expired retry window. DONE WHEN a sandbox backlog and a missing event reconcile from provider records without duplicate effects.

## Task 5 of 15: Who has access

START: when payment changes features, limits or account access.

GOAL: grant the right benefits to the right account for the agreed time.

- [ ] 5.1 **One rule.** Enforce the same entitlement checks on the server across pages, APIs, files and jobs. DONE WHEN an account without the required entitlement cannot use a paid operation by bypassing the interface.
- [ ] 5.2 **Every state.** Map trials, pending, paid, expired, unpaid, paused, cancelled and disputed cases where supported. DONE WHEN tests cover each transition, including paused collection versus a paused subscription.
- [ ] 5.3 **Late payments.** Apply the owner's policy for overdue invoices, including any grace period. DONE WHEN warnings, restrictions and recovery match the chosen deadlines in a timed test.
- [ ] 5.4 **Until the end.** Use the actual effective cancellation time. DONE WHEN immediate and scheduled endings change access on the correct side of that instant, including time zone boundaries.
- [ ] 5.5 **Stored data.** Explain retention, access and any export window after a plan ends. DONE WHEN a synthetic former customer sees exactly the permitted data before and after the deadline.
- [ ] 5.6 **Billing portal.** Authorise the signed-in billing role and bind its session to the correct customer on the server. DONE WHEN another account or a member without billing permission cannot open the billing portal or change the plan.

## Task 6 of 15: Payments that fail

START: when the app collects repeat payments.

GOAL: help the right customer resolve a failure without extra charges.

- [ ] 6.1 **Retry policy.** Check which failures permit retries, who schedules them and when they stop. DONE WHEN a temporary failure follows one bounded schedule and a hard decline waits for the required change.
- [ ] 6.2 **Recovery notices.** Coordinate provider and app notices. Give the authorised payer a secure way to update the method actually used. DONE WHEN a captured test notice leads to recovery without duplicate reminders.
- [ ] 6.3 **In-app warnings.** Show the current issue and next step to authorised roles. DONE WHEN private billing details stay hidden from other members and a settled invoice clears the warning.
- [ ] 6.4 **Renewal authentication.** Handle renewals that need the payer to authenticate. DONE WHEN the test payer can resume the unpaid invoice and cancelling the challenge leaves it unresolved.
- [ ] 6.5 **After the final retry.** Apply the agreed final invoice, subscription and access state after retries stop. DONE WHEN recovery settles the intended debt or starts a new agreement without duplicate subscriptions.

## Task 7 of 15: Trials

START: when the app offers free or discounted trials.

GOAL: make conversion terms clear and apply them only as agreed.

- [ ] 7.1 **Trial terms.** Show trial length, end date and time zone, automatic conversion, price, interval and how to stop. DONE WHEN the accepted offer matches the first scheduled charge or clearly promises no automatic charge.
- [ ] 7.2 **Reminder.** Check required timings and channels for each market and network, including short trials. DONE WHEN simulated reminders are sent inside each required window, show the correct deadline, price and cancellation route, and stop after cancellation.
- [ ] 7.3 **Trial outcomes.** Exercise the configured end behaviour for missing, declined and accepted payment methods. DONE WHEN billing, access and messages match each supported outcome.
- [ ] 7.4 **Trial eligibility.** Apply the published repeat-trial policy consistently. DONE WHEN eligible and ineligible accounts behave as intended without rejecting legitimate customers solely for a shared network.
- [ ] 7.5 **Card network trial rules.** For trials paid by card, check the network requirements the provider lists beyond the reminder: trial terms and a cancellation link on the receipt, and the trial marker on the statement descriptor of the first full charge. DONE WHEN a sandbox trial shows the terms and cancellation link on its receipt and the first charge after the trial carries a readable descriptor, or redacted owner evidence shows the provider settings that do this.

## Task 8 of 15: Changing a plan

START: when subscriptions can change tier, seats, quantity or billing interval.

GOAL: show the cost and effective time before committing a change.

- [ ] 8.1 **Upgrade.** Preview charges, taxes, credits and the next renewal using the same effective time as the update. DONE WHEN the charged amount matches the confirmed quote or a new quote needs approval.
- [ ] 8.2 **Downgrade.** Show when reduced limits, features and fees take effect. DONE WHEN a timed downgrade changes entitlements and invoices exactly as previewed.
- [ ] 8.3 **Over the new limit.** Explain and enforce the approved rule for usage over a lower limit. DONE WHEN a test downgrade preserves existing data and follows the stated restriction or resolution path.
- [ ] 8.4 **Credit.** Distinguish a future credit from cash returned. Test changes with a prior unpaid invoice. DONE WHEN the balance matches the preview and unpaid time creates no unintended credit or second bill.
- [ ] 8.5 **Failed change.** Test payment failure, pending authentication, expiration and a repeated submission. DONE WHEN only the approved plan takes effect and any incomplete change can be recovered or safely abandoned.

## Task 9 of 15: Cancellation and withdrawal

START: for recurring plans or consumer sales with possible withdrawal rights, including one-off orders.

GOAL: let buyers stop renewals or exercise a separate withdrawal right as applicable.

- [ ] 9.1 **Cancellation channels.** Make cancellation easy to find through each required channel, including online for online sign-up. DONE WHEN a test buyer can stop renewal without unnecessary calls, forced chats or broken links.
- [ ] 9.2 **Retention offers.** Check any offer against the approved cancellation flow and keep the exit available. DONE WHEN the buyer can finish without accepting an offer or answering a survey.
- [ ] 9.3 **Cancellation record.** Confirm the effective date, access end, refund or credit and any outstanding charges in a record the buyer can keep. DONE WHEN the next billing cycle matches the confirmation.
- [ ] 9.4 **Undo cancellation.** If reversing a scheduled cancellation is supported, require an explicit choice and show the renewed terms. DONE WHEN a test reversal works before the cutoff and a final cancellation stays final.
- [ ] 9.5 **Online withdrawal.** Confirm scope with counsel. Where required, keep a clearly labelled withdrawal option prominent throughout the period. DONE WHEN a test buyer can identify the contract, confirm withdrawal and promptly get a record they can keep with the content, date and time.
- [ ] 9.6 **Reminders.** Map renewal and price-change notices to contract dates, locations and channels. DONE WHEN simulated notices arrive in each required window with the amount, timing and cancellation route.
- [ ] 9.7 **Renewal agreement.** Check the offer, required affirmative agreement, proof retention and confirmation before enabling recurring collection. DONE WHEN refusing leaves renewal off and accepting records the exact terms and sends a retrievable confirmation.

## Task 10 of 15: Refunds and disputes

START: when money can be taken or returned.

GOAL: resolve billing mistakes and respond to disputes before the actual deadline.

- [ ] 10.1 **Refund policy.** Compare the approved refund rules and exceptions with checkout, terms and support procedures. DONE WHEN eligible and ineligible test cases get consistent outcomes and statutory claims can be escalated.
- [ ] 10.2 **Partial and full refunds.** Authorise each refund against the original charge. DONE WHEN retries refund once, concurrent refunds stay within the refundable balance and access, records and notices follow policy.
- [ ] 10.3 **Response deadline.** Route new disputes to a responsible person with the actual response deadline and time zone. DONE WHEN a test alert and escalation reach the right test inbox before that deadline.
- [ ] 10.4 **Dispute evidence.** Assemble relevant terms, receipts, fulfilment and correspondence for a mock dispute. DONE WHEN a reviewer can match evidence to the reason and transaction without unnecessary personal or payment details.
- [ ] 10.5 **Name on the statement.** Compare configured statement descriptors with the trading name and receipt, including any truncation. DONE WHEN supported methods have a recognisable preview or redacted owner evidence.
- [ ] 10.6 **Refund outcomes.** Follow pending, failed and successful refunds through notifications and reconciliation. DONE WHEN a pending refund is never reported as complete and a failure creates a tracked recovery case.
- [ ] 10.7 **Dispute outcome.** Test wins, losses, a buyer requesting withdrawal and a simultaneous refund request. DONE WHEN the provider confirms the final result and amounts, fees and access reconcile without duplicate reimbursement.
- [ ] 10.8 **Dispute and fraud rates.** Track monthly dispute and fraud counts and rates per card network against the current monitoring programme thresholds, and set an alert level below them. DONE WHEN a simulated month above the alert level reaches the responsible person with the network, count and rate, and the thresholds used are dated and sourced.

## Task 11 of 15: Receipts and tax

START: for each sale, including zero-value orders where relevant.

GOAL: give buyers the right documents and account for tax under the approved rules.

- [ ] 11.1 **Receipt.** Check who issues a receipt or invoice and how buyers retrieve it. DONE WHEN test records show the right payment, amount and currency and delivery and access follow the approved recipient and link rules.
- [ ] 11.2 **Required fields.** Get an accountant's requirements for document types, identifiers, numbering, fields and any electronic filing. DONE WHEN samples for each applicable market match the approved examples.
- [ ] 11.3 **Tax.** Use approved product codes, seller and customer locations, exemptions and price treatment. DONE WHEN tests for taxable and exempt sales, changed addresses and missing details follow the accountant's expected results where applicable.
- [ ] 11.4 **Corrections.** Preserve issued documents and use the approved correction process. DONE WHEN a test adjustment links back to the original and changes the right tax and balances once.
- [ ] 11.5 **Tax responsibilities.** Identify the liable seller or platform, registrations and who files and pays in each market. DONE WHEN each obligation has reviewed evidence and a reporting handoff or a documented exception.

## Task 12 of 15: Misuse

START: when checkout, billing settings or payment credentials exist.

GOAL: limit abuse and protect privileged billing actions.

- [ ] 12.1 **Limits.** Review provider protections and rate limits on checkout and saved-method setup. DONE WHEN a controlled test using synthetic events triggers the expected restriction or alert while ordinary retries work.
- [ ] 12.2 **Discounts.** Enforce eligibility, validity, stacking and redemption limits on the server. DONE WHEN invalid or exhausted codes fail and parallel use of the last redemption grants only the allowed discount.
- [ ] 12.3 **Suspected fraud.** Document review, fulfilment holds and authorised cancellation or refund decisions. DONE WHEN a simulated warning reaches a reviewer who checks capture, prior refunds and disputes before acting.
- [ ] 12.4 **Rights in the team.** Review named staff roles and multifactor sign-in for refunds, prices, payout settings and exports. DONE WHEN redacted evidence shows approved roles and a limited test role cannot perform privileged actions.
- [ ] 12.5 **Keys.** Keep secret keys and webhook secrets in approved stores with separate modes and least privilege. DONE WHEN redacted scan results and a sandbox rotation show detection, revocation and recovery without exposing values.

## Task 13 of 15: Accounting and reconciliation

START: when orders, balances or payouts are recorded.

GOAL: explain differences between the app, provider and bank.

- [ ] 13.1 **Scheduled reconciliation.** Set a reconciliation schedule based on risk. Compare orders, access, amounts, currency and status with provider records. DONE WHEN a deliberate test mismatch appears in a review queue without a silent balance change.
- [ ] 13.2 **Record.** Keep protected transaction and access history with references, actor, reason and time under an approved retention policy. DONE WHEN a test order can be reconstructed through corrections without exposing secrets.
- [ ] 13.3 **Alerts.** Set volume-aware thresholds for unusual declines, missing payments, failed deliveries and queue delays. DONE WHEN simulated alerts reach the assigned responder and link to recovery steps.
- [ ] 13.4 **Payouts.** Reconcile gross payments, fees, tax adjustments, refunds, disputes, reserves and exchange differences to net deposits. DONE WHEN a sample payout balances by currency and a failed transfer is tracked.
- [ ] 13.5 **Multiple sellers.** For marketplaces, trace splits, fees, transfer reversals and loss responsibility per seller. DONE WHEN a simulated refund or dispute after payout reconciles each affected account once.

## Task 14 of 15: Testing payment journeys

START: before shipping any affected billing path.

GOAL: show that critical payment journeys work in isolation.

- [ ] 14.1 **Simulated time.** Advance simulated time through trial, renewal, failure, plan change and ending where relevant. DONE WHEN each transition matches expected invoices, access and captured notices.
- [ ] 14.2 **Test methods.** Exercise success, refusal, additional authentication and delayed failure for enabled methods. DONE WHEN provider test identifiers or approved fixtures produce the expected results for each enabled method.
- [ ] 14.3 **Automated tests.** Run critical cases with isolated test credentials, fake external effects and a guard against live mode. DONE WHEN a dummy production setting stops the run before any outbound request.
- [ ] 14.4 **Independent review.** Have an independent reviewer complete applicable purchase, plan change, cancellation and recovery journeys. DONE WHEN test results and remaining blockers are recorded and critical failures pass on retest.

## Task 15 of 15: Going live

START: before launch or a material change and during initial monitoring.

GOAL: verify configuration and prepare to detect and contain billing failures.

- [ ] 15.1 **Live configuration.** Compare redacted owner evidence for charge and payout readiness, offers, currencies, taxes, methods, portal, notices and event destinations with the sandbox plan. DONE WHEN every expected difference is explained and each required setting is present.
- [ ] 15.2 **API versions.** Identify effective SDK, API and event payload versions, including account defaults. DONE WHEN tests cover the versions deployed and any planned upgrade has a compatibility check.
- [ ] 15.3 **Launch rehearsal.** Rehearse buying, receipt generation, cancellation and refund as applicable in the sandbox only. DONE WHEN records, access and test notifications agree, and no live transaction was attempted.
- [ ] 15.4 **First week.** Agree a monitoring window, responsible person, escalation limits and a safe way to pause new sales. DONE WHEN the owner reviews redacted metrics and exceptions for that window and records follow-up actions.
