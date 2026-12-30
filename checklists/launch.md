# Launch checklist for any project: 15 tasks for Claude Code

A general checklist for putting a website or app in front of real people. It knows nothing about this project, so audit first and skip what is already good. It touches security, speed, search and money only where a launch can fail on them.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Split the work: the agent does what is in the code, and the owner does what needs their accounts, money, name or lawyer. Mark each item with whose it is.
6. Never post, send mail to people, pay, change the domain or open the site to the public. Prepare it and hand it over.
7. Try load, failures and restores on a test copy, never on the live site or on somebody else's service.
8. If you can't check something, say so. Don't tick it.

## Task 1 of 15: Audit first

START: always, and before any code.
GOAL: the owner knows what must be ready, what can wait and who decides.

- [ ] 1.1 **Audit file.** Write docs/launch-audit.md: what is launched, for whom, in which countries and languages, and by which date. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **Must, should, later.** Sort what is open into three lists. "Must" holds only what would hurt a user, the money or the name. DONE WHEN the owner has agreed to the "must" list.
- [ ] 1.3 **Go or no go.** Write down what must be true on the day before, and who says go. DONE WHEN the list has at most ten lines that can be tested.
- [ ] 1.4 **Other people's services.** List each service that the launch needs, its limits and its plan. DONE WHEN each has a limit that fits the expected numbers.
- [ ] 1.5 **Quiet days.** Pick a day when somebody can watch, and stop other changes shortly before. DONE WHEN the date avoids holidays in your countries.

## Task 2 of 15: The main path, as a stranger

START: always.
GOAL: somebody new gets to the first useful result alone.

- [ ] 2.1 **Fresh account.** Go the whole way with a new account, on a phone and on a computer. DONE WHEN it works without help, and each stop is written down.
- [ ] 2.2 **Somebody else.** Two or three people who didn't build it try it while you watch and say nothing. DONE WHEN their stops are repaired or on a list.
- [ ] 2.3 **Every language.** The main path is tried in each language, with right-to-left if you have it. DONE WHEN no mixed text and no broken screen.
- [ ] 2.4 **What it is.** A stranger can say after a few seconds what the app does and for whom. DONE WHEN three people said it right.
- [ ] 2.5 **Empty and wrong.** Screens without data, wrong input, a lost connection and a missing page all say what to do next. DONE WHEN each was opened once.
- [ ] 2.6 **Test data out.** No test accounts, made-up reviews or filler text on the live site. DONE WHEN a search finds none.

## Task 3 of 15: Domain and addresses

START: always.
GOAL: the address works in every form, and nobody can lose it.

- [ ] 3.1 **Renewal.** The domain renews by itself, on a card that is valid, in an account with two-factor sign-in. DONE WHEN the owner has looked at it.
- [ ] 3.2 **All forms.** With and without www, http and https all end at one address with a valid certificate that renews by itself. DONE WHEN a test of the four passes.
- [ ] 3.3 **Old and test sites.** Test sites are closed to the public and to search engines. DONE WHEN a stranger can't open them.

## Task 4 of 15: Mail that arrives

START: only if the app sends mail.
GOAL: codes, receipts and answers reach the inbox.

- [ ] 4.1 **Signed.** SPF, DKIM and DMARC are set for the sending domain. Gmail asks for SPF or DKIM from everyone, and for all three above 5,000 messages a day to its users. DONE WHEN a test mail shows all three passed.
- [ ] 4.2 **Real inboxes.** Send each kind of mail to Gmail, Outlook and one more that your users have. DONE WHEN none is in spam, and it reads well on a phone.
- [ ] 4.3 **Out of testing.** The sending service allows mail to everyone, and its daily limit fits the launch. DONE WHEN the owner has seen the limit.
- [ ] 4.4 **Answers.** Replies reach a person. DONE WHEN a test reply was read.
- [ ] 4.5 **One press to leave.** News and offers have a link that ends them at once. DONE WHEN it works without signing in.

