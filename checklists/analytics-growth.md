# Analytics and growth checklist for any project: 15 tasks for Claude Code

A general checklist for counting what matters and growing a website or app honestly. It knows nothing about this project, so audit first and skip what is already good. Small apps need few of these tasks.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Never invent a number. If there is no data, say so and say what would give it. Show counts beside every percentage.
6. Don't write to users, post, spend money, or open accounts with new tools. Prepare it and hand it over.
7. Ask before adding a tool that collects data about people. One tool that is used beats three that aren't.
8. No tricks: no false hurry, no hidden costs, no way out that is hard to find.

## Task 1 of 15: Audit first

START: always, and before any code.
GOAL: the owner knows which questions the numbers must answer.

- [ ] 1.1 **Questions first.** Ask the owner for the five decisions that they must make in the next months. Write docs/analytics-audit.md around them. DONE WHEN each number below serves one of them.
- [ ] 1.2 **What is counted today.** List the tools, what each collects, who looks at it and whether it is right. DONE WHEN the owner can read it in five minutes.
- [ ] 1.3 **What is missing.** For each question, say whether today's numbers answer it. DONE WHEN the gaps are in order of use.
- [ ] 1.4 **Stage.** Say where the app is: does anyone need it, do they come back, do they tell others, do they pay, does it grow. DONE WHEN the work fits that stage, and later ones wait.
- [ ] 1.5 **Order.** Mark each item below Applies, Already good, or Doesn't apply. DONE WHEN the owner has said which tasks to start.

## Task 2 of 15: The few numbers that matter

START: always.
GOAL: everybody knows the one number to move now, and what it means.

- [ ] 2.1 **The number of value.** Choose the act that shows somebody got what they came for, such as an order that arrived. Say how often a happy user does it. DONE WHEN it is one sentence, and the owner agrees.
- [ ] 2.2 **First useful result.** Define the moment when a new person first gets it, and by when after signing up. DONE WHEN it can be counted from the data.
- [ ] 2.3 **One main number now.** One number for this stage, with two or three beside it that must not get worse. DONE WHEN they stand at the top of the page with numbers.
- [ ] 2.4 **Same words.** Write down what each number counts, over which time, and what it leaves out. DONE WHEN two people get the same result.

## Task 3 of 15: A plan of what to count

START: always.
GOAL: a short list of events, each with a reason.

- [ ] 3.1 **Short list.** Start with the handful of steps from first visit to first useful result and coming back. DONE WHEN each event answers a question from the audit.
- [ ] 3.2 **One file.** A file in the repository names each event: when it is sent, from where, with which fields, and who asked for it. DONE WHEN code and file match, and a test checks it.
- [ ] 3.3 **Names.** One form for all, such as object and act in small letters. A name never holds an id or a number. DONE WHEN a list of names reads clearly.
- [ ] 3.4 **Fields.** Each has a type and allowed values. DONE WHEN a wrong value is refused or reported.
- [ ] 3.5 **Changes.** A changed meaning gets a new name or version, and the date is written down. DONE WHEN old and new aren't mixed in one line.

## Task 4 of 15: Sending events

START: always.
GOAL: what is counted really happened.

- [ ] 4.1 **Server for facts.** Sign-up, payment, order and cancel are sent by the server after they are saved. DONE WHEN the count matches the database.
- [ ] 4.2 **Browser for ways.** Clicks and pages come from the browser. DONE WHEN losing some changes no decision.
- [ ] 4.3 **Same person.** Visits before sign-up are joined to the account after it, only if privacy rules allow it. DONE WHEN one test person is one person.
- [ ] 4.4 **Not in the way.** Counting never slows or breaks a screen. DONE WHEN the app works with the tool blocked.
- [ ] 4.5 **Not twice.** A repeated request or a reloaded page doesn't count again. DONE WHEN a test shows it.

## Task 5 of 15: Numbers you can trust

START: always.
GOAL: the owner can decide on them.

