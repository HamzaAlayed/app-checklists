# Privacy and legal pages checklist for any project: 16 tasks for Claude Code

A general checklist for people's data and for the pages that explain it. It isn't legal advice, and a lawyer has to confirm the wording and which laws apply. It knows nothing about this project, so start with the map of the data.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. You may draft a page from what the code does. Mark each draft "not checked by a lawyer" until one has read it, and publish nothing.
6. Don't state what the law is. Write the question for the lawyer, with what the app does today.
7. Never delete, export or send real people's data to try something. Use a made-up person on a test copy.
8. Never accept an agreement, sign, or answer an authority or a user for the owner.
9. Don't copy another company's page. Its text describes its own app and belongs to it.

## Task 1 of 16: A map of the data

START: always, and before any code or text.
GOAL: the owner and a lawyer can see what the app really does with people's data.

- [ ] 1.1 **Audit file.** Write docs/privacy-audit.md: each kind of personal data, whose it is, where it comes from, why it is needed, where it is kept and who sees it. DONE WHEN the owner can read it in ten minutes.
- [ ] 1.2 **Hidden places.** Look in logs, error reports, backups, exports, mail, chats, test copies and analytics too. DONE WHEN each was opened and looked at.
- [ ] 1.3 **Data about people who didn't sign up.** List data that came from others, from public pages or from uploads. DONE WHEN the source of each is written down.
- [ ] 1.4 **Where people live.** List the countries of the users and of the company. DONE WHEN the lawyer knows which laws to look at.
- [ ] 1.5 **Questions for the lawyer.** Collect them in one list, each with what the app does today. DONE WHEN the owner has sent it, or decided not to.
- [ ] 1.6 **Order.** Mark each item below Applies, Already good, or Doesn't apply. DONE WHEN the owner has said which tasks to start.

## Task 2 of 16: Keep less

START: always.
GOAL: the app has only the data that it needs.

- [ ] 2.1 **Each field.** Ask of each field: what breaks without it? Remove it or make it optional if nothing does. DONE WHEN each field has a reason in the audit.
- [ ] 2.2 **One purpose.** Data collected for one thing isn't used for another without asking. DONE WHEN a new use needs the owner's word.
- [ ] 2.3 **Exact enough.** A year in place of a birth date, a city in place of a place on the map, where that is enough. DONE WHEN the fields say it.
- [ ] 2.4 **Old extras.** Fields, tables and exports that nobody uses are on a list for deleting. DONE WHEN the owner has decided about each.

## Task 3 of 16: The privacy page

START: always.
GOAL: a normal person understands what happens to their data.

- [ ] 3.1 **What it must say.** Who you are and how to reach you, what you collect and why, on what legal ground, who gets it, other countries, how long, people's rights, where to complain, and whether a machine decides about them. DONE WHEN each point has its lines, or a reason why not.
- [ ] 3.2 **True.** Each sentence is checked against the audit and the code. DONE WHEN no company, cookie or use is missing or made up.
- [ ] 3.3 **Data from elsewhere.** It names where data came from that people didn't give you. DONE WHEN the sources of the audit are there.
- [ ] 3.4 **Plain.** Short sentences, headings, and the most important things first. DONE WHEN three people could say what you do with their mail address.
- [ ] 3.5 **In each language.** It exists in the languages of the app, and it says which one counts. DONE WHEN a lawyer has seen how that is worded.
- [ ] 3.6 **Where.** Linked from each page, at sign-up and in the app. DONE WHEN it opens without an account.
- [ ] 3.7 **Date.** It shows its date, and old versions are kept. DONE WHEN the version from last year can be found.

## Task 4 of 16: The terms page

START: always, if people have accounts or pay.
GOAL: both sides know what is promised.

- [ ] 4.1 **What it covers.** Who the contract is with, what the service does, price and renewal, ending, refunds, what isn't allowed, who owns what, limits of duty, which law. DONE WHEN each point has its lines, or a reason why not.
- [ ] 4.2 **Fits the app.** Prices, trials, limits and ending are the same as in the app and on the price page. DONE WHEN a comparison finds no difference.
- [ ] 4.3 **Fair.** No surprise hidden deep in the text. The hard points are also said where they matter. DONE WHEN the owner can say the three hardest points aloud.
- [ ] 4.4 **Real yes.** People see the terms before they agree, by an act of their own. No box is ticked beforehand. DONE WHEN the time and the version of each yes are stored.
- [ ] 4.5 **Changes.** People hear of an important change before it counts. DONE WHEN the way is written down and was tried.
- [ ] 4.6 **Lawyer.** A lawyer in the right country has read it. DONE WHEN the name and the date are in the audit.

