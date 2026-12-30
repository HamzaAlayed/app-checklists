# Payments and subscriptions checklist for any project: 15 tasks for Claude Code

A general checklist for apps that take money once or again and again. Examples use Stripe's names, and other payment companies work in much the same way. It knows nothing about this project, so audit first and skip what is already good.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Use test mode only. Never charge, refund, cancel or change a real customer, price or setting. Those are the owner's.
6. Never ask for, type or store a card number or a live key, and never print one in a log.
7. Law and tax differ by country. Where an item says to ask a lawyer or an accountant, write the question and wait. Don't write the answer yourself.
8. Prefer what the payment company already offers, such as its checkout and its customer page, over building your own.
9. If you can't check something, say so. Don't tick it.

## Task 1 of 15: Audit first

START: always, and before any code.
GOAL: the owner knows how money moves through the app, and where it could go wrong.

- [ ] 1.1 **Audit file.** Write docs/payments-audit.md: what is sold, prices, countries, currencies, the payment company, and what the app does at each step. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **The map.** List each state that a customer can be in, from trial to ended, and what they can use in each. DONE WHEN the owner has agreed to every line.
- [ ] 1.3 **Messages.** List the messages from the payment company that the app listens to, and what each one changes. DONE WHEN a message that changes nothing stands out.
- [ ] 1.4 **Compare once.** With an export from the owner, compare who pays with who has access. DONE WHEN each difference has a reason.
- [ ] 1.5 **Order.** Mark each item below Applies, Already good, or Doesn't apply. Lost money and wrong charges come first. DONE WHEN the owner has said which tasks to start.

## Task 2 of 15: Prices and plans

START: always.
GOAL: the price that people see is the price that they pay.

- [ ] 2.1 **One source.** Each price lives in one place. Page, checkout, mail and receipt read it from there. DONE WHEN changing it in the test copy changes them all.
- [ ] 2.2 **Server decides.** The browser sends which plan, never how much. DONE WHEN a changed amount in the request is ignored.
- [ ] 2.3 **Whole price.** Tax, fees, how often and in which currency stand beside the price before the press. DONE WHEN a stranger can say what leaves their account and when.
- [ ] 2.4 **Exact money.** Amounts are whole numbers of the smallest unit, with the currency beside them. Some currencies have no small unit, and some have three digits. DONE WHEN tests cover each currency that you use.
- [ ] 2.5 **Few prices.** Keep few active prices. Use a discount in place of a new price. DONE WHEN the list of prices has no unknown one.
- [ ] 2.6 **Old customers.** It is decided what happens to those who pay an older price. DONE WHEN the owner's rule is written down.

## Task 3 of 15: Paying

START: always.
GOAL: people pay in few steps, and card data never touches your server.

- [ ] 3.1 **Their form.** Card fields are the payment company's page or fields. DONE WHEN no card number passes your server or your logs.
- [ ] 3.2 **What next.** The button says what happens and how much. The next page says what was bought. DONE WHEN three people said it right.
- [ ] 3.3 **Once.** A second press, a reload or a lost connection doesn't charge twice. Each request to pay carries its own key. DONE WHEN a test sends it twice, and one charge exists.
- [ ] 3.4 **Bank's extra step.** When the bank wants a check, the app waits and continues after it. DONE WHEN the test card for it works both ways.
- [ ] 3.5 **Refused card.** The message says what to do, keeps the form, and doesn't blame. DONE WHEN each kind of refusal was tried.
- [ ] 3.6 **Local ways.** Offer the ways to pay that your customers use. DONE WHEN the owner chose them from customers' answers.

## Task 4 of 15: Messages from the payment company

START: always.
GOAL: the app always knows the true state, late or twice as it may come.

- [ ] 4.1 **Real sender.** Check the signature of each message before reading it. DONE WHEN a false one is refused.
- [ ] 4.2 **Answer, then work.** Store it, answer at once, and do the work in a queue. DONE WHEN a slow job doesn't make the answer late.
- [ ] 4.3 **Twice.** Store the id of each message, and do nothing the second time. DONE WHEN the same one sent twice changes one thing.
- [ ] 4.4 **Any order.** Messages can arrive in any order. Read the state from the payment company when it matters. DONE WHEN a test with the wrong order ends right.
- [ ] 4.5 **Really done.** A message counts as done only when the app has changed what it had to. DONE WHEN a handler that fails is tried again, and somebody hears of it.
- [ ] 4.6 **Unknown kinds.** They are noted, not lost. DONE WHEN a new kind shows in the log.
- [ ] 4.7 **Live address.** The live address is set, and tried apart from the test one. DONE WHEN the first live message arrived.

