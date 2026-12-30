# Tests and releases checklist: reasons and sources

The reason and the source of each item in [the tests and releases checklist](../checklists/tests-releases.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. A high number of tests says little about whether the main path is safe. Start: always, and before any code.

- **1.1 Audit file:** Write docs/test-audit.md: how tests run, how long they take, how often they fail for no reason, and how a release goes today. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.2 What must not break:** List five to ten things that would hurt most: signing in, paying, saving, one person seeing another's data. Done when each has a test, or is marked as open. ([Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html); [Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))
- **1.3 Last failures:** Look at the last ten bugs that reached users. Which test would have caught each? Done when the list shows the pattern. ([Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html))
- **1.4 Order:** Mark each item below Applies, Already good, or Doesn't apply. The open ones from the list above come first. Done when the owner has said which tasks to start. (no source, a judgement call)

## 2. One command

A test that is hard to run isn't run. Start: always.

- **2.1 One command:** One command sets up and runs the usual tests, and is named in the README and in the file for agents. Done when it works on a fresh copy. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices); no source, a judgement call)
- **2.2 Fast:** The usual run takes less than ten minutes. Slow tests have their own command. Done when the time is written down. ([DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **2.3 Clear failure:** A failed test says what was expected, what came and where. Done when somebody else finds the place without asking. (no source, a judgement call)
- **2.4 Same everywhere:** The same versions of language, database and tools run on each computer and in the pipeline. Done when a test never passes in one place only. ([Playwright, best practices](https://playwright.dev/docs/best-practices); no source, a judgement call)

## 3. The dangerous things first

If you like it, put a test on it, as Google's engineers say. Start: always.

- **3.1 Main path:** One test goes the whole main path as a user would. Done when it fails if any step breaks. ([Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html); [DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **3.2 Who may see what:** For each kind of private data, one test signs in as somebody else and is refused. Done when removing the check in the code makes it fail. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html); no source, a judgement call)
- **3.3 Money:** Prices, discounts, taxes, roundings and repeated messages from the payment service have tests. Done when the edges are in it: zero, one, the largest. (no source, a judgement call)
- **3.4 Time:** Tests cover the end of a month, a change of the clock and another time zone, if dates matter. Done when the clock in the tests can be set. (no source, a judgement call)
- **3.5 When others fail:** What happens if mail, payment or another service is slow, wrong or away. Done when each has a test with a false answer. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))
- **3.6 Languages:** Names and text in each script that you support, and right-to-left if you have it. Done when a test saves and shows them unchanged. (no source, a judgement call)

## 4. The right size

Large tests are slow and break for many reasons. Google's rough mix is 80 small, 15 middle and 5 large out of 100. Start: always.

- **4.1 Smallest that proves it:** Write the smallest test that would catch the fault. Done when a rule is tested without a browser. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))
- **4.2 Middle ones:** Test the app with its real kind of database, not with a false one. Done when queries and rules in the database are tested. ([Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html); no source, a judgement call)
- **4.3 Few large ones:** Whole-way tests only for the main paths. Done when the owner can name each. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html); [Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html))
- **4.4 Not only one kind:** Neither nearly all large tests, nor many small and large ones with nothing between. Done when the counts are in the audit. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))

## 5. Tests worth having

A test that always passes gives false comfort. Start: always.

