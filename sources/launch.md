# Launch checklist: reasons and sources

The reason and the source of each item in [the launch checklist](../checklists/launch.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. A forgotten small thing can spoil a launch more than a missing feature. Start: always, and before any code.

- **1.1 Audit file:** Write docs/launch-audit.md: what is launched, for whom, in which countries and languages, and by which date. Done when the owner can read it in five minutes. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/))
- **1.2 Must, should, later:** Sort what is open into three lists. "Must" holds only what would hurt a user, the money or the name. Done when the owner has agreed to the "must" list. (no source, a judgement call)
- **1.3 Go or no go:** Write down what must be true on the day before, and who says go. Done when the list has at most ten lines that can be tested. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/); no source, a judgement call)
- **1.4 Other people's services:** List each service that the launch needs, its limits and its plan. Done when each has a limit that fits the expected numbers. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/))
- **1.5 Quiet days:** Pick a day when somebody can watch, and stop other changes shortly before. Done when the date avoids holidays in your countries. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/); no source, a judgement call)

## 2. The main path, as a stranger

Whoever built the app can't see it with new eyes. Start: always.

- **2.1 Fresh account:** Go the whole way with a new account, on a phone and on a computer. Done when it works without help, and each stop is written down. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **2.2 Somebody else:** Two or three people who didn't build it try it while you watch and say nothing. Done when their stops are repaired or on a list. ([Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **2.3 Every language:** The main path is tried in each language, with right-to-left if you have it. Done when no mixed text and no broken screen. (no source, a judgement call)
- **2.4 What it is:** A stranger can say after a few seconds what the app does and for whom. Done when three people said it right. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [Indie Hackers, a launch checklist](https://www.indiehackers.com/post/the-saas-launch-checklist-i-share-with-every-founder-friend-382fa22573))
- **2.5 Empty and wrong:** Screens without data, wrong input, a lost connection and a missing page all say what to do next. Done when each was opened once. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **2.6 Test data out:** No test accounts, made-up reviews or filler text on the live site. Done when a search finds none. (no source, a judgement call)

## 3. Domain and addresses

A domain that runs out takes the site, the mail and the sign-ins with it. Start: always.

- **3.1 Renewal:** The domain renews by itself, on a card that is valid, in an account with two-factor sign-in. Done when the owner has looked at it. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f); no source, a judgement call)
- **3.2 All forms:** With and without www, http and https all end at one address with a valid certificate that renews by itself. Done when a test of the four passes. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **3.3 Old and test sites:** Test sites are closed to the public and to search engines. Done when a stranger can't open them. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))

## 4. Mail that arrives

If sign-in codes land in spam, nobody gets in. Start: only if the app sends mail.