## Task 5 of 15: Who has access

START: only if paying opens something.
GOAL: people get what they paid for, and nothing after it ends.

- [ ] 5.1 **One rule.** One place in the code turns the state into access. All screens and interfaces ask it. DONE WHEN a search finds no second rule.
- [ ] 5.2 **Every state.** Trial, paid, late, unpaid, ended, waiting for the first payment and paused each have an answer. DONE WHEN a test covers each.
- [ ] 5.3 **Late isn't gone.** A failed renewal gives some days with a clear notice before access ends. DONE WHEN the owner chose the number of days.
- [ ] 5.4 **Until the end.** Whoever cancels keeps what they paid for until the last day. DONE WHEN a test looks on the day before and the day after.
- [ ] 5.5 **Data stays.** When a plan ends, data is kept for a set time, and the person can take it out. DONE WHEN the time is on the page about ending.

## Task 6 of 15: Payments that fail

START: only if cards are charged again and again.
GOAL: people whose card ran out stay customers.

- [ ] 6.1 **Try again.** The payment company's repeated tries are switched on, with an end. DONE WHEN the owner has seen the setting.
- [ ] 6.2 **Tell them.** A mail on the first failure, and one or two later, with a link that opens the right place to change the card. DONE WHEN a test customer repaired it in one minute.
- [ ] 6.3 **In the app too.** A notice shows until it is repaired, and only to those who can repair it. DONE WHEN it goes away by itself.
- [ ] 6.4 **Bank asks.** When a renewal needs the customer's yes at the bank, they get a message with the way there. DONE WHEN the test card for it works.
- [ ] 6.5 **At the end.** After the last try, one clear state and one message. Paying again brings all back. DONE WHEN a test shows the way back.

## Task 7 of 15: Trials

START: only if you offer them.
GOAL: nobody is surprised by a first charge.

- [ ] 7.1 **Said before.** Length, the price after it, and the date of the first charge stand beside the button. DONE WHEN a stranger can say the date.
- [ ] 7.2 **Reminder.** A message some days before the end, with the way to stop. Stripe can tell the app three days before. DONE WHEN it was sent in a test with a moved clock.
- [ ] 7.3 **Card or no card.** Without a card, the trial ends quietly. With one, the first charge may fail. DONE WHEN both ways are tested.
- [ ] 7.4 **Once each.** One trial for each customer, by a rule that doesn't punish families or offices. DONE WHEN a second try gets a polite no.

## Task 8 of 15: Changing a plan

START: only if there is more than one.
GOAL: people know what they pay before they change.

- [ ] 8.1 **Up.** It starts at once, and the exact amount for today shows before the press. DONE WHEN the number shown is the number charged.
- [ ] 8.2 **Down.** It starts at the next period, or as the owner decided, and says what will be lost. DONE WHEN the date is shown.
- [ ] 8.3 **Too much for the smaller plan.** If somebody uses more than it allows, say what happens. Delete nothing by itself. DONE WHEN a test shows it.
- [ ] 8.4 **Credit.** If money becomes credit for later, say so in plain words. DONE WHEN it stands before the press.

## Task 9 of 15: Cancelling

START: only if people pay again and again.
GOAL: leaving is as easy as joining.

- [ ] 9.1 **Same way.** Whoever joined online can leave online, in few presses, without a call or a chat. DONE WHEN a stranger did it alone.
- [ ] 9.2 **Offer once.** One offer to stay is fine, and "no" works at the first press. DONE WHEN there is no second question in the way.
- [ ] 9.3 **Proof.** A message says that it ended, until when they have access, and that nothing more is charged. DONE WHEN it arrives at once.
- [ ] 9.4 **Back again.** Before the last day, one press undoes it. DONE WHEN a test shows it.
- [ ] 9.5 **Way back out for EU consumers.** Since June 19, 2026, sellers to consumers in the EU need an easy button to withdraw from an online contract where that right applies. Ask a lawyer whether yours is one. DONE WHEN the owner has the answer in writing.
- [ ] 9.6 **Reminders.** Some US states ask for a yearly reminder of a renewal. Ask a lawyer about the places where you sell. DONE WHEN the owner has the answer in writing.

