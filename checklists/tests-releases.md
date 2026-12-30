# Tests and releases checklist for any project: 17 tasks for Claude Code

A general checklist for testing a website or app and releasing it safely. It knows nothing about this project, so audit first and skip what is already good. More tests isn't the goal. Fewer nasty surprises is.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Never skip, loosen or delete a test to get a green result. If a test is wrong, show why and ask.
6. Never test on live data, real people's data or real cards, and never on a service that belongs to someone else.
7. Show the output of what you ran. "Tests pass" isn't enough.
8. Use the test tools that the project already has. Ask before adding a new one.

## Task 1 of 17: Audit first

START: always, and before any code.
GOAL: the owner knows what is tested, what isn't, and what a bad release costs.

- [ ] 1.1 **Audit file.** Write docs/test-audit.md: how tests run, how long they take, how often they fail for no reason, and how a release goes today. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **What must not break.** List five to ten things that would hurt most: signing in, paying, saving, one person seeing another's data. DONE WHEN each has a test, or is marked as open.
- [ ] 1.3 **Last failures.** Look at the last ten bugs that reached users. Which test would have caught each? DONE WHEN the list shows the pattern.
- [ ] 1.4 **Order.** Mark each item below Applies, Already good, or Doesn't apply. The open ones from the list above come first. DONE WHEN the owner has said which tasks to start.

## Task 2 of 17: One command

START: always.
GOAL: anyone, person or agent, can test the work with one command.

- [ ] 2.1 **One command.** One command sets up and runs the usual tests, and is named in the README and in the file for agents. DONE WHEN it works on a fresh copy.
- [ ] 2.2 **Fast.** The usual run takes less than ten minutes. Slow tests have their own command. DONE WHEN the time is written down.
- [ ] 2.3 **Clear failure.** A failed test says what was expected, what came and where. DONE WHEN somebody else finds the place without asking.
- [ ] 2.4 **Same everywhere.** The same versions of language, database and tools run on each computer and in the pipeline. DONE WHEN a test never passes in one place only.

## Task 3 of 17: The dangerous things first

START: always.
GOAL: each of the five to ten things is guarded.

- [ ] 3.1 **Main path.** One test goes the whole main path as a user would. DONE WHEN it fails if any step breaks.
- [ ] 3.2 **Who may see what.** For each kind of private data, one test signs in as somebody else and is refused. DONE WHEN removing the check in the code makes it fail.
- [ ] 3.3 **Money.** Prices, discounts, taxes, roundings and repeated messages from the payment service have tests. DONE WHEN the edges are in it: zero, one, the largest.
- [ ] 3.4 **Time.** Tests cover the end of a month, a change of the clock and another time zone, if dates matter. DONE WHEN the clock in the tests can be set.
- [ ] 3.5 **When others fail.** What happens if mail, payment or another service is slow, wrong or away. DONE WHEN each has a test with a false answer.
- [ ] 3.6 **Languages.** Names and text in each script that you support, and right-to-left if you have it. DONE WHEN a test saves and shows them unchanged.

## Task 4 of 17: The right size

START: always.
GOAL: most tests are small and fast, and a few go the whole way.

- [ ] 4.1 **Smallest that proves it.** Write the smallest test that would catch the fault. DONE WHEN a rule is tested without a browser.
- [ ] 4.2 **Middle ones.** Test the app with its real kind of database, not with a false one. DONE WHEN queries and rules in the database are tested.
- [ ] 4.3 **Few large ones.** Whole-way tests only for the main paths. DONE WHEN the owner can name each.
- [ ] 4.4 **Not only one kind.** Neither nearly all large tests, nor many small and large ones with nothing between. DONE WHEN the counts are in the audit.

## Task 5 of 17: Tests worth having

START: always.
GOAL: a test fails when the app is wrong, and only then.

- [ ] 5.1 **What it does, not how.** Test what a user or another part sees. Changing the inside without changing the result breaks no test. DONE WHEN a small clean-up broke none.
- [ ] 5.2 **It can fail.** Break the code on purpose once, and see the test fail. DONE WHEN the pull request says so for each important test.
- [ ] 5.3 **Checks a result.** Each test checks a value. Running a line isn't testing it. DONE WHEN none ends without a check.
- [ ] 5.4 **Alone.** Each test makes its own data and needs no other test before it. DONE WHEN they pass in any order.
- [ ] 5.5 **Few false parts.** Replace only what is outside your app. Too many false parts test the false parts. DONE WHEN a changed function breaks few tests.
- [ ] 5.6 **Name.** The name says the case and the result. DONE WHEN the list of names reads like a description of the app.
- [ ] 5.7 **Coverage.** Use it to find what nobody tests. Look at the changed lines, not at one number for everything. DONE WHEN no fixed number is a goal by itself.

