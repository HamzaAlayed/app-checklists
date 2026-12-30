# Performance checklist for any project: 14 tasks for Claude Code

A general checklist for websites and web apps. It knows nothing about this project, so measure first and skip what is already fast. Work without a number before and after is a guess.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Every pull request says what was measured, how, before and after. If a change brings no gain, take it out again.
3. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
4. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
5. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
6. Test with made-up data on your own copy. Never put load on the live site, or on a service that belongs to someone else, without the owner's yes.
7. Speed never costs safety. A cache must not show one person's page to another, and a check of rights is never skipped to save time.
8. Don't remove features, change the look, delete data or buy a larger server. Put those as questions to the owner. Ask before adding a package or a service.
9. Prefer the smallest change: an index, a smaller picture, one query less. A new system comes last.
10. If you can't measure something, say so. Don't tick it.

## Task 1 of 14: Measure first

START: always, and before any code.
GOAL: a short audit with numbers, so work goes where users wait.

- [ ] 1.1 **Audit file.** Write docs/performance-audit.md: the screens on the main path, who uses them, on which phones and connections, and from which countries. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **Real visitors.** Look for numbers from real visitors first: Google's report on real Chrome users, the CDN or the host. A test in a lab comes second. DONE WHEN the audit says which numbers are from real people and which from a test.
- [ ] 1.3 **Targets.** For three visits out of four: main content within 2.5 seconds, an answer to a press within 0.2 seconds, a layout shift of 0.1 or less, first byte within 0.8 seconds. DONE WHEN each screen on the main path has its four numbers beside these.
- [ ] 1.4 **A slow phone.** Test with a mid-range phone setting and a slow 4G setting, three runs, and take the middle one. Test signed-in screens too. DONE WHEN the audit names the setting, the date and the tool.
- [ ] 1.5 **Where the time goes.** For each slow screen, split it: the way to the server, the server's work, the database, the download, the browser's work. DONE WHEN each has one biggest part, with its number.
- [ ] 1.6 **Order.** Mark each item below Applies, Already good, or Doesn't apply. Put the ones that apply in order by how many users wait and for how long. Leave out what is already fast. DONE WHEN the owner has read it and said which tasks to start.

## Task 2 of 14: The first view

START: always.
GOAL: the main text or picture shows within 2.5 seconds on a slow phone.

- [ ] 2.1 **Main content in the page.** The largest text or picture is in the HTML that the server sends, not added later by a script. DONE WHEN it is there with scripts switched off.
- [ ] 2.2 **Main picture.** It loads at once, with a high priority, and never late. Give a high priority to one or two pictures at most. DONE WHEN the network view shows it among the first files.
- [ ] 2.3 **What blocks the page.** No script stops the page in the head. The CSS needed for the first view is small, and the rest comes later. DONE WHEN the report on blocking files is empty, or each has a reason.
- [ ] 2.4 **Redirects.** The usual address opens without one. Links inside the app point to the final address. DONE WHEN a test of the main links finds none.
- [ ] 2.5 **Other hosts.** Few hosts are needed for the first view. Connect early only to one or two that it really needs. DONE WHEN the first view works from the app's own address.

## Task 3 of 14: Pictures and video

START: only if the app shows pictures or video.
GOAL: nobody downloads more picture than their screen can show.

- [ ] 3.1 **Size.** Store two or three widths and let the browser choose. Never send the original from a phone's camera. DONE WHEN a 360 px screen downloads a picture made for it.
- [ ] 3.2 **Format.** A modern format such as WebP or AVIF, with a sensible quality. Drawings and icons as SVG. DONE WHEN the total before and after is in the pull request.
- [ ] 3.3 **Late loading.** Pictures below the first view load when they come near. The first ones don't wait. DONE WHEN the network view shows only the visible ones at the start.
- [ ] 3.4 **Space kept.** Width and height, or a fixed shape, on every picture, video and frame. DONE WHEN nothing jumps when they arrive.
- [ ] 3.5 **Made once.** Sizes are made at upload, in a queue, and kept. No request makes a picture while a visitor waits. DONE WHEN opening a page makes no picture.
- [ ] 3.6 **Same address.** A picture keeps its address, so that the browser can use it again. Links that change on every visit defeat that. DONE WHEN the second visit downloads none again.
- [ ] 3.7 **Video and maps.** A still picture first. The player or the map loads on a press, or when it comes near. DONE WHEN a page with one weighs about the same until then.