- [ ] 5.1 **Leave out yourselves.** Your team, tests, bots and the coding agent don't count. DONE WHEN a test visit from the team doesn't show.
- [ ] 5.2 **Compare.** Once a month, compare sign-ups and payments with the database or the payment service. DONE WHEN the difference is known and explained.
- [ ] 5.3 **Test and live apart.** Test copies send to another place, or nowhere. DONE WHEN live numbers hold no test event.
- [ ] 5.4 **Broken counting.** A message comes when an important event stops. DONE WHEN it was tried.
- [ ] 5.5 **One time zone.** Days begin at the same hour in every report. DONE WHEN it is written on the page.

## Task 6 of 15: Respect people

START: always.
GOAL: you count what you need, with permission where it is needed.

- [ ] 6.1 **Ask first.** Where the law asks for a yes, nothing is counted in the browser before it, and "no" is as easy as "yes". DONE WHEN a fresh visit with "no" sends nothing that needs a yes.
- [ ] 6.2 **No names.** No name, mail, phone or free text goes to an analytics tool, also not in addresses, titles or search words. DONE WHEN a look at real requests finds none.
- [ ] 6.3 **Less.** Leave out fields that no question needs. Choose the shortest time for keeping that still works. DONE WHEN the time is set in the tool.
- [ ] 6.4 **Say it.** The privacy page names the tools and why. DONE WHEN the owner has seen the text.
- [ ] 6.5 **Recordings.** If you record screens, hide every field and all private content, and say so. DONE WHEN a test recording shows none.

## Task 7 of 15: The way to the first result

START: always.
GOAL: the owner sees where people stop.

- [ ] 7.1 **Steps.** Show how many get from each step to the next, for one group of new people. DONE WHEN the largest loss is named.
- [ ] 7.2 **By kind.** Split it by phone and computer, language and where they came from. DONE WHEN at least one difference is explained or marked as too small.
- [ ] 7.3 **Watch five people.** Before changing a step, watch five people try it. DONE WHEN their words are in the notes.
- [ ] 7.4 **Fewest steps.** Remove or move a step before making it prettier. DONE WHEN the count of steps before and after is written down.
- [ ] 7.5 **Time.** Measure how long people need for the first result. DONE WHEN the middle value is known.

## Task 8 of 15: Coming back

START: always, once people have used it for some weeks.
GOAL: you know whether people keep using it.

- [ ] 8.1 **By start week.** For each week of sign-up, show how many still do the act of value later. Use days, weeks or months, as fits the use. DONE WHEN the page shows it for the last groups.
- [ ] 8.2 **Does it get flat.** See whether the line stops falling. If it goes to zero, repair the product before buying visitors. DONE WHEN the audit says which it is.
- [ ] 8.3 **What stayers did.** Compare those who stayed with those who left. It is a hint, not a proof. DONE WHEN one idea to test comes from it.
- [ ] 8.4 **Small groups.** With few people, show counts, not percentages. DONE WHEN no decision rests on five people.

## Task 9 of 15: Ask people

START: always.
GOAL: you know why, not only how many.

- [ ] 9.1 **Talk.** The owner talks to a few users each week. The agent prepares questions and never writes to people itself. DONE WHEN notes hold their own words.
- [ ] 9.2 **How much they'd miss it.** Ask people who used it at least twice in two weeks how they would feel without it: very, somewhat or not disappointed. From about 40 answers on, it gives a direction. Below 40 in 100 "very" is a warning. DONE WHEN the date, the count and the result are written down.
- [ ] 9.3 **Read the middle group.** Look at those who are "somewhat" disappointed and like the main thing. What holds them back? DONE WHEN half of the next work repairs that.
- [ ] 9.4 **Why they leave.** One short question when somebody cancels, never in the way of leaving. DONE WHEN answers are read each month.

## Task 10 of 15: Where people come from

START: always.
GOAL: you know which places bring people who stay.