## Task 6 of 17: Tests that fail for no reason

START: only if some do.
GOAL: a red result always means something.

- [ ] 6.1 **List them.** Find them by running all tests ten times. DONE WHEN the list has a cause for each.
- [ ] 6.2 **Causes.** Waiting for a fixed time, shared data, real clock, real network, order. DONE WHEN each is repaired at its cause.
- [ ] 6.3 **No quiet repeat.** Repeating until green hides a fault. If one must repeat, it is counted and has a date to end. DONE WHEN the count is seen each week.
- [ ] 6.4 **Remove.** A test that nobody trusts and nobody repairs goes, with a line on what is no longer guarded. DONE WHEN the pull request says it.

## Task 7 of 17: Tests in a browser

START: only if the app has screens.
GOAL: the main screens work as people use them.

- [ ] 7.1 **Find things as people do.** By role, label or text, not by a class or a place in the page. DONE WHEN a new design breaks few of them.
- [ ] 7.2 **Wait for the thing.** Wait until something shows, never for a number of seconds. DONE WHEN no fixed waits remain.
- [ ] 7.3 **Phone too.** The main path also runs at the size of a phone, and in the browsers that your users have. DONE WHEN the list of browsers follows your numbers.
- [ ] 7.4 **Evidence.** A failure keeps a record of the steps and a picture. DONE WHEN it is there in the pipeline.
- [ ] 7.5 **Look.** Compare pictures only for a few screens that must not change by accident. DONE WHEN a person approves each new picture.

## Task 8 of 17: Data and other services

START: always.
GOAL: tests touch nothing real.

- [ ] 8.1 **No live data.** Tests use made-up data. No copy of real people's data on a laptop. DONE WHEN a search finds none.
- [ ] 8.2 **No live keys.** Tests stop at once if they find a live key or a live database. DONE WHEN it was tried.
- [ ] 8.3 **Others stay out.** Payment, mail and AI services are replaced or use their own test mode. DONE WHEN tests pass without a network, but for a few that say so.
- [ ] 8.4 **Sizes.** A command makes a large set of made-up data for trying speed. DONE WHEN it is written in the README.

## Task 9 of 17: From bug to test

START: always.
GOAL: the same fault doesn't come back.

- [ ] 9.1 **Test first.** A repair starts with a test that fails because of the bug. DONE WHEN the pull request shows it red, then green.
- [ ] 9.2 **As small as possible.** Catch it next time at the earliest and cheapest place. DONE WHEN the test is a small one where that is possible.
- [ ] 9.3 **Look for its brothers.** Search for the same mistake elsewhere. DONE WHEN the pull request says what was found.

## Task 10 of 17: Before each merge

START: always.
GOAL: nothing broken gets into the main branch.

- [ ] 10.1 **Runs by itself.** Tests, format, types and a check of packages run on each pull request. DONE WHEN a broken one can't be merged.
- [ ] 10.2 **Main branch closed.** Nobody pushes to it directly, the owner and the agent included. DONE WHEN a try is refused.
- [ ] 10.3 **Small.** One purpose for each pull request. Finding faults gets much harder beyond some 400 changed lines. DONE WHEN large ones say why.
- [ ] 10.4 **Text.** It says what changes for a user, how it was tested and how to take it back. DONE WHEN a stranger understands it.
- [ ] 10.5 **Secrets.** The pipeline shows no secret in its record, and code from strangers gets none. DONE WHEN it was looked at.

## Task 11 of 17: Code from an AI agent

START: only if an agent writes code here.
GOAL: its work is checked by something that it can't bend.