## Task 4 of 14: Styles and fonts

START: always.
GOAL: text can be read at once, and nothing jumps when the font arrives.

- [ ] 4.1 **How many.** One or two families, few weights. The system's font is a good choice for plain text. DONE WHEN each font file has a use on the page that loads it.
- [ ] 4.2 **Files.** WOFF2, cut to the letters that the language needs. A page doesn't load the font of another language. DONE WHEN the Arabic page loads no font it doesn't use, and the same for each language.
- [ ] 4.3 **While it loads.** Text shows in another font first, close in size. Choose whether to swap or to keep it. DONE WHEN text is there with the font blocked, and nothing jumps.
- [ ] 4.4 **Early loading.** Ask early for only the one font that the first view needs. DONE WHEN no unused early file is reported.
- [ ] 4.5 **Unused styles.** Remove styles that no page uses. Load large extra parts only where they are needed. DONE WHEN size before and after is in the pull request.

## Task 5 of 14: Scripts

START: always.
GOAL: a page loads only the code it uses, and stays free to answer.

- [ ] 5.1 **What each page loads.** Look at the bundle. Split it by page, so that a public page doesn't carry the signed-in app. DONE WHEN the list of the ten largest parts is in the pull request.
- [ ] 5.2 **Large packages.** Import only the parts used, or use what the browser can do itself. Dates, icons, charts and editors are the usual ones. DONE WHEN each package over 30 KB has a reason.
- [ ] 5.3 **Heavy parts.** Editors, charts and maps load when they are opened. DONE WHEN they are absent from the first load.
- [ ] 5.4 **Other people's scripts.** List each with its owner and its worth: counting, chat, ads, fonts. Remove what nobody uses. The rest loads after the main content, and where consent is needed, after a yes. DONE WHEN the first view is as fast with them as without.
- [ ] 5.5 **Long work.** No piece of work holds the page for more than 50 ms while people may press something. Split it or put it off. DONE WHEN the report on blocking time is under 200 ms on the slow phone.

## Task 6 of 14: Presses and moving layout

START: always.
GOAL: a press is answered at once, and nothing moves under the finger.

- [ ] 6.1 **Answer to a press.** Show that it was received within 0.2 seconds, then do the work. DONE WHEN tried on the slow phone for each button on the main path.
- [ ] 6.2 **Typing.** A search field waits a moment after the last letter, stops the older request, and never shows an older answer over a newer one. DONE WHEN fast typing sends one or two requests.
- [ ] 6.3 **Long lists and tables.** Show a page of rows, not all of them. Skip drawing what is far below. DONE WHEN the largest account's list still scrolls smoothly.
- [ ] 6.4 **What comes late.** Banners, messages and loaded parts have their space kept, or lie over the page. DONE WHEN the layout shift is 0.1 or less on each main screen.
- [ ] 6.5 **Movement.** Move things with transform. Respect the setting for less movement. DONE WHEN no layout work during the movement.
- [ ] 6.6 **Back button.** Going back shows the page at once and at the same place. DONE WHEN the browser reports no reason against keeping the page.

## Task 7 of 14: Caches and delivery

START: always.
GOAL: what was fetched or worked out once isn't done again, and nobody sees another person's page.

- [ ] 7.1 **Files with a fingerprint.** Scripts, styles and fonts have a new name when they change and are kept for a year. DONE WHEN the second visit downloads none.
- [ ] 7.2 **Each kind of page.** Say for every answer how long it may be kept and by whom. Private pages: never by a shared cache. DONE WHEN a table in the audit covers all kinds.
- [ ] 7.3 **Public pages near the visitor.** A CDN keeps public pages, and the app clears a page when it changes. DONE WHEN a second visit from the target country is answered by the CDN.
- [ ] 7.4 **Clearing.** Clear only what changed. A large change goes in parts, and each part can fail and run again alone. DONE WHEN a test clears thousands of addresses without losing the end of the list.
- [ ] 7.5 **Empty cache.** The page is still bearable when the cache is empty, such as after a deploy. When many ask at once, one builds it and the others wait or get the older one. DONE WHEN measured right after clearing.
- [ ] 7.6 **Results of work.** Keep results that are costly and asked for often, with a time or an event that ends them. First make the work itself fast. DONE WHEN each kept result has a line that says what clears it.
- [ ] 7.7 **Compression and protocol.** Text is sent compressed all the way to the visitor, also from the app's server, over HTTP/2 or 3. DONE WHEN the headers show it for a public and a signed-in page.