## Task 5 of 16: Cookies and counting

START: only if the app sets cookies or counts visits.
GOAL: nothing that needs a yes happens before it.

- [ ] 5.1 **List.** Each cookie and each stored item: name, who sets it, why, how long. DONE WHEN a fresh visit shows none that isn't listed.
- [ ] 5.2 **Needed or not.** Call "needed" only what the app can't work without. DONE WHEN counting and ads aren't in that group.
- [ ] 5.3 **Before the yes.** Without a yes, no script or request that needs one runs. DONE WHEN the network view of a fresh visit is clean.
- [ ] 5.4 **Same buttons.** "Accept" and "refuse" stand side by side on the first screen, with the same size and contrast. DONE WHEN a picture shows it on a phone.
- [ ] 5.5 **Change your mind.** A link on each page opens the choice again. DONE WHEN taking the yes back stops it on the next page.
- [ ] 5.6 **No need, no banner.** If nothing needs a yes, show no banner. DONE WHEN the owner and the lawyer agree.

## Task 6 of 16: Messages to people

START: only if the app sends mail, texts or notices.
GOAL: people get only what they agreed to.

- [ ] 6.1 **Two kinds.** Keep messages about the service apart from offers. DONE WHEN each template is marked as one of them.
- [ ] 6.2 **Yes for offers.** An offer goes only to those who said yes. That box is separate from the terms, and empty. DONE WHEN the time and the words of the yes are stored.
- [ ] 6.3 **Out.** Each offer has a link that ends them, without signing in. DONE WHEN one press ends it at once.
- [ ] 6.4 **Bought lists.** None are used. DONE WHEN the source of each address is known.

## Task 7 of 16: When people ask about their data

START: always.
GOAL: a request gets a right answer in time.

- [ ] 7.1 **One way in.** A mail address or a form that a person reads. Requests can also come by chat or by phone. DONE WHEN a test request was found and answered.
- [ ] 7.2 **Take it out.** The person gets a copy of their data in a common format. DONE WHEN a test account's file holds all places from the audit.
- [ ] 7.3 **Repair.** People can correct what is wrong, in the app or by asking. DONE WHEN it changes everywhere.
- [ ] 7.4 **Right person.** Check who asks, without collecting new papers where signing in is enough. DONE WHEN the steps are written down.
- [ ] 7.5 **Other people in it.** Data of others is taken out before sending. DONE WHEN a test file shows it.
- [ ] 7.6 **Diary.** Each request has a date, a limit and an end. DONE WHEN none is late.

## Task 8 of 16: Deleting an account

START: only if people have accounts.
GOAL: deleted means deleted, and people know what stays.

- [ ] 8.1 **In the app.** People can start it alone, and see before what goes, what stays and why. DONE WHEN a stranger did it.
- [ ] 8.2 **Everywhere.** It reaches files, search, caches, lists of mails and other companies. DONE WHEN a search for the test person finds only what must stay.
- [ ] 8.3 **Backups.** Copies there run out after a set time, and nobody uses them in between. Say so. DONE WHEN the time is on the privacy page.
- [ ] 8.4 **Must stay.** What the law wants you to keep, such as invoices, is kept apart, with an end date. DONE WHEN the lawyer or accountant has named the time.
- [ ] 8.5 **Others who got it.** Tell the companies that got the data to delete it too. DONE WHEN the list from the audit was followed.
- [ ] 8.6 **Proof.** The person gets a message when it is done. DONE WHEN it arrived in a test.

## Task 9 of 16: How long

START: always.
GOAL: each kind of data has an end.

- [ ] 9.1 **A time for each.** The audit gives each kind of data a time or a rule for its end. DONE WHEN the owner has agreed to each.
- [ ] 9.2 **By itself.** A job deletes what is over its time, and reports counts. DONE WHEN it was tried on a copy first, and the owner said yes to the live run.
- [ ] 9.3 **Sleeping accounts.** Decide what happens after a long time without a visit, and write to people before. DONE WHEN the rule is on the privacy page.
- [ ] 9.4 **Logs.** They have a time too, and hold no passwords or codes. DONE WHEN a search finds none.

## Task 10 of 16: Companies that get the data

START: only if other companies store or handle it.
GOAL: you know who has it and under which promise.

