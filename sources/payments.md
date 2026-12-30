# Payments and subscriptions checklist: reasons and sources

The reason and the source of each item in [the payments and subscriptions checklist](../checklists/payments.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. Money faults can stay hidden for months, because nobody sees an error. Start: always, and before any code.

- **1.1 Audit file:** Write docs/payments-audit.md: what is sold, prices, countries, currencies, the payment company, and what the app does at each step. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.2 The map:** List each state that a customer can be in, from trial to ended, and what they can use in each. Done when the owner has agreed to every line. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439); [DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **1.3 Messages:** List the messages from the payment company that the app listens to, and what each one changes. Done when a message that changes nothing stands out. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); [Indie Hackers, eleven months of lost payments](https://www.indiehackers.com/post/i-found-2-300-leaking-silently-from-a-founders-stripe-account-he-had-no-idea-for-11-months-d54003963d))
- **1.4 Compare once:** With an export from the owner, compare who pays with who has access. Done when each difference has a reason. ([Indie Hackers, eleven months of lost payments](https://www.indiehackers.com/post/i-found-2-300-leaking-silently-from-a-founders-stripe-account-he-had-no-idea-for-11-months-d54003963d))
- **1.5 Order:** Mark each item below Applies, Already good, or Doesn't apply. Lost money and wrong charges come first. Done when the owner has said which tasks to start. (no source, a judgement call)

## 2. Prices and plans

A wrong price is a broken promise and sometimes a broken law. Start: always.

- **2.1 One source:** Each price lives in one place. Page, checkout, mail and receipt read it from there. Done when changing it in the test copy changes them all. (no source, a judgement call)
- **2.2 Server decides:** The browser sends which plan, never how much. Done when a changed amount in the request is ignored. (no source, a judgement call)
- **2.3 Whole price:** Tax, fees, how often and in which currency stand beside the price before the press. Done when a stranger can say what leaves their account and when. ([Jones Day, US rules on cancelling](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses); no source, a judgement call)
- **2.4 Exact money:** Amounts are whole numbers of the smallest unit, with the currency beside them. Some currencies have no small unit, and some have three digits. Done when tests cover each currency that you use. (no source, a judgement call)
- **2.5 Few prices:** Keep few active prices. Use a discount in place of a new price. Done when the list of prices has no unknown one. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439))
- **2.6 Old customers:** It is decided what happens to those who pay an older price. Done when the owner's rule is written down. (no source, a judgement call)

## 3. Paying

Using the payment company's own form removes most of the duties for card data. Start: always.

- **3.1 Their form:** Card fields are the payment company's page or fields. Done when no card number passes your server or your logs. ([Stripe, security guide](https://docs.stripe.com/security/guide))
- **3.2 What next:** The button says what happens and how much. The next page says what was bought. Done when three people said it right. (no source, a judgement call)
- **3.3 Once:** A second press, a reload or a lost connection doesn't charge twice. Each request to pay carries its own key. Done when a test sends it twice, and one charge exists. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live); no source, a judgement call)
- **3.4 Bank's extra step:** When the bank wants a check, the app waits and continues after it. Done when the test card for it works both ways. ([Stripe, testing subscriptions](https://docs.stripe.com/billing/testing))
- **3.5 Refused card:** The message says what to do, keeps the form, and doesn't blame. Done when each kind of refusal was tried. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))
- **3.6 Local ways:** Offer the ways to pay that your customers use. Done when the owner chose them from customers' answers. (no source, a judgement call)

## 4. Messages from the payment company

The page after paying may never open. The message from the payment company is what counts. Start: always.

- **4.1 Real sender:** Check the signature of each message before reading it. Done when a false one is refused. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); [Hookdeck, Stripe messages in practice](https://hookdeck.com/webhooks/stripe/guide-duplicates-ordering-retries-timeouts))
- **4.2 Answer, then work:** Store it, answer at once, and do the work in a queue. Done when a slow job doesn't make the answer late. ([Hookdeck, Stripe messages in practice](https://hookdeck.com/webhooks/stripe/guide-duplicates-ordering-retries-timeouts))
- **4.3 Twice:** Store the id of each message, and do nothing the second time. Done when the same one sent twice changes one thing. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live); [Hookdeck, Stripe messages in practice](https://hookdeck.com/webhooks/stripe/guide-duplicates-ordering-retries-timeouts))
- **4.4 Any order:** Messages can arrive in any order. Read the state from the payment company when it matters. Done when a test with the wrong order ends right. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live); [Hookdeck, Stripe messages in practice](https://hookdeck.com/webhooks/stripe/guide-duplicates-ordering-retries-timeouts); [DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **4.5 Really done:** A message counts as done only when the app has changed what it had to. Done when a handler that fails is tried again, and somebody hears of it. ([Indie Hackers, eleven months of lost payments](https://www.indiehackers.com/post/i-found-2-300-leaking-silently-from-a-founders-stripe-account-he-had-no-idea-for-11-months-d54003963d))
- **4.6 Unknown kinds:** They are noted, not lost. Done when a new kind shows in the log. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439))
- **4.7 Live address:** The live address is set, and tried apart from the test one. Done when the first live message arrived. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))