## Task 8 of 14: The database

START: only if the app has one.
GOAL: each screen asks few questions, and each is answered through an index.

- [ ] 8.1 **Find the slow ones.** Turn on the database's own statistics of queries and a log of slow ones. Take the ones with the most time in total, not only the slowest. DONE WHEN the audit lists the top ten with calls and times.
- [ ] 8.2 **Look at the plan.** Read how the database runs each of them, with real numbers. Do it on a copy with as much data as you expect in a year, since small tables behave differently. DONE WHEN the plan before and after is in the pull request.
- [ ] 8.3 **Indexes.** One for each frequent filter and order, in that order of columns, and for the links between tables. Remove those that nothing uses. DONE WHEN no frequent query reads a whole large table.
- [ ] 8.4 **Queries in a loop.** A list of 50 rows doesn't send 51 queries. Load what belongs together in one go, and let the tests fail when a loop asks again. DONE WHEN a test counts the queries of each main list with 1 and with 50 rows.
- [ ] 8.5 **Only what is shown.** Read the columns and rows that the screen uses. Leave large text and JSON out of lists. DONE WHEN no list reads a large column it doesn't show.
- [ ] 8.6 **Pages of lists.** Numbered pages are fine for short lists. For long or fast-growing ones, go on from the last row seen. DONE WHEN page 1,000 is as fast as page 1, or can't be reached.
- [ ] 8.7 **Counts and totals.** Don't count a large table on each visit. Keep the number and change it with the rows, or show "more than 1,000". DONE WHEN no main screen counts a large table.
- [ ] 8.8 **Search.** A search inside words uses an index made for it, over one ready column. It doesn't work through every row and every language. DONE WHEN tested with a rare word, a frequent word and three words on a year's data.
- [ ] 8.9 **Changes to large tables.** New indexes are built without locking, and large changes run in parts. DONE WHEN tried on the copy, with the time it took.

## Task 9 of 14: Work behind the scenes

START: only if the app sends mail, makes files, imports or calls other services.
GOAL: nobody waits on a screen for work that can be done after the answer.

- [ ] 9.1 **Out of the request.** Mails, pictures, exports, imports and calls to others run in a queue. The screen says that it is under way. DONE WHEN no request on the main path does them.
- [ ] 9.2 **Time limits.** Each job has a time limit that fits the largest case, and is cut into parts when it could pass it. DONE WHEN a test runs the largest case.
- [ ] 9.3 **Run again.** A job can run twice without doing its work twice. Retries wait longer each time, a little unevenly, and end. DONE WHEN a test stops a job half-way and starts it again.
- [ ] 9.4 **Only what changed.** A nightly job or an import works on the rows that changed. DONE WHEN a second run right after the first does almost nothing.
- [ ] 9.5 **In portions.** Large tables are read in portions, so memory stays level. DONE WHEN memory is about the same for 1,000 and 100,000 rows.
- [ ] 9.6 **One at a time.** A scheduled job doesn't start while the last one still runs. Heavy ones run when few people are there. DONE WHEN each has its line in the audit.

## Task 10 of 14: Calls to other services

START: only if the app calls other services while it works.
GOAL: another company's slow hour isn't yours.

- [ ] 10.1 **Time limit.** Every call has one for connecting and one for the whole, chosen from how long the service really takes. DONE WHEN a search of the code finds no call without it.
- [ ] 10.2 **Without them.** The screen still works when the service is slow or down, and says what is missing. DONE WHEN tested with the service switched off.
- [ ] 10.3 **Side by side.** Calls that don't need each other run at the same time, or their results are kept. DONE WHEN the time is that of the slowest one, not the sum.
- [ ] 10.4 **Trying again.** Only once or twice, in one place in the code, and only for calls that can safely run twice. DONE WHEN a test counts the tries.