- [ ] 11.1 **It can check itself.** It has a command that says pass or fail, and shows the output. DONE WHEN the output is in the pull request.
- [ ] 11.2 **Hands off the judge.** Changes to tests, pipeline or settings for checks are named at the top of the pull request and read first. DONE WHEN none passes unseen.
- [ ] 11.3 **No weaker test.** It doesn't skip, loosen or delete a test to get green. If the test is wrong, it says why. DONE WHEN each removed test has a reason.
- [ ] 11.4 **Test says the rule.** A person names what must be true. An agent that writes code and tests may test its own mistake. DONE WHEN important tests come from the owner's words.
- [ ] 11.5 **New packages.** It asks before adding one, and checks that it exists, who makes it and that the name is right. DONE WHEN the pull request names each.
- [ ] 11.6 **Second reader.** Another agent or a person that didn't write it reads the change. DONE WHEN what was found is in the pull request.
- [ ] 11.7 **Stop.** After three failed tries at the same fault, it stops and says what it knows. DONE WHEN the rule is in its file.

## Task 12 of 17: Changes to the database

START: only if the app has one.
GOAL: the old and the new version both work during a release.

- [ ] 12.1 **In steps.** Add the new, move the data, then remove the old, in separate releases. DONE WHEN the version before still works with the changed database.
- [ ] 12.2 **Remove last.** A column goes only when nothing reads it, one release later. DONE WHEN a search and the logs show no use.
- [ ] 12.3 **Large tables.** Try the change on a copy of real size, and measure how long it holds the table. DONE WHEN the time is in the pull request.
- [ ] 12.4 **Backup.** A fresh backup is there before a change that deletes. DONE WHEN the owner knows where.
- [ ] 12.5 **Way back.** Each change says how to undo it, or that it can't be. DONE WHEN it was run forward and back on the test database.

## Task 13 of 17: Switches for features

START: only if you hide unfinished work or open it bit by bit.
GOAL: new things can be off, on for some, or on for all.

- [ ] 13.1 **Off by default.** Unfinished work is behind a switch that is off on the live site. DONE WHEN a user can't reach it by its address.
- [ ] 13.2 **Both ways tested.** The app works with it on and off, with the database as it is. DONE WHEN a test runs both.
- [ ] 13.3 **Bit by bit.** Open to yourself, then a few in a hundred, then all, and look at the numbers between. DONE WHEN the steps are written down.
- [ ] 13.4 **End date.** Each switch has an owner and a date when it goes. DONE WHEN none is older than its date.

## Task 14 of 17: The release

START: always.
GOAL: a release is small, boring and seen.

- [ ] 14.1 **One way.** Each release takes the same steps, by one command or button. DONE WHEN nobody changes files on the server by hand.
- [ ] 14.2 **Try it first.** The same build runs on a test copy before it goes live. DONE WHEN the main path passed there.
- [ ] 14.3 **Nobody notices.** Users aren't signed out and lose no form while it happens. DONE WHEN a request made during a release gets an answer.
- [ ] 14.4 **Check right after.** A short test opens the main path on the live site, without changing real data. DONE WHEN it runs by itself.
- [ ] 14.5 **Watch.** Errors and speed are compared with the hour before. DONE WHEN a jump sends a message.
- [ ] 14.6 **Time.** Not just before nobody is there to watch. DONE WHEN the owner's rule is written down.

## Task 15 of 17: The way back

START: always.
GOAL: a bad release is gone in minutes.

- [ ] 15.1 **Tried.** Bring back the version before, on the test copy, and measure the time. DONE WHEN the date and the time are in the audit.
- [ ] 15.2 **Who and when.** It is clear who decides and at which sign. Going back comes before looking for the cause. DONE WHEN the signs are written down.
- [ ] 15.3 **By itself.** If the check after a release fails, the version before comes back alone, or the release stops. DONE WHEN it was tried once.

## Task 16 of 17: After a failure

START: only when one happened.
GOAL: the owner knows what to change, not whom to blame.

- [ ] 16.1 **Short note.** What people saw, from when to when, why, and what stopped it. DONE WHEN it is written within two days.
- [ ] 16.2 **One or two changes.** Choose those that would have caught it earlier, and make them tasks. DONE WHEN each has an owner and a date.

## Task 17 of 17: Keep it healthy

START: always.
GOAL: tests stay quick and trusted.

- [ ] 17.1 **Monthly look.** Time of the run, tests that fail for no reason, bugs that reached users. DONE WHEN three numbers with dates.
- [ ] 17.2 **Clean up.** Remove doubles and tests of things that are gone. DONE WHEN the run didn't get slower than its limit.
