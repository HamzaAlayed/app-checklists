# Support and help checklist

Review how a running service helps the people who use it: help content, contact routes, request handling, what support staff can change on an account, and status and change notices. Hours, response targets, notice periods and staffing are the owner's decisions.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use a test workspace of each support tool, test inboxes and synthetic customers. Never contact a real customer, write to a live queue, post to the real status page or read raw tickets. Ask the owner for a redacted request sample and for evidence of live settings.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 7: Map support

START: when people use the service.

GOAL: know every way people ask for help, who answers and what goes wrong most.

- [ ] 1.1 **Channels.** List every route by which people ask for help: help pages, forms, email addresses, chat, phone numbers and social accounts. Record each route's owner, hours and published promise. DONE WHEN every help address, link and number found in the app, the public site and outgoing messages appears in the list with an owner, and each route with no owner or no stated hours is flagged.
- [ ] 1.2 **Request sample.** Ask the owner for a redacted sample of recent requests over a stated period. Sort it by topic, channel and outcome. DONE WHEN the audit gives the period, the count per topic and per channel and the share resolved, reopened and unanswered, and the report holds no personal data.
- [ ] 1.3 **Tools and access.** List each support tool, such as the help desk, chat, admin panel and call recording. For each one record the customer data it shows and the account actions it allows. DONE WHEN every tool has a row with its data, actions and owner, and the rows match what a test agent account can open and do in each tool's test workspace.
- [ ] 1.4 **Priorities.** Classify every later item and rank lockouts, unsafe account changes and unanswered routes first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 7: Self-service help

START: when help pages or in-app guidance exist.

GOAL: let people solve common problems without waiting for a reply.

- [ ] 2.1 **Top tasks.** Compare the help content with the most frequent topics in the 1.2 sample. Add the account tasks people cannot afford to get stuck on: sign-in recovery, billing, cancelling, export and deletion. DONE WHEN a tester can finish each top topic and each of those account tasks in the test copy by following its article or in-app answer alone, or the gap is listed with an owner.
- [ ] 2.2 **Upkeep.** Give every help article and saved reply an owner and a review date. Check the affected articles and saved replies whenever a feature, price or policy changes. DONE WHEN a list shows the owner and review date of every article and saved reply with overdue ones marked, and a seeded test article that names a retired screen and an old price is caught by the check the team runs when a feature changes.
- [ ] 2.3 **Finding help.** Search the help content with the words customers use in the 1.2 sample. Follow the help link from each screen and error message tied to a top topic. DONE WHEN each top topic's own words return its article among the first results, and each sampled screen or error links to that article instead of the help home page.
- [ ] 2.4 **Plain words.** Write each sampled article for its reader: short words, short sections, active voice and steps in the order the reader takes them. DONE WHEN a reviewer's marked copy of each sampled article shows that every step starts with the action the reader takes, the steps follow the order of the screens, and every screen and button is called what the app calls it.
- [ ] 2.5 **Article feedback.** Put a short "Did this help?" control on each article and send the answers to the article's owner. DONE WHEN a test "no" with a comment reaches the owner's test queue with the article's address, and the audit lists the lowest-rated articles with a decision for each.

## Task 3 of 7: Contact routes

START: when users can contact the team.

GOAL: let anyone reach a person, including someone who cannot sign in.

- [ ] 3.1 **Locked-out route.** Follow the route for a person who cannot sign in and no longer controls the account's email address or second factor. DONE WHEN a synthetic customer in that state can open a request, it reaches the queue that handles account recovery, and it cannot be completed without the proof set in 5.1.
- [ ] 3.2 **Expectations.** Show each route's hours beside it. Acknowledge every request with a reference. Outside the stated hours, say when a person will be available. DONE WHEN a test request on each route returns an acknowledgement whose reference finds that request in the test queue, and one sent outside the stated hours is told when the route reopens.
- [ ] 3.3 **Context without secrets.** Have the contact form collect what staff need to find the problem: an account reference, the page, the device and any error reference. Tell people not to send passwords, card numbers or sign-in codes, and never ask for personal details on a public channel. DONE WHEN a signed-in test request arrives with those fields filled in without the customer typing them, the form shows the warning, and every saved reply for a public channel moves the conversation to a private route before asking for any detail.
- [ ] 3.4 **Alternative channels.** Offer more than one way to reach a person, so that someone who cannot use the phone and someone who cannot use live chat each have a route. Record the owner's decision on which channels to staff. DONE WHEN the contact page lists at least two routes to a person, at least one needs no voice call and one needs no live typing, and a test request by each reaches a staffed test queue.
- [ ] 3.5 **Automated replies.** Check what happens when a chatbot, an auto-reply or a phone menu cannot help. DONE WHEN a test conversation in which the chatbot fails three times in a row is shown how to reach a person, and a reply to each automated message either reaches a queue or returns a message naming a working route.
- [ ] 3.6 **Form abuse.** Protect the contact form from automated submissions without shutting out real people. Make sure the acknowledgement cannot be used to send mail to strangers. DONE WHEN a scripted burst of submissions is limited, a keyboard-only user and a screen reader user can still submit, and a burst naming one unrelated address as the sender delivers to it no more than the set number of acknowledgements, none of them repeating the submitted text or links.

## Task 4 of 7: Handling requests

START: when requests arrive.

GOAL: get each request to the right person and finish it.