- **5.1 What it does, not how:** Test what a user or another part sees. Changing the inside without changing the result breaks no test. Done when a small clean-up broke none. ([Playwright, best practices](https://playwright.dev/docs/best-practices); [DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **5.2 It can fail:** Break the code on purpose once, and see the test fail. Done when the pull request says so for each important test. ([The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/); [Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code))
- **5.3 Checks a result:** Each test checks a value. Running a line isn't testing it. Done when none ends without a check. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))
- **5.4 Alone:** Each test makes its own data and needs no other test before it. Done when they pass in any order. ([Playwright, best practices](https://playwright.dev/docs/best-practices))
- **5.5 Few false parts:** Replace only what is outside your app. Too many false parts test the false parts. Done when a changed function breaks few tests. ([DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **5.6 Name:** The name says the case and the result. Done when the list of names reads like a description of the app. ([Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code); no source, a judgement call)
- **5.7 Coverage:** Use it to find what nobody tests. Look at the changed lines, not at one number for everything. Done when no fixed number is a goal by itself. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html); [Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html))

## 6. Tests that fail for no reason

When about one in a hundred fails for no reason, people stop believing them, says Google. Start: only if some do.

- **6.1 List them:** Find them by running all tests ten times. Done when the list has a cause for each. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html); no source, a judgement call)
- **6.2 Causes:** Waiting for a fixed time, shared data, real clock, real network, order. Done when each is repaired at its cause. ([Playwright, best practices](https://playwright.dev/docs/best-practices); [Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html))
- **6.3 No quiet repeat:** Repeating until green hides a fault. If one must repeat, it is counted and has a date to end. Done when the count is seen each week. ([Software Engineering at Google, testing overview](https://abseil.io/resources/swe-book/html/ch11.html); [The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))
- **6.4 Remove:** A test that nobody trusts and nobody repairs goes, with a line on what is no longer guarded. Done when the pull request says it. ([DORA, test automation](https://dora.dev/capabilities/test-automation/); [The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))

## 7. Tests in a browser

They are the closest to real use, and the easiest to break by accident. Start: only if the app has screens.

- **7.1 Find things as people do:** By role, label or text, not by a class or a place in the page. Done when a new design breaks few of them. ([Playwright, best practices](https://playwright.dev/docs/best-practices))
- **7.2 Wait for the thing:** Wait until something shows, never for a number of seconds. Done when no fixed waits remain. ([Playwright, best practices](https://playwright.dev/docs/best-practices))
- **7.3 Phone too:** The main path also runs at the size of a phone, and in the browsers that your users have. Done when the list of browsers follows your numbers. ([Playwright, best practices](https://playwright.dev/docs/best-practices); no source, a judgement call)
- **7.4 Evidence:** A failure keeps a record of the steps and a picture. Done when it is there in the pipeline. ([Playwright, best practices](https://playwright.dev/docs/best-practices))
- **7.5 Look:** Compare pictures only for a few screens that must not change by accident. Done when a person approves each new picture. (no source, a judgement call)

## 8. Data and other services

A test that sends a real message or charges a real card is an accident. Start: always.

- **8.1 No live data:** Tests use made-up data. No copy of real people's data on a laptop. Done when a search finds none. (no source, a judgement call)
- **8.2 No live keys:** Tests stop at once if they find a live key or a live database. Done when it was tried. (no source, a judgement call)
- **8.3 Others stay out:** Payment, mail and AI services are replaced or use their own test mode. Done when tests pass without a network, but for a few that say so. ([Playwright, best practices](https://playwright.dev/docs/best-practices))
- **8.4 Sizes:** A command makes a large set of made-up data for trying speed. Done when it is written in the README. (no source, a judgement call)

## 9. From bug to test

Every bug that reached users shows a gap. Start: always.

- **9.1 Test first:** A repair starts with a test that fails because of the bug. Done when the pull request shows it red, then green. ([DORA, test automation](https://dora.dev/capabilities/test-automation/); [The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))
- **9.2 As small as possible:** Catch it next time at the earliest and cheapest place. Done when the test is a small one where that is possible. ([DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **9.3 Look for its brothers:** Search for the same mistake elsewhere. Done when the pull request says what was found. (no source, a judgement call)

## 10. Before each merge

A check that people can go round is only advice. Start: always.

- **10.1 Runs by itself:** Tests, format, types and a check of packages run on each pull request. Done when a broken one can't be merged. ([Playwright, best practices](https://playwright.dev/docs/best-practices); [DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **10.2 Main branch closed:** Nobody pushes to it directly, the owner and the agent included. Done when a try is refused. (no source, a judgement call)
- **10.3 Small:** One purpose for each pull request. Finding faults gets much harder beyond some 400 changed lines. Done when large ones say why. ([Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code))
- **10.4 Text:** It says what changes for a user, how it was tested and how to take it back. Done when a stranger understands it. (no source, a judgement call)
- **10.5 Secrets:** The pipeline shows no secret in its record, and code from strangers gets none. Done when it was looked at. (no source, a judgement call)

## 11. Code from an AI agent

A large yearly survey found that with more AI, teams ship more and also break more, where tests are weak. Start: only if an agent writes code here.

- **11.1 It can check itself:** It has a command that says pass or fail, and shows the output. Done when the output is in the pull request. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices); [DORA report 2025, announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report))
- **11.2 Hands off the judge:** Changes to tests, pipeline or settings for checks are named at the top of the pull request and read first. Done when none passes unseen. ([The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/); [Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code))
- **11.3 No weaker test:** It doesn't skip, loosen or delete a test to get green. If the test is wrong, it says why. Done when each removed test has a reason. ([The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))
- **11.4 Test says the rule:** A person names what must be true. An agent that writes code and tests may test its own mistake. Done when important tests come from the owner's words. ([Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code))
- **11.5 New packages:** It asks before adding one, and checks that it exists, who makes it and that the name is right. Done when the pull request names each. ([Augment Code, reviewing code by AI](https://www.augmentcode.com/guides/reviewing-ai-generated-code))
- **11.6 Second reader:** Another agent or a person that didn't write it reads the change. Done when what was found is in the pull request. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices); [The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))
- **11.7 Stop:** After three failed tries at the same fault, it stops and says what it knows. Done when the rule is in its file. ([The New Stack, how Anthropic checks code by AI](https://thenewstack.io/anthropic-claude-code-verification/))

## 12. Changes to the database

Code can go back in a minute. Deleted data can't. Start: only if the app has one.

- **12.1 In steps:** Add the new, move the data, then remove the old, in separate releases. Done when the version before still works with the changed database. ([Martin Fowler's site, parallel change](https://www.martinfowler.com/bliki/ParallelChange.html); [Thoughtworks, switches and database changes](https://www.thoughtworks.com/en-in/insights/blog/continuous-delivery/feature-toggles-and-database-migrations-part-3))
- **12.2 Remove last:** A column goes only when nothing reads it, one release later. Done when a search and the logs show no use. ([Thoughtworks, switches and database changes](https://www.thoughtworks.com/en-in/insights/blog/continuous-delivery/feature-toggles-and-database-migrations-part-3); [Martin Fowler's site, parallel change](https://www.martinfowler.com/bliki/ParallelChange.html))
- **12.3 Large tables:** Try the change on a copy of real size, and measure how long it holds the table. Done when the time is in the pull request. (no source, a judgement call)
- **12.4 Backup:** A fresh backup is there before a change that deletes. Done when the owner knows where. (no source, a judgement call)
- **12.5 Way back:** Each change says how to undo it, or that it can't be. Done when it was run forward and back on the test database. (no source, a judgement call)

## 13. Switches for features

A switch is quicker than a release, and too many of them confuse everyone. Start: only if you hide unfinished work or open it bit by bit.

- **13.1 Off by default:** Unfinished work is behind a switch that is off on the live site. Done when a user can't reach it by its address. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **13.2 Both ways tested:** The app works with it on and off, with the database as it is. Done when a test runs both. ([Thoughtworks, switches and database changes](https://www.thoughtworks.com/en-in/insights/blog/continuous-delivery/feature-toggles-and-database-migrations-part-3))
- **13.3 Bit by bit:** Open to yourself, then a few in a hundred, then all, and look at the numbers between. Done when the steps are written down. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **13.4 End date:** Each switch has an owner and a date when it goes. Done when none is older than its date. (no source, a judgement call)

## 14. The release

Small and frequent releases make it clear which change did it. Start: always.

- **14.1 One way:** Each release takes the same steps, by one command or button. Done when nobody changes files on the server by hand. ([DORA, test automation](https://dora.dev/capabilities/test-automation/); no source, a judgement call)
- **14.2 Try it first:** The same build runs on a test copy before it goes live. Done when the main path passed there. (no source, a judgement call)
- **14.3 Nobody notices:** Users aren't signed out and lose no form while it happens. Done when a request made during a release gets an answer. (no source, a judgement call)
- **14.4 Check right after:** A short test opens the main path on the live site, without changing real data. Done when it runs by itself. (no source, a judgement call)
- **14.5 Watch:** Errors and speed are compared with the hour before. Done when a jump sends a message. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **14.6 Time:** Not just before nobody is there to watch. Done when the owner's rule is written down. (no source, a judgement call)

## 15. The way back

People find out that the way back is broken when they need it. Start: always.

- **15.1 Tried:** Bring back the version before, on the test copy, and measure the time. Done when the date and the time are in the audit. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **15.2 Who and when:** It is clear who decides and at which sign. Going back comes before looking for the cause. Done when the signs are written down. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/); no source, a judgement call)
- **15.3 By itself:** If the check after a release fails, the version before comes back alone, or the release stops. Done when it was tried once. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))

## 16. After a failure

The second failure of the same kind is the expensive one. Start: only when one happened.

- **16.1 Short note:** What people saw, from when to when, why, and what stopped it. Done when it is written within two days. (no source, a judgement call)
- **16.2 One or two changes:** Choose those that would have caught it earlier, and make them tasks. Done when each has an owner and a date. ([Google Testing Blog, how much testing is enough](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html))

## 17. Keep it healthy

A test set grows by itself, and trust doesn't. Start: always.

- **17.1 Monthly look:** Time of the run, tests that fail for no reason, bugs that reached users. Done when three numbers with dates. ([DORA, test automation](https://dora.dev/capabilities/test-automation/))
- **17.2 Clean up:** Remove doubles and tests of things that are gone. Done when the run didn't get slower than its limit. ([DORA, test automation](https://dora.dev/capabilities/test-automation/))

## What the sources are

The book by Google and the Google Testing Blog come from a very large company, so take their numbers as a direction. One chapter was read in summary, not the whole book. The page on the DORA report was read, not the report. Augment Code sells tools for this work, and its article sums up studies by others. The 400 lines come from an older study that it cites. The numbers "five to ten things", "ten times" and "two days" are our own rules of thumb.