## Task 5 of 15: Backups

START: always, if the app stores anything.
GOAL: lost data can be brought back, and somebody has done it.

- [ ] 5.1 **They run.** The database and the files are saved every day, in another place than the server. DONE WHEN the newest one is less than a day old and not empty.
- [ ] 5.2 **Tried.** One backup was restored to a test place, and the app opened with it. DONE WHEN the date and the time it took are written down.
- [ ] 5.3 **Somebody hears.** A failed backup sends a message that arrives. DONE WHEN a failed run was tested.
- [ ] 5.4 **Whose.** One person owns this. DONE WHEN the name is in the audit.

## Task 6 of 15: Watching

START: always.
GOAL: the owner hears of trouble before users write.

- [ ] 6.1 **Errors.** Errors on the server and in the browser are collected, without passwords or personal data. DONE WHEN a test error arrived.
- [ ] 6.2 **Is it up.** A service outside your server opens the main page and one that uses the database, every few minutes. DONE WHEN switching the test site off sent a message.
- [ ] 6.3 **Jobs.** Scheduled jobs and queues send a message when they stop or grow. DONE WHEN a stopped job was noticed.
- [ ] 6.4 **Full.** A message before the disk, the memory or a plan's limit is full. DONE WHEN the limits are set.
- [ ] 6.5 **Few alerts.** Each message needs an act. The rest goes to a list. DONE WHEN the owner has agreed to them.

## Task 7 of 15: More visitors than usual

START: always.
GOAL: a busy hour makes the app slower, not broken.

- [ ] 7.1 **Expected number.** Write down how many visitors an hour you expect, and what ten times that would be. DONE WHEN the number is in the audit.
- [ ] 7.2 **Tried with load.** On a test copy with real sizes, play the main path with that number. DONE WHEN the first thing that gives way is known.
- [ ] 7.3 **Limits.** Sign-in, codes, search and uploads have a limit for each person. DONE WHEN a script is stopped, and a normal user isn't.
- [ ] 7.4 **Polite failure.** When something is too busy, the app says so and doesn't try again in an endless loop. DONE WHEN repeated tries wait longer each time.
- [ ] 7.5 **Something to switch off.** Heavy extras can be switched off without a deploy. DONE WHEN it was tried.
- [ ] 7.6 **Bills.** Services that charge by use have a limit or an alert. DONE WHEN a surprise bill has a ceiling.

## Task 8 of 15: Going live and going back

START: always.
GOAL: each change can be taken back in minutes.

- [ ] 8.1 **One command.** Deploying is one known command or button, and the steps are written down. DONE WHEN somebody else could do it.
- [ ] 8.2 **Way back.** The last version can be brought back quickly, and that was tried. DONE WHEN the time it took is written down.
- [ ] 8.3 **Database first.** Changes to the database fit the old and the new version. DONE WHEN going back loses no data.
- [ ] 8.4 **A few first.** Open to a small group, one city or one country, then to more. DONE WHEN the audit names the groups and what must be true between them.
- [ ] 8.5 **Secrets.** Live keys are new, live only on the server and were never in the code. DONE WHEN a search of the history finds none.

## Task 9 of 15: Rules and trust

START: always.
GOAL: people know who you are and what happens to their data.

- [ ] 9.1 **Privacy page.** It says what the app really does. A lawyer reads it. DONE WHEN it opens from every page and at sign-up.
- [ ] 9.2 **Terms.** They cover price, ending, refunds and what isn't allowed. A lawyer reads them. DONE WHEN the owner has the lawyer's word.
- [ ] 9.3 **Cookies.** Where the law asks for a yes, nothing that needs one is set before it. DONE WHEN a fresh visit shows only what is needed.
- [ ] 9.4 **Contact.** A name, an address and a way to reach a person. DONE WHEN a test message was answered.
- [ ] 9.5 **Security basics.** Go through a security checklist before strangers come. DONE WHEN each open point has the owner's decision.

## Task 10 of 15: Money