- [ ] 10.1 **List.** Each company, what it gets, why, and in which country. DONE WHEN code and list match.
- [ ] 10.2 **Agreement.** A data agreement is in place with each. Most offer one. The owner signs or accepts, never the agent. DONE WHEN the date is in the list.
- [ ] 10.3 **Their helpers.** You know which other companies they use, and hear of changes. DONE WHEN the address for that news is one that is read.
- [ ] 10.4 **Other countries.** Data that leaves its region needs a legal way. Ask the lawyer which. DONE WHEN it is written beside each company.
- [ ] 10.5 **Send less.** Nothing goes that they don't need. No names or mail addresses in analytics. DONE WHEN a look at real requests shows it.
- [ ] 10.6 **Leaving.** When you stop using one, the data there is deleted. DONE WHEN the proof is kept.

## Task 11 of 16: Features with AI

START: only if a model reads or makes something.
GOAL: people know that it is AI and what it gets.

- [ ] 11.1 **Said.** The app says so where it happens. DONE WHEN it stands before the first answer.
- [ ] 11.2 **On the page.** The privacy page names the company, the purpose, and whether it trains on the data. DONE WHEN the company's own terms say the same.
- [ ] 11.3 **Decisions.** If a machine alone decides something important about a person, ask the lawyer first. DONE WHEN the answer is in writing.

## Task 12 of 16: Children and sensitive data

START: only if children may use it, or it holds health, faith, politics, money trouble or similar.
GOAL: the risk is known before the feature exists.

- [ ] 12.1 **Do you need it.** Find a way without it first. DONE WHEN the audit says why it can't be left out.
- [ ] 12.2 **Lawyer first.** Nothing is built before a lawyer has answered. DONE WHEN the answer is in writing.
- [ ] 12.3 **Closed more tightly.** Fewer people see it, each look is recorded, and it is encrypted. DONE WHEN the list of people is short.
- [ ] 12.4 **Age.** Say from which age the app may be used, and do what the law asks below it. DONE WHEN the lawyer has seen it.

## Task 13 of 16: What users post

START: only if users can post, upload or describe other people.
GOAL: harm can be reported and stopped.

- [ ] 13.1 **Rules.** What isn't allowed stands on one page, in plain words. DONE WHEN it is linked where people post.
- [ ] 13.2 **Report.** Each post can be reported in few presses, also without an account. DONE WHEN a test report arrived.
- [ ] 13.3 **Act.** Somebody looks within a set time, writes down what was done and why, and the person who posted can answer. DONE WHEN the steps were tried once.
- [ ] 13.4 **Rights.** Whose picture or text it is stays clear, and what the app may do with it. DONE WHEN the terms and the upload screen agree.
- [ ] 13.5 **Wrong facts.** A person or a business described in the app can have mistakes corrected. DONE WHEN the way is easy to find.

## Task 14 of 16: When data leaks

START: always.
GOAL: on the worst day, everyone knows the first steps.

- [ ] 14.1 **One page.** Who decides, who writes, the lawyer, the authority, how to close the leak and keep proof. DONE WHEN it can be read when the site is down.
- [ ] 14.2 **First notes.** A form for time, what, whose, how many, what was done. DONE WHEN it was filled in for a made-up case.
- [ ] 14.3 **Every case.** Small ones are written down too, with why they weren't reported. DONE WHEN the list exists.
- [ ] 14.4 **To people.** A draft in plain words: what happened, what it means for them, what they can do. DONE WHEN the lawyer has seen it.

## Task 15 of 16: Selling and who you are

START: only if you sell to the public.
GOAL: buyers find what the law gives them.

- [ ] 15.1 **Who you are.** Name, address, registration and contact stand where the law of your country wants them. DONE WHEN the lawyer has confirmed the list.
- [ ] 15.2 **Withdrawing.** Sellers to EU consumers need an easy button for it since June 19, 2026, where that right applies. DONE WHEN the lawyer has said whether it applies.
- [ ] 15.3 **Everyone can use it.** The EU has accessibility rules for online shops and some other services, with relief for the smallest companies. Ask whether you are covered. DONE WHEN the answer is in the audit.
- [ ] 15.4 **Honest.** No false hurry, made-up reviews or hidden costs. DONE WHEN each claim on the page has a proof.

## Task 16 of 16: Keep it true

START: always.
GOAL: pages and app still agree next year.

- [ ] 16.1 **Question at each change.** The template for pull requests asks: new data, new company, new cookie? DONE WHEN a yes leads to the audit file.
- [ ] 16.2 **Twice a year.** Go through the map, the companies and the times. DONE WHEN the date and what changed are in the audit.