## 5. Who has access

Subscriptions have more states than "yes" and "no". Start: only if paying opens something.

- **5.1 One rule:** One place in the code turns the state into access. All screens and interfaces ask it. Done when a search finds no second rule. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439); [DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **5.2 Every state:** Trial, paid, late, unpaid, ended, waiting for the first payment and paused each have an answer. Done when a test covers each. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); [DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439))
- **5.3 Late isn't gone:** A failed renewal gives some days with a clear notice before access ends. Done when the owner chose the number of days. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **5.4 Until the end:** Whoever cancels keeps what they paid for until the last day. Done when a test looks on the day before and the day after. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **5.5 Data stays:** When a plan ends, data is kept for a set time, and the person can take it out. Done when the time is on the page about ending. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))

## 6. Payments that fail

Many who stop paying never chose to leave. Their card did. Start: only if cards are charged again and again.

- **6.1 Try again:** The payment company's repeated tries are switched on, with an end. Done when the owner has seen the setting. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks))
- **6.2 Tell them:** A mail on the first failure, and one or two later, with a link that opens the right place to change the card. Done when a test customer repaired it in one minute. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439); [DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **6.3 In the app too:** A notice shows until it is repaired, and only to those who can repair it. Done when it goes away by itself. ([DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439))
- **6.4 Bank asks:** When a renewal needs the customer's yes at the bank, they get a message with the way there. Done when the test card for it works. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks))
- **6.5 At the end:** After the last try, one clear state and one message. Paying again brings all back. Done when a test shows the way back. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))

## 7. Trials

A forgotten trial brings a dispute, and in some places a fine. Start: only if you offer them.

- **7.1 Said before:** Length, the price after it, and the date of the first charge stand beside the button. Done when a stranger can say the date. ([Jones Day, US rules on cancelling](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses))
- **7.2 Reminder:** A message some days before the end, with the way to stop. Stripe can tell the app three days before. Done when it was sent in a test with a moved clock. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); [Stripe, testing subscriptions](https://docs.stripe.com/billing/testing))
- **7.3 Card or no card:** Without a card, the trial ends quietly. With one, the first charge may fail. Done when both ways are tested. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **7.4 Once each:** One trial for each customer, by a rule that doesn't punish families or offices. Done when a second try gets a polite no. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))

## 8. Changing a plan

Part payments confuse people more than prices do. Start: only if there is more than one.

- **8.1 Up:** It starts at once, and the exact amount for today shows before the press. Done when the number shown is the number charged. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **8.2 Down:** It starts at the next period, or as the owner decided, and says what will be lost. Done when the date is shown. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **8.3 Too much for the smaller plan:** If somebody uses more than it allows, say what happens. Delete nothing by itself. Done when a test shows it. (no source, a judgement call)
- **8.4 Credit:** If money becomes credit for later, say so in plain words. Done when it stands before the press. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))

## 9. Cancelling

Making it hard brings anger, disputes and, in many places, the law. Start: only if people pay again and again.