- [ ] 4.1 **Triage.** Define request categories and urgency levels and name the owner each one routes to. Route security reports, payment disputes and lockouts to their owners instead of leaving them in the general queue. DONE WHEN a synthetic security report, billing dispute and lockout sent through the general route each reach their owner's test queue at the right urgency, and a request that fits no category is assigned to a person within the set time.
- [ ] 4.2 **Response targets.** Record the owner's decision on a target for first reply and for resolution on each channel. Measure both from the request records. DONE WHEN a report for a stated period shows the share of requests that met each target per channel, a second calculation from the same records gives the same figures, and a synthetic request left past its target warns a test responder.
- [ ] 4.3 **Handoff to engineering.** Pass confirmed bugs from the support tool to the issue tracker with the steps, the environment, an account reference and the error reference. Keep the customer's personal details out of the tracker. DONE WHEN a synthetic bug request creates one linked issue with those fields, an engineer reproduces it in the test copy without asking the customer again, and the issue holds no customer name, email address or attachment.
- [ ] 4.4 **Closing the loop.** When a fix or a decision lands, tell every customer whose request is linked to it. DONE WHEN closing a test issue linked to two synthetic requests brings both back to an agent or notifies both customers, each reply names the outcome, and a decision not to fix is also sent.
- [ ] 4.5 **Cover.** Check that every published route is watched during its stated hours, through leave, holidays and staff changes. DONE WHEN a test message to each published address and form reaches a queue with a named person or rota for that day, no route delivers to a former member of staff or an unread mailbox, and the rota shows cover for the next planned absence.

## Task 5 of 7: Safe account help

START: when staff can change a customer's account or receive customer data in requests.

GOAL: make sure a support request cannot be used to take over an account or leak data.

- [ ] 5.1 **Identity before changes.** Define the proof staff must obtain before they use a support tool to change an email address, reset a password or second factor, or disclose account data. Do not accept answers that someone else could guess or look up as the only proof. Notify the account holder at the existing address after any such change. DONE WHEN a test requester who knows the customer's name, email address and public details but lacks the proof is refused each action in the test workspace or a scripted rehearsal, a customer with the proof succeeds, and the change sends a notice to the old address with a way to report it.
- [ ] 5.2 **Secrets in tickets.** Remove passwords, card numbers, sign-in codes and identity documents that customers send, from the ticket, its attachments and every copy passed to other tools. DONE WHEN a synthetic request holding a test card number, a test password and a test identity document is redacted in the test workspace, a search of the ticket store, notification emails and linked issue finds none of the three markers, and the reply asks the customer not to send them again.
- [ ] 5.3 **Ticket retention.** Check that the retention schedule names the support tool's tickets, attachments, call recordings and chat transcripts, and that the tool applies it. Record the owner's decision on each period. DONE WHEN a synthetic ticket with an attachment, aged past its period, is deleted or anonymised by the tool's own job in the test workspace, its attachment and any recording go with it, and a ticket still inside its period is kept.

## Task 6 of 7: Status and change notices

START: when people depend on the service.

GOAL: make sure people hear about outages and changes from the team first.

- [ ] 6.1 **Status page.** Publish a status page that shows the current state and past incidents and lets people subscribe to updates. Link it from the app, the help pages and the sign-in page. DONE WHEN a signed-out visitor reaches it from each of those places, a test incident posted to the status tool's test page shows its updates in time order and reaches a test subscriber, and a closed incident stays in the history with its dates.
- [ ] 6.2 **Status where people look.** Show an active incident on the help and contact pages and to agents in the support tool, so people see it before they write in. DONE WHEN a test incident puts a notice with a link to the status page on the help home page and the contact form in the test copy, a test agent sees the same incident in the support tool, and the notice clears when the incident closes.
- [ ] 6.3 **Planned maintenance.** Announce planned downtime ahead of time on the status page and to subscribers. Give the start, the expected length and what will not work, with the time zone named. Record the owner's decision on how much notice to give. DONE WHEN a scheduled test maintenance appears on the status page before it starts, a test subscriber receives the notice with a start time and zone, and the page shown during the window says when the service will be back.
- [ ] 6.4 **Change log.** Keep dated notes of user-visible changes, written for users, and link them from the app. DONE WHEN each of the last three user-visible releases has a dated entry that matches the behaviour in the test copy, a signed-in user reaches the notes from a link in the app, and no sampled entry is a raw commit message.
- [ ] 6.5 **Removals.** Before removing a feature or changing it in a way that breaks existing use, tell affected users what is changing and why, what they need to do and what happens to their data. Record the owner's decision on the notice period and send a reminder before the date. DONE WHEN a rehearsal in the test copy notifies only the accounts that used the feature, the notice names the date, the replacement or export route and what happens to the data, a reminder follows before the date, and the export route works until then.

## Task 7 of 7: Learn from support

START: after a period of handled requests.

GOAL: reduce the causes of contact.

- [ ] 7.1 **Top causes.** For each recurring topic in the request records, name an owner and record a decision: fix the product, improve the help content or accept the contact. Rank topics by the share of users affected and the cost of handling. DONE WHEN each top topic for a stated period has an owner, a dated decision and a linked change or reason, and for a topic with a shipped fix the count after the fix is compared with the count before.
- [ ] 7.2 **Repeat contacts.** Count requests that were reopened and customers who wrote again about the same problem. Review a sample of them. DONE WHEN a report for a stated period shows both counts beside the total, a synthetic request that is closed and then answered by the customer is counted as reopened and not as new, and each sampled repeat has a recorded cause.
- [ ] 7.3 **Satisfaction.** Ask for a short, optional rating after a request is resolved. Never make the customer answer before they can read the reply or open a new request. DONE WHEN a resolved test request sends one invitation, a customer who ignores it gets no reminder and the same service, a test low rating with a comment reaches a named reviewer, and the report gives the number of responses beside the score.
- [ ] 7.4 **Close the audit.** Update the support audit with observed results, owners and deferred risks. DONE WHEN every later number retains evidence or a reason, unresolved items stay Open or Unverified, and the date, revision and environment tested are explicit.
