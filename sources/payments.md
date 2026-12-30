# Payments and subscriptions checklist – reasons and sources

The numbers match the [Payments and subscriptions checklist](../checklists/payments.md). Stripe, Adyen and PayPal document their own behaviour. The tests, audit format and suggested controls are project recommendations. Legal examples show questions to verify with qualified advisers for each market. They cannot establish compliance.

## 1. Audit first

- **1.1 Audit file.** The audit is a project choice. Platforms can route funds and liabilities differently for each charge type. [Stripe Connect charge types](https://docs.stripe.com/connect/charges)
- **1.2 Payment states.** One subscription can have several invoices. A single paid flag loses information. [Stripe subscription lifecycle](https://docs.stripe.com/billing/subscriptions/overview)
- **1.3 Event inventory.** The useful events depend on the billing model and service being delivered. [Stripe subscription events](https://docs.stripe.com/billing/subscriptions/webhooks)
- **1.4 Sample reconciliation.** Project diagnostic. Account for free trials, manual grants and payments still processing before calling a difference a loss. [Stripe Checkout fulfilment](https://docs.stripe.com/checkout/fulfillment?ui=full-page)
- **1.5 Priorities.** Project choice. Keep outstanding evidence visible so an unchecked case cannot pass.

## 2. Prices and plans

- **2.1 Price source.** Providers can archive prices and keep older subscriptions on them. A historical receipt should reflect its own sale. [Stripe products and prices](https://docs.stripe.com/products-prices/manage-prices)
- **2.2 Server decides.** A signed-in browser can still submit a different total. Validate any customer-chosen amounts against the offer too. [Stripe server-side totals](https://docs.stripe.com/payments/advanced/dynamically-update-amounts)
- **2.3 Total price.** Distance-sale disclosures vary by market and product. Distinguish a binding total from a usage estimate. [EU distance sales](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm)
- **2.4 Currency and rounding.** Charge and payout units can differ even for the same currency. Check the currency exponent for the particular API. [Stripe currencies](https://docs.stripe.com/currencies) · [Adyen currency units](https://docs.adyen.com/development-resources/currency-codes/)
- **2.5 Active prices.** Keeping a small catalogue is optional. Traceability matters more than the number of prices. [Stripe products and prices](https://docs.stripe.com/products-prices/manage-prices)
- **2.6 Existing customers.** Existing agreements may have separate notice conditions. California's fee-change rule is one scoped example. [Stripe products and prices](https://docs.stripe.com/products-prices/manage-prices) · [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)
- **2.7 Metered use.** Usage can be aggregated asynchronously. A successful submission alone does not prove the right units were billed. [Stripe meter events](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api)

## 3. Paying

- **3.1 Payment fields.** Hosted collection narrows the handling of card data. Merchant responsibilities still depend on the integration. [Stripe integration security](https://docs.stripe.com/security/guide)
- **3.2 Order confirmation.** A return page can appear before a delayed method settles, or the buyer may never return. [Stripe Checkout fulfilment](https://docs.stripe.com/checkout/fulfillment?ui=full-page)
- **3.3 Duplicate charges.** Providers can expire idempotency keys. Keep an order record beyond the retry window and check the current payment before creating another. [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests) · [PayPal idempotency](https://developer.paypal.com/api/rest/reference/idempotency/) · [Stripe Payment Intents](https://docs.stripe.com/payments/payment-intents)
- **3.4 Bank authentication.** Authentication can require another action. Completion of the challenge alone does not prove payment. [Stripe 3D Secure](https://docs.stripe.com/payments/3d-secure/authentication-flow)
- **3.5 Refused card.** Some decline reasons should be presented generically. Follow the provider's retry guidance. [Stripe decline codes](https://docs.stripe.com/declines/codes)
- **3.6 Payment methods.** Availability varies by country, flow and payment method. Choose the set for this audience. [Stripe payment method support](https://docs.stripe.com/payments/payment-methods/payment-method-support)
- **3.7 Saved payment methods.** Saving a card for quicker checkout and charging it later without the buyer present can require different permissions. [Stripe payment method consent](https://docs.stripe.com/payments/save-and-reuse)
- **3.8 Delivery.** Fulfilment may run from several paths. Make the business effect safe to repeat even with simultaneous calls. [Stripe Checkout fulfilment](https://docs.stripe.com/checkout/fulfillment?ui=full-page)
- **3.9 Authorisation holds.** A hold reserves funds temporarily. Capture windows depend on the method and network. [Stripe authorisation holds](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method)
- **3.10 Card compliance scope.** The PCI self-assessment eligibility criterion about scripts distinguishes embedded forms from redirects. Verify all applicable criteria. [PCI SSC FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/) · [Stripe integration security](https://docs.stripe.com/security/guide)
- **3.11 Payment page scripts.** PCI DSS Requirements 6.4.3 and 11.6.1 took effect on 31 March 2025. Merchants on SAQ A must instead confirm the page is not susceptible to script attacks, by such techniques or by provider confirmation. [PCI SSC FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588/) · [PCI SSC, SAQ A update](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a)

## 4. Messages from the payment company

- **4.1 Real sender.** A legitimate Stripe retry can have an old event creation time and a fresh signature. Verify the signed delivery time where supported. [Stripe webhooks](https://docs.stripe.com/webhooks) · [Adyen signature verification](https://docs.adyen.com/development-resources/webhooks/secure-webhooks/verify-hmac-signatures/)
- **4.2 Safe acknowledgement.** A fast response avoids unnecessary retries. Adyen recommends storing the event before acknowledgement and applying business logic afterwards. [Stripe webhooks](https://docs.stripe.com/webhooks) · [Adyen webhook handling](https://docs.adyen.com/development-resources/webhooks/handle-webhook-events/)
- **4.3 Duplicate events.** Event IDs catch repeated deliveries. A second event ID can still describe the same payment outcome. [Stripe webhooks](https://docs.stripe.com/webhooks) · [Stripe Checkout fulfilment](https://docs.stripe.com/checkout/fulfillment?ui=full-page)
- **4.4 Any order.** Stripe does not guarantee delivery order. An older event can still carry a valid change. [Stripe webhooks](https://docs.stripe.com/webhooks)
- **4.5 Worker recovery.** Provider delivery status covers receipt. Application work can fail independently and needs its own recovery record. [Stripe delivery recovery](https://docs.stripe.com/events/manage-webhook-endpoints)
- **4.6 Unknown event types.** Forward-compatible handling keeps new event types from breaking known flows. Logging details are project choices. [Stripe webhooks](https://docs.stripe.com/webhooks)
- **4.7 Live destinations.** Configuration evidence and sandbox delivery cover different risks. Treat actual live delivery as a separate monitoring question. [Stripe launch checklist](https://docs.stripe.com/get-started/checklist/go-live)
- **4.8 Account boundaries.** On platforms the paying account, beneficiary and party responsible for a dispute can differ. [Stripe Connect charge types](https://docs.stripe.com/connect/charges) · [Stripe webhooks](https://docs.stripe.com/webhooks)
- **4.9 Missed events.** Automatic retries end. Provider event history can also be time-limited, so plan a fallback comparison. [Stripe delivery recovery](https://docs.stripe.com/events/manage-webhook-endpoints)

## 5. Who has access

- **5.1 One rule.** Access control belongs on every protected request. Shared policy helps prevent inconsistent decisions. [OWASP authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **5.2 Every state.** Subscription status alone may miss invoice details or a payment that settles later. [Stripe subscription events](https://docs.stripe.com/billing/subscriptions/webhooks) · [Stripe subscription lifecycle](https://docs.stripe.com/billing/subscriptions/overview)
- **5.3 Late payments.** The provider reports payment status. Whether to grant extra time is a service decision. [Stripe subscription lifecycle](https://docs.stripe.com/billing/subscriptions/overview)
- **5.4 Until the end.** Cancelling at period end and cancelling immediately have different effects on access and billing. [Stripe cancellation](https://docs.stripe.com/billing/subscriptions/cancel)
- **5.5 Stored data.** Paid access and retention have separate purposes. Agree the schedule with the privacy owner. [European Commission principles](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en)
- **5.6 Billing portal.** A provider session grants access to specific billing information. Authenticate before creating it and verify account membership. [Stripe customer portal sessions](https://docs.stripe.com/customer-management/integrate-customer-portal) · [OWASP authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## 6. Payments that fail

- **6.1 Retry policy.** Provider retries depend on the method and decline reason. A second scheduler risks overlapping attempts. [Stripe payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries)
- **6.2 Recovery notices.** A subscription can override the customer default. Updating the wrong method leaves retries failing. [Stripe billing emails](https://docs.stripe.com/billing/revenue-recovery/customer-emails) · [Stripe payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries)
- **6.3 In-app warnings.** Updating a card may leave an invoice open. Base recovery on verified billing state. [Stripe subscription events](https://docs.stripe.com/billing/subscriptions/webhooks) · [Stripe customer portal sessions](https://docs.stripe.com/customer-management/integrate-customer-portal)
- **6.4 Renewal authentication.** A payment requiring action needs a customer interaction. Repeated background attempts may never resolve it. [Stripe subscription events](https://docs.stripe.com/billing/subscriptions/webhooks) · [Stripe 3D Secure](https://docs.stripe.com/payments/3d-secure/authentication-flow)
- **6.5 After the final retry.** An ended subscription and an overdue one may need different recovery paths. [Stripe payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries) · [Stripe cancellation](https://docs.stripe.com/billing/subscriptions/cancel)

## 7. Trials

- **7.1 Trial terms.** Trial and renewal disclosure obligations depend on the offer and buyer. Keep evidence of the accepted terms. [Stripe trials](https://docs.stripe.com/billing/subscriptions/trials) · [15 USC §8403](https://uscode.house.gov/us/usc/119-120/t15/s8403/)
- **7.2 Reminder.** A provider's trial-ending event may arrive too late for the required notice, and card networks set their own trial rules. Check the schedule independently. [Stripe trials](https://docs.stripe.com/billing/subscriptions/trials) · [Stripe, trial compliance](https://docs.stripe.com/billing/subscriptions/trials/manage-trial-compliance) · [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)
- **7.3 Trial outcomes.** Stripe can pause, cancel or create an invoice when a trial ends without a payment method. Check the selected mode. [Stripe trials](https://docs.stripe.com/billing/subscriptions/trials)
- **7.4 Trial eligibility.** Eligibility is a project choice. Avoid collecting extra tracking data merely to enforce a trial limit. [European Commission principles](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en)
- **7.5 Card network trial rules.** Card networks set requirements for trial offers. Stripe meets them through receipt contents, reminder emails and trial text appended to the statement descriptor, which can overwrite a long descriptor. [Stripe, trial compliance](https://docs.stripe.com/billing/subscriptions/trials/manage-trial-compliance)

## 8. Changing a plan

- **8.1 Upgrade.** Proration can depend on the second of the change. Reuse the preview time when supported. [Stripe prorations](https://docs.stripe.com/billing/subscriptions/prorations)
- **8.2 Downgrade.** When to downgrade is an offer decision. Immediate and scheduled changes can affect invoices differently. [Stripe prorations](https://docs.stripe.com/billing/subscriptions/prorations)
- **8.3 Over the new limit.** Project choice. A pricing change must not silently destroy the customer's work.
- **8.4 Credit.** Prorations may assume the previous invoice will be paid. A negative adjustment does not by itself issue a refund. [Stripe prorations](https://docs.stripe.com/billing/subscriptions/prorations)
- **8.5 Failed change.** Some updates apply immediately even if payment fails. Check whether pending updates support the chosen flow. [Stripe pending updates](https://docs.stripe.com/billing/subscriptions/pending-updates)

## 9. Cancellation and withdrawal

- **9.1 Cancellation channels.** US federal law addresses online negative options. California has more detailed rules for covered agreements. Check local scope. [15 USC §8403](https://uscode.house.gov/us/usc/119-120/t15/s8403/) · [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)
- **9.2 Retention offers.** Local rules may constrain where or how retention offers appear. A single offer is not automatically permitted. [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)
- **9.3 Cancellation record.** Unbilled usage or pending items may still be due even after automatic renewal stops. [Stripe cancellation](https://docs.stripe.com/billing/subscriptions/cancel)
- **9.4 Undo cancellation.** Stripe can undo a scheduled cancellation before the end date. Restarting a cancelled subscription requires a new one. [Stripe cancellation](https://docs.stripe.com/billing/subscriptions/cancel)
- **9.5 Online withdrawal.** EU Directive 2023/2673 inserts Article 11a into the Consumer Rights Directive. It sets 19 June 2026 for application of national measures. Check local implementation and the underlying right. [EU Directive 2023/2673, arts. 1–2](https://eur-lex.europa.eu/eli/dir/2023/2673/oj/eng) · [European Commission, online withdrawal](https://commission.europa.eu/digital-life/protecting-you-when-buying-online_en) · [European Commission, application date](https://commission.europa.eu/law/law-topic/consumer-protection-law/consumer-contract-law/consumer-rights-directive_en) · [Malta LN 145/2026](https://legislation.mt/eli/ln/2026/145/eng/pdf)
- **9.6 Reminders.** California §17602 distinguishes several notices, including an annual reminder for covered agreements. Check effective dates and exemptions with counsel. [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)
- **9.7 Renewal agreement.** For covered offers, disclosure, consent and simple cancellation are distinct. A saved payment method alone cannot prove agreement to renewal. [15 USC §8403](https://uscode.house.gov/us/usc/119-120/t15/s8403/) · [California BPC §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17602.&lawCode=BPC)

## 10. Refunds and disputes

- **10.1 Refund policy.** A shop's return policy and statutory consumer remedies can have different scope. Confirm the applicable rules. [EU distance sales](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm)
- **10.2 Partial and full refunds.** A charge can have several partial refunds. Refunding and cancelling a subscription are separate operations. [Stripe refunds](https://docs.stripe.com/refunds) · [Stripe cancellation](https://docs.stripe.com/billing/subscriptions/cancel) · [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- **10.3 Response deadline.** Deadlines vary by case and network. Read the provider's recorded deadline for that dispute. [Stripe dispute deadlines](https://docs.stripe.com/disputes/responding)
- **10.4 Dispute evidence.** Evidence should address the disputed issue. Collecting everything can expose unrelated information. [Stripe evidence guidelines](https://docs.stripe.com/disputes/best-practices)
- **10.5 Name on the statement.** Issuers control final rendering. A merchant can verify its configuration without making a live test charge. [Stripe statement descriptors](https://docs.stripe.com/get-started/account/statement-descriptors)
- **10.6 Refund outcomes.** Refunds can be delayed or fail. An accepted API request alone is insufficient evidence of completion. [Stripe refunds](https://docs.stripe.com/refunds)
- **10.7 Dispute outcome.** A withdrawal request does not guarantee a win. Continue to observe the evidence deadline and check final balance movements. [Stripe dispute withdrawals](https://docs.stripe.com/disputes/withdrawing) · [Stripe refunds](https://docs.stripe.com/refunds)
- **10.8 Dispute and fraud rates.** Card networks place a business whose disputes or fraud exceed their thresholds into a monitoring programme, which can bring monthly fines. Early fraud warnings count in Visa's calculation. [Stripe monitoring programmes](https://docs.stripe.com/disputes/monitoring-programs)

## 11. Receipts and tax

- **11.1 Receipt.** Receipt delivery and invoice generation can use different settings. Avoid sending duplicates from both systems. [Stripe receipts](https://docs.stripe.com/receipts)
- **11.2 Required fields.** Invoice obligations vary by transaction and country. EU VAT guidance gives examples of required fields and exceptions. [EU VAT invoices](https://taxation-customs.ec.europa.eu/taxation/vat/vat-businesses/invoicing_en)
- **11.3 Tax.** Tax can depend on performance location, product and seller status as well as the customer. Confirm which evidence to use. [Stripe tax calculation](https://docs.stripe.com/tax/calculating) · [Stripe product tax codes](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior)
- **11.4 Corrections.** Credit notes are one way to adjust a finalised invoice. Confirm the appropriate local process. [Stripe credit notes](https://docs.stripe.com/invoicing/dashboard/credit-notes)
- **11.5 Tax responsibilities.** A calculation service does not by itself establish registration, filing or remittance responsibilities. [Stripe tax registration](https://docs.stripe.com/tax/registering)

## 12. Misuse

- **12.1 Limits.** Layered controls help limit card testing. Use local simulations and approved provider tests only. [Stripe card testing prevention](https://docs.stripe.com/risk/fraud/card-testing)
- **12.2 Discounts.** Restrictions differ by coupon and promotion code. Verify the rules chosen for each offer. [Stripe promotion codes](https://docs.stripe.com/billing/subscriptions/coupons)
- **12.3 Suspected fraud.** A warning warrants review. Immediate refund may be inappropriate if the payment is uncaptured or disputed. [Stripe fraud prevention](https://docs.stripe.com/risk/fraud/best-practices) · [Stripe refunds](https://docs.stripe.com/refunds)
- **12.4 Rights in the team.** Provider roles grant different powers. The sign-in standard and approval workflow are project controls. [Stripe staff roles](https://docs.stripe.com/get-started/account/teams/roles) · [OWASP multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **12.5 Keys.** Publishable and secret keys have different uses. Revoke exposed secrets promptly through the owner, even after removing them from code. [Stripe key management](https://docs.stripe.com/keys-best-practices)

## 13. Accounting and reconciliation

- **13.1 Scheduled reconciliation.** Daily is a suggested starting point. Include settlement delays and missing events when defining exceptions. [Stripe payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation)
- **13.2 Record.** A traceable sequence supports investigations. Restrict access and avoid storing raw sensitive data in audit logs. [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **13.3 Alerts.** Thresholds are a project choice. Traffic patterns and alert urgency differ by payment flow. [Stripe delivery recovery](https://docs.stripe.com/events/manage-webhook-endpoints)
- **13.4 Payouts.** Automatic payout reports can tie transactions to a transfer. Manual payouts may need balance-based reconciliation. [Stripe payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation)
- **13.5 Multiple sellers.** The charge type changes whose balance bears refunds and chargebacks. Verify platform-specific transfer rules. [Stripe Connect charge types](https://docs.stripe.com/connect/charges)

## 14. Testing payment journeys

- **14.1 Simulated time.** Use provider clocks where supported and deterministic fixtures elsewhere. A simulated email event does not prove live delivery. [Stripe billing tests](https://docs.stripe.com/billing/testing)
- **14.2 Test methods.** Stripe supplies test methods for different outcomes. Record which paths were simulated locally. [Stripe testing](https://docs.stripe.com/testing)
- **14.3 Automated tests.** The guard is a project safety control. Never insert a real live key to test it. [Stripe testing](https://docs.stripe.com/testing)
- **14.4 Independent review.** Project choice. A reviewer can find confusing states that automated tests miss.

## 15. Going live

- **15.1 Live configuration.** Provider modes can have distinct objects and credentials. Match business meaning even when identifiers differ. [Stripe launch checklist](https://docs.stripe.com/get-started/checklist/go-live)
- **15.2 API versions.** An SDK can pin requests while webhook endpoints use another version. Identical version strings are not always necessary. [Stripe launch checklist](https://docs.stripe.com/get-started/checklist/go-live) · [Stripe webhooks](https://docs.stripe.com/webhooks)
- **15.3 Launch rehearsal.** Stripe prohibits live-mode testing with real payment details. A test purchase on the owner's own card is still a test. [Stripe testing](https://docs.stripe.com/testing)
- **15.4 First week.** Project choice. Set the monitoring window to suit the launch. Leave post-launch observations Unverified until the owner supplies evidence.