- **9.1 Same way:** Whoever joined online can leave online, in few presses, without a call or a chat. Done when a stranger did it alone. ([Jones Day, US rules on cancelling](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses); [Stripe, customer portal](https://docs.stripe.com/customer-management))
- **9.2 Offer once:** One offer to stay is fine, and "no" works at the first press. Done when there is no second question in the way. ([Jones Day, US rules on cancelling](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses))
- **9.3 Proof:** A message says that it ended, until when they have access, and that nothing more is charged. Done when it arrives at once. (no source, a judgement call)
- **9.4 Back again:** Before the last day, one press undoes it. Done when a test shows it. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp))
- **9.5 Way back out for EU consumers:** Since June 19, 2026, sellers to consumers in the EU need an easy button to withdraw from an online contract where that right applies. Ask a lawyer whether yours is one. Done when the owner has the answer in writing. ([K&L Gates, EU withdrawal button](https://www.klgates.com/thought-leadership/New-EU-Withdrawal-Button-Requirement-Practical-Implications-and-Recommendations-for-US-and-Global-Online-Sellers-7-8-2026))
- **9.6 Reminders:** Some US states ask for a yearly reminder of a renewal. Ask a lawyer about the places where you sell. Done when the owner has the answer in writing. ([Jones Day, US rules on cancelling](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses))

## 10. Refunds and disputes

A quick refund costs less than a dispute. If nobody answers a dispute, the customer wins by itself. Start: always.

- **10.1 Rule:** When people get money back is on one page, shown in full before they pay, and the app follows it. Done when page, terms and code agree. ([Stripe, preventing fraud and disputes](https://docs.stripe.com/disputes/prevention/best-practices))
- **10.2 Doing it:** A refund, whole or part, is a few presses for the owner and a line in the record. Done when access and receipt change with it. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); no source, a judgement call)
- **10.3 Dispute comes:** The app hears of it, tells the owner the same day, and shows the last date for an answer. It is often 5 to 21 days. Done when a test dispute did all three. ([Stripe, messages about subscriptions](https://docs.stripe.com/billing/subscriptions/webhooks); [Stripe, introduction to disputes](https://stripe.com/guides/introduction-to-payment-disputes))
- **10.4 Proof at hand:** Date, terms that were accepted, use and receipts can be put together in one go. Done when a test file exists. ([Stripe, introduction to disputes](https://stripe.com/guides/introduction-to-payment-disputes))
- **10.5 Name on the statement:** The bank statement shows a name that customers know. Done when the owner has seen it on a real one. ([Stripe, preventing fraud and disputes](https://docs.stripe.com/disputes/prevention/best-practices))

## 11. Receipts and tax

Rules differ by country, and repairing old invoices is hard work. Start: always.

- **11.1 Receipt:** Each payment sends one, and all are found in the account. Done when a test customer finds last month's. ([Stripe, customer portal](https://docs.stripe.com/customer-management))
- **11.2 What must be on it:** Ask an accountant what your country and your customers' countries want on it, and in which numbers. Done when the owner has the answer in writing. (no source, a judgement call)
- **11.3 Tax:** Where tax is due, it comes from the customer's place at each charge, not from the day they joined. Done when a customer who moved gets the right one. ([DEV, subscription edge cases](https://dev.to/iurii_rogulia/subscription-billing-the-edge-cases-stripe-docs-skip-30lp); [DEV, five billing mistakes](https://dev.to/obsidiancladlabs/5-things-we-got-wrong-about-stripe-billing-3439))
- **11.4 Never changed:** A sent document stays as it is. A mistake gets a second one that corrects it. Done when no code changes an old one. (no source, a judgement call)

## 12. Misuse

Payment pages are used to try stolen cards. Start: always.

- **12.1 Limits:** Few tries for each person, card and address in a short time. Done when a script is stopped. (no source, a judgement call)
- **12.2 Discounts:** Codes have an end, a count and a limit for each customer. Done when a used one is refused. (no source, a judgement call)
- **12.3 Clear fraud:** A payment that is surely fraud is refunded before a dispute comes, on the owner's word. Done when the steps are written down. ([Stripe, preventing fraud and disputes](https://docs.stripe.com/disputes/prevention/best-practices))
- **12.4 Rights in the team:** Only named people can refund, change prices or see payments, with two-factor sign-in. Done when the list is short, and the owner has seen it. (no source, a judgement call)
- **12.5 Keys:** Live keys are only on the live server, with the smallest rights, and are changed before going live. Done when a search of the history finds none. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))

## 13. The books

Messages get lost. A daily look finds it in a day, not in eleven months. Start: always.

- **13.1 Daily compare:** A job compares states and amounts with the payment company and reports each difference. It repairs nothing by itself. Done when a made-up difference was reported. ([Indie Hackers, eleven months of lost payments](https://www.indiehackers.com/post/i-found-2-300-leaking-silently-from-a-founders-stripe-account-he-had-no-idea-for-11-months-d54003963d))
- **13.2 Record:** Each change of money or access is kept with time, reason and who did it, and is never overwritten. Done when one customer's story can be read from start to end. (no source, a judgement call)
- **13.3 Alerts:** No payments for longer than usual, many refusals, messages that fail. Done when a test alert arrived. (no source, a judgement call)
- **13.4 Payouts:** The owner can see which payments are in a transfer to the bank. Done when one transfer was followed by hand. (no source, a judgement call)

## 14. Trying it all

Time is the hard part, and a test clock can move it. Start: always.

- **14.1 Moved clock:** Play a trial, a renewal, a failed renewal, a change and an end with a clock that you can move. Done when each ended in the right state, with the right mail. ([Stripe, testing subscriptions](https://docs.stripe.com/billing/testing))
- **14.2 Test cards:** Good, refused, bank's check, and fails later. Done when each has a test. ([Stripe, testing subscriptions](https://docs.stripe.com/billing/testing); [Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))
- **14.3 In the pipeline:** The main stories run before each merge, with the test mode only. Done when a live key makes them stop. ([Stripe, testing subscriptions](https://docs.stripe.com/billing/testing))
- **14.4 Somebody else:** A person who didn't build it buys, changes and cancels. Done when their stops are repaired. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))

## 15. Going live

Test and live have separate products, addresses and keys. Start: only before the first real payment, or after a large change.

- **15.1 Live things exist:** Products, prices, discounts and the address for messages exist in live mode. Done when a list compares both. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))
- **15.2 Fixed version:** The version of the payment interface is named in the code. Done when it is the same in tests and live. ([Stripe, before going live](https://docs.stripe.com/get-started/checklist/go-live))
- **15.3 Real purchase:** The owner buys, gets the receipt, cancels and refunds, with their own card. Done when the four steps left the right records. (no source, a judgement call)
- **15.4 First week:** Somebody looks at each payment by hand. Done when notes for each day exist. (no source, a judgement call)

## What the sources are

Stripe describes its own product. Hookdeck sells a service for such messages, and its article is about Stripe. The two DEV posts and the Indie Hackers post are founders' stories. The last one's author offers audits, looked at six cases, and nobody checked the figures. The pages on US and EU rules are law firms' summaries from 2026. They show that a question exists, and a lawyer has to answer it for you.
