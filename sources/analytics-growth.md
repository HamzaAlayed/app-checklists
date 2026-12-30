# Analytics and growth checklist: reasons and sources

The reason and the source of each item in [the analytics and growth checklist](../checklists/analytics-growth.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. It is easy to count a lot and still not answer the one question that matters. Start: always, and before any code.

- **1.1 Questions first:** Ask the owner for the five decisions that they must make in the next months. Write docs/analytics-audit.md around them. Done when each number below serves one of them. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))
- **1.2 What is counted today:** List the tools, what each collects, who looks at it and whether it is right. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.3 What is missing:** For each question, say whether today's numbers answer it. Done when the gaps are in order of use. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))
- **1.4 Stage:** Say where the app is: does anyone need it, do they come back, do they tell others, do they pay, does it grow. Done when the work fits that stage, and later ones wait. ([O'Reilly, Lean Analytics excerpt](https://www.oreilly.com/content/analytics-frameworks-for-the-startup-lifecycle/))
- **1.5 Order:** Mark each item below Applies, Already good, or Doesn't apply. Done when the owner has said which tasks to start. (no source, a judgement call)

## 2. The few numbers that matter

Visitors and sign-ups can grow while nobody gets any use. Start: always.

- **2.1 The number of value:** Choose the act that shows somebody got what they came for, such as an order that arrived. Say how often a happy user does it. Done when it is one sentence, and the owner agrees. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **2.2 First useful result:** Define the moment when a new person first gets it, and by when after signing up. Done when it can be counted from the data. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan); [Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **2.3 One main number now:** One number for this stage, with two or three beside it that must not get worse. Done when they stand at the top of the page with numbers. ([O'Reilly, Lean Analytics excerpt](https://www.oreilly.com/content/analytics-frameworks-for-the-startup-lifecycle/); no source, a judgement call)
- **2.4 Same words:** Write down what each number counts, over which time, and what it leaves out. Done when two people get the same result. (no source, a judgement call)

## 3. A plan of what to count

It is easier to add an event than to repair two years of wrong ones. Start: always.

- **3.1 Short list:** Start with the handful of steps from first visit to first useful result and coming back. Done when each event answers a question from the audit. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))
- **3.2 One file:** A file in the repository names each event: when it is sent, from where, with which fields, and who asked for it. Done when code and file match, and a test checks it. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))
- **3.3 Names:** One form for all, such as object and act in small letters. A name never holds an id or a number. Done when a list of names reads clearly. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices))
- **3.4 Fields:** Each has a type and allowed values. Done when a wrong value is refused or reported. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))
- **3.5 Changes:** A changed meaning gets a new name or version, and the date is written down. Done when old and new aren't mixed in one line. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices); [Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))

## 4. Sending events

Browsers lose events. Servers know what was saved. Start: always.

- **4.1 Server for facts:** Sign-up, payment, order and cancel are sent by the server after they are saved. Done when the count matches the database. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices))
- **4.2 Browser for ways:** Clicks and pages come from the browser. Done when losing some changes no decision. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices))
- **4.3 Same person:** Visits before sign-up are joined to the account after it, only if privacy rules allow it. Done when one test person is one person. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices))
- **4.4 Not in the way:** Counting never slows or breaks a screen. Done when the app works with the tool blocked. (no source, a judgement call)
- **4.5 Not twice:** A repeated request or a reloaded page doesn't count again. Done when a test shows it. (no source, a judgement call)

## 5. Numbers you can trust

A wrong number is worse than none. Start: always.