- **4.1 Signed:** SPF, DKIM and DMARC are set for the sending domain. Gmail asks for SPF or DKIM from everyone, and for all three above 5,000 messages a day to its users. Done when a test mail shows all three passed. ([Google, rules for senders](https://support.google.com/mail/answer/81126); [DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **4.2 Real inboxes:** Send each kind of mail to Gmail, Outlook and one more that your users have. Done when none is in spam, and it reads well on a phone. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **4.3 Out of testing:** The sending service allows mail to everyone, and its daily limit fits the launch. Done when the owner has seen the limit. (no source, a judgement call)
- **4.4 Answers:** Replies reach a person. Done when a test reply was read. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **4.5 One press to leave:** News and offers have a link that ends them at once. Done when it works without signing in. ([Google, rules for senders](https://support.google.com/mail/answer/81126))

## 5. Backups

GitLab found out that its backups were empty only when it needed them. Start: always, if the app stores anything.

- **5.1 They run:** The database and the files are saved every day, in another place than the server. Done when the newest one is less than a day old and not empty. ([GitLab, how its backups failed](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/); [DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **5.2 Tried:** One backup was restored to a test place, and the app opened with it. Done when the date and the time it took are written down. ([GitLab, how its backups failed](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/))
- **5.3 Somebody hears:** A failed backup sends a message that arrives. Done when a failed run was tested. ([GitLab, how its backups failed](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/))
- **5.4 Whose:** One person owns this. Done when the name is in the audit. ([GitLab, how its backups failed](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/))

## 6. Watching

On the day, nobody has time to look everywhere. Start: always.

- **6.1 Errors:** Errors on the server and in the browser are collected, without passwords or personal data. Done when a test error arrived. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **6.2 Is it up:** A service outside your server opens the main page and one that uses the database, every few minutes. Done when switching the test site off sent a message. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f); [Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **6.3 Jobs:** Scheduled jobs and queues send a message when they stop or grow. Done when a stopped job was noticed. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **6.4 Full:** A message before the disk, the memory or a plan's limit is full. Done when the limits are set. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/))
- **6.5 Few alerts:** Each message needs an act. The rest goes to a list. Done when the owner has agreed to them. (no source, a judgement call)

## 7. More visitors than usual

Launches bring peaks, and Google writes of some that were many times larger than planned. Start: always.

- **7.1 Expected number:** Write down how many visitors an hour you expect, and what ten times that would be. Done when the number is in the audit. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/); no source, a judgement call)
- **7.2 Tried with load:** On a test copy with real sizes, play the main path with that number. Done when the first thing that gives way is known. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **7.3 Limits:** Sign-in, codes, search and uploads have a limit for each person. Done when a script is stopped, and a normal user isn't. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/); no source, a judgement call)
- **7.4 Polite failure:** When something is too busy, the app says so and doesn't try again in an endless loop. Done when repeated tries wait longer each time. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **7.5 Something to switch off:** Heavy extras can be switched off without a deploy. Done when it was tried. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **7.6 Bills:** Services that charge by use have a limit or an alert. Done when a surprise bill has a ceiling. (no source, a judgement call)

## 8. Going live and going back

Trouble often follows a change, so the way back matters as much as the way in. Start: always.

- **8.1 One command:** Deploying is one known command or button, and the steps are written down. Done when somebody else could do it. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/))
- **8.2 Way back:** The last version can be brought back quickly, and that was tried. Done when the time it took is written down. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **8.3 Database first:** Changes to the database fit the old and the new version. Done when going back loses no data. (no source, a judgement call)
- **8.4 A few first:** Open to a small group, one city or one country, then to more. Done when the audit names the groups and what must be true between them. ([Google SRE book, reliable launches](https://sre.google/sre-book/reliable-product-launches/))
- **8.5 Secrets:** Live keys are new, live only on the server and were never in the code. Done when a search of the history finds none. (no source, a judgement call)

## 9. Rules and trust

Payment companies, app shops and users all look for this. Start: always.

- **9.1 Privacy page:** It says what the app really does. A lawyer reads it. Done when it opens from every page and at sign-up. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **9.2 Terms:** They cover price, ending, refunds and what isn't allowed. A lawyer reads them. Done when the owner has the lawyer's word. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **9.3 Cookies:** Where the law asks for a yes, nothing that needs one is set before it. Done when a fresh visit shows only what is needed. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **9.4 Contact:** A name, an address and a way to reach a person. Done when a test message was answered. (no source, a judgement call)
- **9.5 Security basics:** Go through a security checklist before strangers come. Done when each open point has the owner's decision. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/); no source, a judgement call)

## 10. Money

A failed first payment is a lost customer. Start: only if people pay.

- **10.1 Account open:** The payment company has confirmed the business, and payouts are set. Done when the owner has seen it. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **10.2 One real payment:** The owner buys once with a real card and refunds it. Done when money, receipt and access are right, both ways. (no source, a judgement call)
- **10.3 Prices agree:** Price page, checkout, mail and terms say the same. Done when one comparison, no difference. (no source, a judgement call)

## 11. Found and shared

Everything you post on the day is a link. Start: always.

- **11.1 Open to search:** The "keep out" setting from building is gone from public pages, and the sitemap is there. Done when a check of three pages passes. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **11.2 Preview:** Title, text and a picture of 1200 by 630 pixels for the home page and the pages that people share. Done when test links in two apps look right. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f); [Meta, pictures for shared links](https://developers.facebook.com/docs/sharing/webmasters/images))
- **11.3 Icon:** The small icon shows in the browser and on a phone's home screen. Done when both were looked at. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **11.4 Numbers:** Sign-ups, first useful results and where people came from are counted. Done when a test visit shows in each. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))

## 12. Ready for people

Early users forgive faults when somebody answers. Start: always.

- **12.1 One place:** One address or button for help and ideas, easy to find in the app. Done when a test message arrived. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **12.2 Answers ready:** Short true answers to the ten likely questions: price, data, safety, what is missing. Done when the owner has read them. ([Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **12.3 Trouble messages:** Ready texts for "we're looking", "part of it is down" and "it's repaired", with the time of the next message. Done when they are where the owner can reach them if the site is down. ([Atlassian, messages in an incident](https://www.atlassian.com/incident-management/incident-communication/templates))
- **12.4 Who watches:** Names and hours for the first three days. Done when nobody is alone for longer than they can be. (no source, a judgement call)

## 13. Telling people

One launch is rarely enough, and strangers teach more than friends. Start: always.

- **13.1 Quiet launch first:** Friends first, then a small group of strangers, then everyone. Done when what each group said is written down. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **13.2 One or two places:** Choose where your users already are, and read the rules there. Done when the list has at most three. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f); [Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **13.3 Texts ready:** One short text for each place, written as you talk: what it does, for whom, what is still rough. Done when the owner has approved each. The agent posts nothing. ([DEV, before launching any app](https://dev.to/shayy/my-checklist-before-launching-any-app-2a8h); [Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/); [Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **13.4 True words:** No invented numbers, users or praise. No asking for votes. Done when each claim has a source. ([Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **13.5 Your own list:** Mail to people who asked to hear from you, and to nobody else. Done when the list shows when each said yes. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer); [Indie Hackers, a launch checklist](https://www.indiehackers.com/post/the-saas-launch-checklist-i-share-with-every-founder-friend-382fa22573))

## 14. The day

Fewer changes, more watching. Start: on the day.

- **14.1 Last look:** Go or no go list, newest backup, alerts on, a fresh sign-up. Done when each line has a time. ([Google SRE book, launch checklist](https://sre.google/sre-book/launch-checklist/))
- **14.2 Hands off:** Only repairs go live. Done when the list of changes for the day is short. (no source, a judgement call)
- **14.3 Answer:** Reply fast and kindly in the first hours. Done when no question is older than the owner's own limit. ([Vadim Kravcenko, launch day](https://vadimkravcenko.com/en/the-launch-day/))
- **14.4 Write it down:** What happened, when, and what people asked. Done when the notes exist the same evening. (no source, a judgement call)

## 15. The week after

A launch starts the work. Start: in the first week.

- **15.1 Repair and say so:** Repair what people reported, and tell them. Done when each reporter got an answer. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **15.2 Look at the path:** How many came, signed up, got the first result and came back. Done when the biggest loss is named. ([Indie Hackers, a launch checklist](https://www.indiehackers.com/post/the-saas-launch-checklist-i-share-with-every-founder-friend-382fa22573); [Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))
- **15.3 Where from:** Which place brought people who stayed. Done when the next step uses it. ([DEV, the launch checklist](https://dev.to/joncphillips/the-launch-checklist-2l9f))
- **15.4 Take away:** Test switches, extra rights and temporary limits are gone. Done when the list is empty. (no source, a judgement call)
- **15.5 Next launch:** Each larger feature or city is a small launch again. Done when the date and the group are chosen. ([Y Combinator, launching and growth](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer))

## What the sources are

Google's book describes launches at a very large company. Two chapters were read in summary, and only what fits a small team was used. The posts by founders are one person's experience each. The page by Google on mail holds Gmail's own rules, and other mailboxes have theirs. Legal pages differ by country, so the list says what to ask a lawyer, not what the law is.