- [ ] 10.1 **Marked links.** Links that you post carry the same few tags, written in one list. DONE WHEN the report shows each place once.
- [ ] 10.2 **Ask.** "How did you hear of us?" at sign-up, with a free answer, and it can be skipped. DONE WHEN answers are sorted once a month.
- [ ] 10.3 **Until value.** Judge a place by people who reached the first result, not by visits. DONE WHEN the table shows both.
- [ ] 10.4 **Sharing in chats.** Much comes with no source, since chats don't tell. Say so in the report. DONE WHEN the "unknown" part is shown.

## Task 11 of 15: Tests with two versions

START: only if enough people pass the place to be tested.
GOAL: a result is true, not luck.

- [ ] 11.1 **Enough people first.** Work out the number before starting: about 16 times p times (1 minus p), divided by the square of the change that you want to see, for each version. At 5 in 100 and a change of 1 in 100, that is about 7,600 each. DONE WHEN if it would take longer than some weeks, don't run it.
- [ ] 11.2 **One question.** Write down before the start: the change, the number, the end. DONE WHEN it stands in the file with a date.
- [ ] 11.3 **Don't stop early.** Looking each day and stopping at a good moment makes false winners likely. DONE WHEN it ends at the planned count.
- [ ] 11.4 **Small apps.** Without the numbers, talk to people, make the change and compare weeks, and say that it isn't proof. DONE WHEN the note says so.
- [ ] 11.5 **Fair.** No test on prices, rights or safety without the owner's word. DONE WHEN none runs without it.

## Task 12 of 15: Messages that bring people back

START: only if the app writes to its users.
GOAL: people get few messages, and each helps them.

- [ ] 12.1 **Because of something.** Send when something happened that matters to that person. DONE WHEN each message has a reason in one line.
- [ ] 12.2 **Agreed.** News and offers go only to people who said yes, with an end in one press. DONE WHEN the time of the yes is stored.
- [ ] 12.3 **Limit.** No more than a set number a week for each person, over all kinds. DONE WHEN code stops the next one.
- [ ] 12.4 **Counted by use.** Judge a message by what people did in the app, and by who left the list. DONE WHEN both are in the table.

## Task 13 of 15: People who bring people

START: only if the app is better with others, or is easy to show.
GOAL: sharing happens where people are pleased.

- [ ] 13.1 **At the good moment.** Offer it after a good result, not at sign-up. DONE WHEN it can be closed in one press.
- [ ] 13.2 **Good link.** What arrives shows what it is without an account. DONE WHEN it looks right in the chats that your users have.
- [ ] 13.3 **Clean.** No reading of address books, no message in somebody's name without their press. DONE WHEN a search finds none.
- [ ] 13.4 **Rewards.** Limits against cheating, and the cost for each new user is known. DONE WHEN the owner has agreed to the cost.

## Task 14 of 15: Paid ads

START: only if people pay, and they stay.
GOAL: each new customer brings more than they cost.

- [ ] 14.1 **Ready.** People come back and pay. If not, wait. DONE WHEN the audit shows both.
- [ ] 14.2 **Cost and return.** Cost for one paying customer, beside the profit from one, not the revenue. DONE WHEN both are counted, with dates.
- [ ] 14.3 **Small limit.** A fixed amount and an end date, set by the owner. DONE WHEN the agent spends nothing.
- [ ] 14.4 **No leaks.** Ad tools get no private data, and only after a yes where it is needed. DONE WHEN a look at requests shows it.

## Task 15 of 15: The weekly look

START: always.
GOAL: one hour a week turns numbers into the next step.

- [ ] 15.1 **One page.** The main number, the way to the first result, coming back, and what people said. DONE WHEN it loads without help.
- [ ] 15.2 **Three lines.** What changed, why we think so, what we do next. DONE WHEN the file grows by three lines a week.
- [ ] 15.3 **Close the loop.** Each change says beforehand which number should move, and it is looked at later. DONE WHEN changes that did nothing are taken out.
- [ ] 15.4 **Clean up.** Remove events and reports that nobody used for three months. DONE WHEN the list got shorter.