- **5.1 Leave out yourselves:** Your team, tests, bots and the coding agent don't count. Done when a test visit from the team doesn't show. ([PostHog, analytics best practices](https://posthog.com/docs/product-analytics/best-practices))
- **5.2 Compare:** Once a month, compare sign-ups and payments with the database or the payment service. Done when the difference is known and explained. (no source, a judgement call)
- **5.3 Test and live apart:** Test copies send to another place, or nowhere. Done when live numbers hold no test event. (no source, a judgement call)
- **5.4 Broken counting:** A message comes when an important event stops. Done when it was tried. (no source, a judgement call)
- **5.5 One time zone:** Days begin at the same hour in every report. Done when it is written on the page. (no source, a judgement call)

## 6. Respect people

Counting people is handling their data. Start: always.

- **6.1 Ask first:** Where the law asks for a yes, nothing is counted in the browser before it, and "no" is as easy as "yes". Done when a fresh visit with "no" sends nothing that needs a yes. ([CNIL, cookie banners](https://www.cnil.fr/en/dark-patterns-cookie-banners-cnil-issues-formal-notice-website-publishers))
- **6.2 No names:** No name, mail, phone or free text goes to an analytics tool, also not in addresses, titles or search words. Done when a look at real requests finds none. ([Google Analytics, no personal data](https://support.google.com/analytics/answer/6366371))
- **6.3 Less:** Leave out fields that no question needs. Choose the shortest time for keeping that still works. Done when the time is set in the tool. (no source, a judgement call)
- **6.4 Say it:** The privacy page names the tools and why. Done when the owner has seen the text. (no source, a judgement call)
- **6.5 Recordings:** If you record screens, hide every field and all private content, and say so. Done when a test recording shows none. (no source, a judgement call)

## 7. The way to the first result

People who never get a first result never come back. Start: always.

- **7.1 Steps:** Show how many get from each step to the next, for one group of new people. Done when the largest loss is named. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **7.2 By kind:** Split it by phone and computer, language and where they came from. Done when at least one difference is explained or marked as too small. (no source, a judgement call)
- **7.3 Watch five people:** Before changing a step, watch five people try it. Done when their words are in the notes. (no source, a judgement call)
- **7.4 Fewest steps:** Remove or move a step before making it prettier. Done when the count of steps before and after is written down. (no source, a judgement call)
- **7.5 Time:** Measure how long people need for the first result. Done when the middle value is known. (no source, a judgement call)

## 8. Coming back

This is the strongest sign that people want it, says Y Combinator, stronger than visitors or surveys. Start: always, once people have used it for some weeks.

- **8.1 By start week:** For each week of sign-up, show how many still do the act of value later. Use days, weeks or months, as fits the use. Done when the page shows it for the last groups. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **8.2 Does it get flat:** See whether the line stops falling. If it goes to zero, repair the product before buying visitors. Done when the audit says which it is. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **8.3 What stayers did:** Compare those who stayed with those who left. It is a hint, not a proof. Done when one idea to test comes from it. (no source, a judgement call)
- **8.4 Small groups:** With few people, show counts, not percentages. Done when no decision rests on five people. (no source, a judgement call)

## 9. Ask people

Numbers say where people stop. Only people say why. Start: always.

- **9.1 Talk:** The owner talks to a few users each week. The agent prepares questions and never writes to people itself. Done when notes hold their own words. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer); no source, a judgement call)
- **9.2 How much they'd miss it:** Ask people who used it at least twice in two weeks how they would feel without it: very, somewhat or not disappointed. From about 40 answers on, it gives a direction. Below 40 in 100 "very" is a warning. Done when the date, the count and the result are written down. ([First Round Review, Superhuman's survey](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/))
- **9.3 Read the middle group:** Look at those who are "somewhat" disappointed and like the main thing. What holds them back? Done when half of the next work repairs that. ([First Round Review, Superhuman's survey](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/))
- **9.4 Why they leave:** One short question when somebody cancels, never in the way of leaving. Done when answers are read each month. (no source, a judgement call)

## 10. Where people come from

A place that brings many visitors may bring no users. Start: always.

- **10.1 Marked links:** Links that you post carry the same few tags, written in one list. Done when the report shows each place once. (no source, a judgement call)
- **10.2 Ask:** "How did you hear of us?" at sign-up, with a free answer, and it can be skipped. Done when answers are sorted once a month. (no source, a judgement call)
- **10.3 Until value:** Judge a place by people who reached the first result, not by visits. Done when the table shows both. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **10.4 Sharing in chats:** Much comes with no source, since chats don't tell. Say so in the report. Done when the "unknown" part is shown. (no source, a judgement call)

## 11. Tests with two versions

With few users, most such tests can't show anything. Start: only if enough people pass the place to be tested.

- **11.1 Enough people first:** Work out the number before starting: about 16 times p times (1 minus p), divided by the square of the change that you want to see, for each version. At 5 in 100 and a change of 1 in 100, that is about 7,600 each. Done when if it would take longer than some weeks, don't run it. ([Evan Miller, how not to run an A/B test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html); [Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **11.2 One question:** Write down before the start: the change, the number, the end. Done when it stands in the file with a date. ([Evan Miller, how not to run an A/B test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html))
- **11.3 Don't stop early:** Looking each day and stopping at a good moment makes false winners likely. Done when it ends at the planned count. ([Evan Miller, how not to run an A/B test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html))
- **11.4 Small apps:** Without the numbers, talk to people, make the change and compare weeks, and say that it isn't proof. Done when the note says so. (no source, a judgement call)
- **11.5 Fair:** No test on prices, rights or safety without the owner's word. Done when none runs without it. (no source, a judgement call)

## 12. Messages that bring people back

One useless message can end all of them. Start: only if the app writes to its users.

- **12.1 Because of something:** Send when something happened that matters to that person. Done when each message has a reason in one line. (no source, a judgement call)
- **12.2 Agreed:** News and offers go only to people who said yes, with an end in one press. Done when the time of the yes is stored. ([Google, rules for senders](https://support.google.com/mail/answer/81126); no source, a judgement call)
- **12.3 Limit:** No more than a set number a week for each person, over all kinds. Done when code stops the next one. (no source, a judgement call)
- **12.4 Counted by use:** Judge a message by what people did in the app, and by who left the list. Done when both are in the table. (no source, a judgement call)

## 13. People who bring people

It works only for something that people already like. Start: only if the app is better with others, or is easy to show.

- **13.1 At the good moment:** Offer it after a good result, not at sign-up. Done when it can be closed in one press. (no source, a judgement call)
- **13.2 Good link:** What arrives shows what it is without an account. Done when it looks right in the chats that your users have. (no source, a judgement call)
- **13.3 Clean:** No reading of address books, no message in somebody's name without their press. Done when a search finds none. (no source, a judgement call)
- **13.4 Rewards:** Limits against cheating, and the cost for each new user is known. Done when the owner has agreed to the cost. (no source, a judgement call)

## 14. Paid ads

Buying visitors for something that people leave only spends money faster. Start: only if people pay, and they stay.

- **14.1 Ready:** People come back and pay. If not, wait. Done when the audit shows both. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **14.2 Cost and return:** Cost for one paying customer, beside the profit from one, not the revenue. Done when both are counted, with dates. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer); no source, a judgement call)
- **14.3 Small limit:** A fixed amount and an end date, set by the owner. Done when the agent spends nothing. (no source, a judgement call)
- **14.4 No leaks:** Ad tools get no private data, and only after a yes where it is needed. Done when a look at requests shows it. ([Google Analytics, no personal data](https://support.google.com/analytics/answer/6366371); [CNIL, cookie banners](https://www.cnil.fr/en/dark-patterns-cookie-banners-cnil-issues-formal-notice-website-publishers))

## 15. The weekly look

Numbers that nobody acts on are a cost. Start: always.

- **15.1 One page:** The main number, the way to the first result, coming back, and what people said. Done when it loads without help. (no source, a judgement call)
- **15.2 Three lines:** What changed, why we think so, what we do next. Done when the file grows by three lines a week. (no source, a judgement call)
- **15.3 Close the loop:** Each change says beforehand which number should move, and it is looked at later. Done when changes that did nothing are taken out. (no source, a judgement call)
- **15.4 Clean up:** Remove events and reports that nobody used for three months. Done when the list got shorter. ([Amplitude, a tracking plan](https://amplitude.com/en-us/blog/create-tracking-plan))

## What the sources are

PostHog and Amplitude sell analytics tools. Their advice on names and plans is useful with any tool. Lean Analytics is a book, and only a public excerpt was read. The survey with 40 in 100 comes from one investor's look at about a hundred young companies. It is a rule of thumb, not a law. The formula for tests is Evan Miller's own short form. The example with 7,600 was worked out from it, and the usual longer formula gives about the same number for each version. CNIL is the French data authority, and other countries differ.