## Task 10 of 15: Refunds and disputes

START: always.
GOAL: a mistake is repaired fast, and a dispute has an answer in time.

- [ ] 10.1 **Rule.** When people get money back is on one page, shown in full before they pay, and the app follows it. DONE WHEN page, terms and code agree.
- [ ] 10.2 **Doing it.** A refund, whole or part, is a few presses for the owner and a line in the record. DONE WHEN access and receipt change with it.
- [ ] 10.3 **Dispute comes.** The app hears of it, tells the owner the same day, and shows the last date for an answer. It is often 5 to 21 days. DONE WHEN a test dispute did all three.
- [ ] 10.4 **Proof at hand.** Date, terms that were accepted, use and receipts can be put together in one go. DONE WHEN a test file exists.
- [ ] 10.5 **Name on the statement.** The bank statement shows a name that customers know. DONE WHEN the owner has seen it on a real one.

## Task 11 of 15: Receipts and tax

START: always.
GOAL: each payment has a right document.

- [ ] 11.1 **Receipt.** Each payment sends one, and all are found in the account. DONE WHEN a test customer finds last month's.
- [ ] 11.2 **What must be on it.** Ask an accountant what your country and your customers' countries want on it, and in which numbers. DONE WHEN the owner has the answer in writing.
- [ ] 11.3 **Tax.** Where tax is due, it comes from the customer's place at each charge, not from the day they joined. DONE WHEN a customer who moved gets the right one.
- [ ] 11.4 **Never changed.** A sent document stays as it is. A mistake gets a second one that corrects it. DONE WHEN no code changes an old one.

## Task 12 of 15: Misuse

START: always.
GOAL: thieves and cheats find it dull here.

- [ ] 12.1 **Limits.** Few tries for each person, card and address in a short time. DONE WHEN a script is stopped.
- [ ] 12.2 **Discounts.** Codes have an end, a count and a limit for each customer. DONE WHEN a used one is refused.
- [ ] 12.3 **Clear fraud.** A payment that is surely fraud is refunded before a dispute comes, on the owner's word. DONE WHEN the steps are written down.
- [ ] 12.4 **Rights in the team.** Only named people can refund, change prices or see payments, with two-factor sign-in. DONE WHEN the list is short, and the owner has seen it.
- [ ] 12.5 **Keys.** Live keys are only on the live server, with the smallest rights, and are changed before going live. DONE WHEN a search of the history finds none.

## Task 13 of 15: The books

START: always.
GOAL: the app, the payment company and the bank tell the same story.

- [ ] 13.1 **Daily compare.** A job compares states and amounts with the payment company and reports each difference. It repairs nothing by itself. DONE WHEN a made-up difference was reported.
- [ ] 13.2 **Record.** Each change of money or access is kept with time, reason and who did it, and is never overwritten. DONE WHEN one customer's story can be read from start to end.
- [ ] 13.3 **Alerts.** No payments for longer than usual, many refusals, messages that fail. DONE WHEN a test alert arrived.
- [ ] 13.4 **Payouts.** The owner can see which payments are in a transfer to the bank. DONE WHEN one transfer was followed by hand.

## Task 14 of 15: Trying it all

START: always.
GOAL: each story was played before a customer plays it.

- [ ] 14.1 **Moved clock.** Play a trial, a renewal, a failed renewal, a change and an end with a clock that you can move. DONE WHEN each ended in the right state, with the right mail.
- [ ] 14.2 **Test cards.** Good, refused, bank's check, and fails later. DONE WHEN each has a test.
- [ ] 14.3 **In the pipeline.** The main stories run before each merge, with the test mode only. DONE WHEN a live key makes them stop.
- [ ] 14.4 **Somebody else.** A person who didn't build it buys, changes and cancels. DONE WHEN their stops are repaired.

## Task 15 of 15: Going live

START: only before the first real payment, or after a large change.
GOAL: the first real customer is not the test.

- [ ] 15.1 **Live things exist.** Products, prices, discounts and the address for messages exist in live mode. DONE WHEN a list compares both.
- [ ] 15.2 **Fixed version.** The version of the payment interface is named in the code. DONE WHEN it is the same in tests and live.
- [ ] 15.3 **Real purchase.** The owner buys, gets the receipt, cancels and refunds, with their own card. DONE WHEN the four steps left the right records.
- [ ] 15.4 **First week.** Somebody looks at each payment by hand. DONE WHEN notes for each day exist.