START: only if people pay.
GOAL: the first real payment works, and so does the first refund.

- [ ] 10.1 **Account open.** The payment company has confirmed the business, and payouts are set. DONE WHEN the owner has seen it.
- [ ] 10.2 **One real payment.** The owner buys once with a real card and refunds it. DONE WHEN money, receipt and access are right, both ways.
- [ ] 10.3 **Prices agree.** Price page, checkout, mail and terms say the same. DONE WHEN one comparison, no difference.

## Task 11 of 15: Found and shared

START: always.
GOAL: a link looks right, and search engines may come in.

- [ ] 11.1 **Open to search.** The "keep out" setting from building is gone from public pages, and the sitemap is there. DONE WHEN a check of three pages passes.
- [ ] 11.2 **Preview.** Title, text and a picture of 1200 by 630 pixels for the home page and the pages that people share. DONE WHEN test links in two apps look right.
- [ ] 11.3 **Icon.** The small icon shows in the browser and on a phone's home screen. DONE WHEN both were looked at.
- [ ] 11.4 **Numbers.** Sign-ups, first useful results and where people came from are counted. DONE WHEN a test visit shows in each.

## Task 12 of 15: Ready for people

START: always.
GOAL: every message in the first days gets an answer from a person.

- [ ] 12.1 **One place.** One address or button for help and ideas, easy to find in the app. DONE WHEN a test message arrived.
- [ ] 12.2 **Answers ready.** Short true answers to the ten likely questions: price, data, safety, what is missing. DONE WHEN the owner has read them.
- [ ] 12.3 **Trouble messages.** Ready texts for "we're looking", "part of it is down" and "it's repaired", with the time of the next message. DONE WHEN they are where the owner can reach them if the site is down.
- [ ] 12.4 **Who watches.** Names and hours for the first three days. DONE WHEN nobody is alone for longer than they can be.

## Task 13 of 15: Telling people

START: always.
GOAL: the right people hear of it, in the owner's own words.

- [ ] 13.1 **Quiet launch first.** Friends first, then a small group of strangers, then everyone. DONE WHEN what each group said is written down.
- [ ] 13.2 **One or two places.** Choose where your users already are, and read the rules there. DONE WHEN the list has at most three.
- [ ] 13.3 **Texts ready.** One short text for each place, written as you talk: what it does, for whom, what is still rough. DONE WHEN the owner has approved each. The agent posts nothing.
- [ ] 13.4 **True words.** No invented numbers, users or praise. No asking for votes. DONE WHEN each claim has a source.
- [ ] 13.5 **Your own list.** Mail to people who asked to hear from you, and to nobody else. DONE WHEN the list shows when each said yes.

## Task 14 of 15: The day

START: on the day.
GOAL: calm hands and short ways.

- [ ] 14.1 **Last look.** Go or no go list, newest backup, alerts on, a fresh sign-up. DONE WHEN each line has a time.
- [ ] 14.2 **Hands off.** Only repairs go live. DONE WHEN the list of changes for the day is short.
- [ ] 14.3 **Answer.** Reply fast and kindly in the first hours. DONE WHEN no question is older than the owner's own limit.
- [ ] 14.4 **Write it down.** What happened, when, and what people asked. DONE WHEN the notes exist the same evening.

## Task 15 of 15: The week after

START: in the first week.
GOAL: you know whether people got what they came for.

- [ ] 15.1 **Repair and say so.** Repair what people reported, and tell them. DONE WHEN each reporter got an answer.
- [ ] 15.2 **Look at the path.** How many came, signed up, got the first result and came back. DONE WHEN the biggest loss is named.
- [ ] 15.3 **Where from.** Which place brought people who stayed. DONE WHEN the next step uses it.
- [ ] 15.4 **Take away.** Test switches, extra rights and temporary limits are gone. DONE WHEN the list is empty.
- [ ] 15.5 **Next launch.** Each larger feature or city is a small launch again. DONE WHEN the date and the group are chosen.