## Task 11 of 14: Signed-in screens and APIs

START: only if people sign in or other programs call the app.
GOAL: the daily screens are as fast as the public ones.

- [ ] 11.1 **Weight of the answer.** Look at what each screen sends: texts of the whole app, whole records, lists nobody sees. Send what the screen uses. DONE WHEN the ten heaviest answers are listed, and each has a reason.
- [ ] 11.2 **Shared data.** What goes with every screen, such as the menu or the user, is small and cheap to get. DONE WHEN its queries and its size are counted.
- [ ] 11.3 **Next screen.** Fetch the likely next screen early, when a pointer or a finger comes to its link, if opening it changes nothing. DONE WHEN moving between the main tabs feels instant.
- [ ] 11.4 **Asking again.** Prefer a message from the server, or ask seldom, stop when the tab is hidden, and stop after a while. DONE WHEN an open tab left alone for an hour sends few requests.
- [ ] 11.5 **API lists.** A largest page size, a choice of fields, and a limit on calls. DONE WHEN asking for a million rows gets one page.

## Task 12 of 14: Room to grow

START: always.
GOAL: you know what breaks first and at what size.

- [ ] 12.1 **A year's data.** A command fills a copy with made-up data, ten times and a hundred times today's. DONE WHEN one command does it, and never on the live site.
- [ ] 12.2 **What breaks first.** Run the main screens and jobs on it and write down the size at which each passes its target. DONE WHEN the audit has the table.
- [ ] 12.3 **Many at once.** Send the expected number of visitors, then three times as many, to a copy, not to the live site without the owner's yes. Note the slowest one in a hundred, not only the average. DONE WHEN the first limit is known: server, database or another service.
- [ ] 12.4 **What grows without end.** For each table, log and folder: how fast it grows, and what cleans or moves it. DONE WHEN each has a line.
- [ ] 12.5 **Limits you pay for.** Rows, connections, storage and calls included in the plan, and how near they are. DONE WHEN the owner has the list.

## Task 13 of 14: The server

START: only if you run or rent the server. On a hosted platform, check the same points in its settings.
GOAL: the server uses what it has, and one heavy task doesn't stop the rest.

- [ ] 13.1 **Close to people.** The server and the database are in the same place, near most users. DONE WHEN the audit gives the round trip from the main country.
- [ ] 13.2 **Workers.** The number of workers is chosen on purpose, from the cores and the memory, for the web and for the queue. DONE WHEN the settings file says the number and why.
- [ ] 13.3 **Live settings.** Debug off, code cache on, ready-made configuration, new workers after a deploy. DONE WHEN a check at deploy covers each.
- [ ] 13.4 **Database settings.** Memory and connections fit the server. A pool stands between when many workers connect. DONE WHEN the numbers are written down with the reason.
- [ ] 13.5 **How full it is.** Processor, memory, disk and connections are watched, with an alert before they are full. DONE WHEN each alert was tried once.

## Task 14 of 14: Keep it fast

START: always.
GOAL: a slow change is noticed before users notice it.

- [ ] 14.1 **Budget.** A largest size for scripts, styles and pictures on each main page, a little above today's. A pull request that passes it fails, or gives its reason. DONE WHEN a test with a file that is too large fails.
- [ ] 14.2 **Count of queries.** Tests count the queries of the main screens. DONE WHEN adding a loop breaks one.
- [ ] 14.3 **Real visitors over time.** Collect the four numbers from real visits, without personal data, by page type and country. DONE WHEN the owner can see last week and the week before.
- [ ] 14.4 **Server over time.** Time, number, errors and how full it is, for each main route and job. Look at the slowest visits, not the average. DONE WHEN an alert comes for what people notice, and only then.
- [ ] 14.5 **After each deploy.** Compare the main numbers with those before. DONE WHEN the pull request that made it slower can be found.
- [ ] 14.6 **Stop.** When the targets are met, stop. Write down what was left out and why. DONE WHEN the audit ends with that list.
