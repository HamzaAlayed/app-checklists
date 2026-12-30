# Performance checklist: reasons and sources

The reason and the source of each item in [the performance checklist](../checklists/performance.md). The numbers match. Sources were opened in December 2026. The items are in our own words, and some go further than the source or bring several together.

## 1. Measure first

This task changes no code. Without numbers, the easy things get polished and the slow one stays. Start: always, and before any code.

- **1.1 Audit file:** Write docs/performance-audit.md: the screens on the main path, who uses them, on which phones and connections, and from which countries. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.2 Real visitors:** Look for numbers from real visitors first: Google's report on real Chrome users, the CDN or the host. A test in a lab comes second. Done when the audit says which numbers are from real people and which from a test. ([web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp); [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb))
- **1.3 Targets:** For three visits out of four: main content within 2.5 seconds, an answer to a press within 0.2 seconds, a layout shift of 0.1 or less, first byte within 0.8 seconds. Done when each screen on the main path has its four numbers beside these. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp); [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp); [web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls); [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb))
- **1.4 A slow phone:** Test with a mid-range phone setting and a slow 4G setting, three runs, and take the middle one. Test signed-in screens too. Done when the audit names the setting, the date and the tool. ([web.dev, performance budgets](https://web.dev/articles/performance-budgets-101); no source, a judgement call)
- **1.5 Where the time goes:** For each slow screen, split it: the way to the server, the server's work, the database, the download, the browser's work. Done when each has one biggest part, with its number. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp); [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb))
- **1.6 Order:** Mark each item below Applies, Already good, or Doesn't apply. Put the ones that apply in order by how many users wait and for how long. Leave out what is already fast. Done when the owner has read it and said which tasks to start. (no source, a judgement call)

## 2. The first view

People leave while a page is still empty, and search engines count it. Start: always.

- **2.1 Main content in the page:** The largest text or picture is in the HTML that the server sends, not added later by a script. Done when it is there with scripts switched off. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp))
- **2.2 Main picture:** It loads at once, with a high priority, and never late. Give a high priority to one or two pictures at most. Done when the network view shows it among the first files. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp); [web.dev, loading images late](https://web.dev/articles/browser-level-image-lazy-loading); [Web Almanac 2025, performance](https://almanac.httparchive.org/en/2025/performance))
- **2.3 What blocks the page:** No script stops the page in the head. The CSS needed for the first view is small, and the rest comes later. Done when the report on blocking files is empty, or each has a reason. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp))
- **2.4 Redirects:** The usual address opens without one. Links inside the app point to the final address. Done when a test of the main links finds none. ([web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb); [High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))
- **2.5 Other hosts:** Few hosts are needed for the first view. Connect early only to one or two that it really needs. Done when the first view works from the app's own address. ([web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript); [High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))

## 3. Pictures and video

Pictures are the largest part of the median home page, about 900 KB on a phone. Start: only if the app shows pictures or video.

- **3.1 Size:** Store two or three widths and let the browser choose. Never send the original from a phone's camera. Done when a 360 px screen downloads a picture made for it. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp); [Web Almanac 2025, page weight](https://almanac.httparchive.org/en/2025/page-weight))
- **3.2 Format:** A modern format such as WebP or AVIF, with a sensible quality. Drawings and icons as SVG. Done when the total before and after is in the pull request. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp); [web.dev, fonts](https://web.dev/articles/font-best-practices))
- **3.3 Late loading:** Pictures below the first view load when they come near. The first ones don't wait. Done when the network view shows only the visible ones at the start. ([web.dev, loading images late](https://web.dev/articles/browser-level-image-lazy-loading))
- **3.4 Space kept:** Width and height, or a fixed shape, on every picture, video and frame. Done when nothing jumps when they arrive. ([web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls); [web.dev, loading images late](https://web.dev/articles/browser-level-image-lazy-loading))
- **3.5 Made once:** Sizes are made at upload, in a queue, and kept. No request makes a picture while a visitor waits. Done when opening a page makes no picture. (no source, a judgement call)
- **3.6 Same address:** A picture keeps its address, so that the browser can use it again. Links that change on every visit defeat that. Done when the second visit downloads none again. ([web.dev, HTTP cache](https://web.dev/articles/http-cache))
- **3.7 Video and maps:** A still picture first. The player or the map loads on a press, or when it comes near. Done when a page with one weighs about the same until then. ([web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript))

## 4. Styles and fonts

Fonts are small next to pictures, but text waits for them. Start: always.

- **4.1 How many:** One or two families, few weights. The system's font is a good choice for plain text. Done when each font file has a use on the page that loads it. ([web.dev, fonts](https://web.dev/articles/font-best-practices))
- **4.2 Files:** WOFF2, cut to the letters that the language needs. A page doesn't load the font of another language. Done when the Arabic page loads no font it doesn't use, and the same for each language. ([web.dev, fonts](https://web.dev/articles/font-best-practices))
- **4.3 While it loads:** Text shows in another font first, close in size. Choose whether to swap or to keep it. Done when text is there with the font blocked, and nothing jumps. ([web.dev, fonts](https://web.dev/articles/font-best-practices); [web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls))
- **4.4 Early loading:** Ask early for only the one font that the first view needs. Done when no unused early file is reported. ([web.dev, fonts](https://web.dev/articles/font-best-practices))
- **4.5 Unused styles:** Remove styles that no page uses. Load large extra parts only where they are needed. Done when size before and after is in the pull request. ([web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp))

## 5. Scripts

Every script is downloaded, read and run on the user's phone, which costs more than its size shows. Start: always.

- **5.1 What each page loads:** Look at the bundle. Split it by page, so that a public page doesn't carry the signed-in app. Done when the list of the ten largest parts is in the pull request. ([web.dev, performance budgets](https://web.dev/articles/performance-budgets-101); [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp))
- **5.2 Large packages:** Import only the parts used, or use what the browser can do itself. Dates, icons, charts and editors are the usual ones. Done when each package over 30 KB has a reason. ([Bannerbear, technical mistakes](https://bannerbear.com/blog/technical-mistakes-i-made-growing-a-saas-to-k-mrr); no source, a judgement call)
- **5.3 Heavy parts:** Editors, charts and maps load when they are opened. Done when they are absent from the first load. ([web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript); [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp))
- **5.4 Other people's scripts:** List each with its owner and its worth: counting, chat, ads, fonts. Remove what nobody uses. The rest loads after the main content, and where consent is needed, after a yes. Done when the first view is as fast with them as without. ([web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript))
- **5.5 Long work:** No piece of work holds the page for more than 50 ms while people may press something. Split it or put it off. Done when the report on blocking time is under 200 ms on the slow phone. ([web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp))

## 6. Presses and moving layout

A slow answer makes people press twice, and a jump makes them press the wrong thing. Start: always.

- **6.1 Answer to a press:** Show that it was received within 0.2 seconds, then do the work. Done when tried on the slow phone for each button on the main path. ([web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp))
- **6.2 Typing:** A search field waits a moment after the last letter, stops the older request, and never shows an older answer over a newer one. Done when fast typing sends one or two requests. (no source, a judgement call)
- **6.3 Long lists and tables:** Show a page of rows, not all of them. Skip drawing what is far below. Done when the largest account's list still scrolls smoothly. ([web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp))
- **6.4 What comes late:** Banners, messages and loaded parts have their space kept, or lie over the page. Done when the layout shift is 0.1 or less on each main screen. ([web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls))
- **6.5 Movement:** Move things with transform. Respect the setting for less movement. Done when no layout work during the movement. ([web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls))
- **6.6 Back button:** Going back shows the page at once and at the same place. Done when the browser reports no reason against keeping the page. ([web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls))

## 7. Caches and delivery

The fastest request is the one that isn't made. Start: always.

- **7.1 Files with a fingerprint:** Scripts, styles and fonts have a new name when they change and are kept for a year. Done when the second visit downloads none. ([web.dev, HTTP cache](https://web.dev/articles/http-cache); [High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))
- **7.2 Each kind of page:** Say for every answer how long it may be kept and by whom. Private pages: never by a shared cache. Done when a table in the audit covers all kinds. ([web.dev, HTTP cache](https://web.dev/articles/http-cache))
- **7.3 Public pages near the visitor:** A CDN keeps public pages, and the app clears a page when it changes. Done when a second visit from the target country is answered by the CDN. ([web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb); [High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))
- **7.4 Clearing:** Clear only what changed. A large change goes in parts, and each part can fail and run again alone. Done when a test clears thousands of addresses without losing the end of the list. (no source, a judgement call)
- **7.5 Empty cache:** The page is still bearable when the cache is empty, such as after a deploy. When many ask at once, one builds it and the others wait or get the older one. Done when measured right after clearing. ([web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb); [web.dev, HTTP cache](https://web.dev/articles/http-cache))
- **7.6 Results of work:** Keep results that are costly and asked for often, with a time or an event that ends them. First make the work itself fast. Done when each kept result has a line that says what clears it. ([Indie Hackers, a fast product search](https://www.indiehackers.com/post/how-i-run-a-1-7m-product-search-engine-at-66ms-on-a-0-hosting-budget-378c39a000))
- **7.7 Compression and protocol:** Text is sent compressed all the way to the visitor, also from the app's server, over HTTP/2 or 3. Done when the headers show it for a public and a signed-in page. ([High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/); [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb))

## 8. The database

This is where most apps get slow, and it shows only when there is data. Start: only if the app has one.

- **8.1 Find the slow ones:** Turn on the database's own statistics of queries and a log of slow ones. Take the ones with the most time in total, not only the slowest. Done when the audit lists the top ten with calls and times. ([PostgreSQL, pg_stat_statements](https://www.postgresql.org/docs/17/pgstatstatements.html))
- **8.2 Look at the plan:** Read how the database runs each of them, with real numbers. Do it on a copy with as much data as you expect in a year, since small tables behave differently. Done when the plan before and after is in the pull request. ([PostgreSQL, using EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html))
- **8.3 Indexes:** One for each frequent filter and order, in that order of columns, and for the links between tables. Remove those that nothing uses. Done when no frequent query reads a whole large table. ([Bannerbear, technical mistakes](https://bannerbear.com/blog/technical-mistakes-i-made-growing-a-saas-to-k-mrr); [Indie Hackers, a fast product search](https://www.indiehackers.com/post/how-i-run-a-1-7m-product-search-engine-at-66ms-on-a-0-hosting-budget-378c39a000); [The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/))
- **8.4 Queries in a loop:** A list of 50 rows doesn't send 51 queries. Load what belongs together in one go, and let the tests fail when a loop asks again. Done when a test counts the queries of each main list with 1 and with 50 rows. ([Laravel News, stopping hidden queries](https://laravel-news.com/disable-eloquent-lazy-loading-during-development))
- **8.5 Only what is shown:** Read the columns and rows that the screen uses. Leave large text and JSON out of lists. Done when no list reads a large column it doesn't show. (no source, a judgement call)
- **8.6 Pages of lists:** Numbered pages are fine for short lists. For long or fast-growing ones, go on from the last row seen. Done when page 1,000 is as fast as page 1, or can't be reached. ([Use The Index, Luke, paging](https://use-the-index-luke.com/no-offset))
- **8.7 Counts and totals:** Don't count a large table on each visit. Keep the number and change it with the rows, or show "more than 1,000". Done when no main screen counts a large table. ([Bannerbear, technical mistakes](https://bannerbear.com/blog/technical-mistakes-i-made-growing-a-saas-to-k-mrr); [Indie Hackers, a fast product search](https://www.indiehackers.com/post/how-i-run-a-1-7m-product-search-engine-at-66ms-on-a-0-hosting-budget-378c39a000))
- **8.8 Search:** A search inside words uses an index made for it, over one ready column. It doesn't work through every row and every language. Done when tested with a rare word, a frequent word and three words on a year's data. ([Indie Hackers, a fast product search](https://www.indiehackers.com/post/how-i-run-a-1-7m-product-search-engine-at-66ms-on-a-0-hosting-budget-378c39a000); [The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/))
- **8.9 Changes to large tables:** New indexes are built without locking, and large changes run in parts. Done when tried on the copy, with the time it took. ([The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/))

## 9. Work behind the scenes

A page that sends a mail is as slow as the mail server. Start: only if the app sends mail, makes files, imports or calls other services.

- **9.1 Out of the request:** Mails, pictures, exports, imports and calls to others run in a queue. The screen says that it is under way. Done when no request on the main path does them. (no source, a judgement call)
- **9.2 Time limits:** Each job has a time limit that fits the largest case, and is cut into parts when it could pass it. Done when a test runs the largest case. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter); no source, a judgement call)
- **9.3 Run again:** A job can run twice without doing its work twice. Retries wait longer each time, a little unevenly, and end. Done when a test stops a job half-way and starts it again. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter))
- **9.4 Only what changed:** A nightly job or an import works on the rows that changed. Done when a second run right after the first does almost nothing. (no source, a judgement call)
- **9.5 In portions:** Large tables are read in portions, so memory stays level. Done when memory is about the same for 1,000 and 100,000 rows. (no source, a judgement call)
- **9.6 One at a time:** A scheduled job doesn't start while the last one still runs. Heavy ones run when few people are there. Done when each has its line in the audit. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter); no source, a judgement call)

## 10. Calls to other services

Without a time limit, one slow service holds every place in your server. Start: only if the app calls other services while it works.

- **10.1 Time limit:** Every call has one for connecting and one for the whole, chosen from how long the service really takes. Done when a search of the code finds no call without it. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter))
- **10.2 Without them:** The screen still works when the service is slow or down, and says what is missing. Done when tested with the service switched off. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter); no source, a judgement call)
- **10.3 Side by side:** Calls that don't need each other run at the same time, or their results are kept. Done when the time is that of the slowest one, not the sum. ([High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))
- **10.4 Trying again:** Only once or twice, in one place in the code, and only for calls that can safely run twice. Done when a test counts the tries. ([Amazon Builders' Library, timeouts and retries](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter))

## 11. Signed-in screens and APIs

Public pages get all the attention, but paying users live in these screens. Start: only if people sign in or other programs call the app.

- **11.1 Weight of the answer:** Look at what each screen sends: texts of the whole app, whole records, lists nobody sees. Send what the screen uses. Done when the ten heaviest answers are listed, and each has a reason. ([High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/))
- **11.2 Shared data:** What goes with every screen, such as the menu or the user, is small and cheap to get. Done when its queries and its size are counted. (no source, a judgement call)
- **11.3 Next screen:** Fetch the likely next screen early, when a pointer or a finger comes to its link, if opening it changes nothing. Done when moving between the main tabs feels instant. (no source, a judgement call)
- **11.4 Asking again:** Prefer a message from the server, or ask seldom, stop when the tab is hidden, and stop after a while. Done when an open tab left alone for an hour sends few requests. (no source, a judgement call)
- **11.5 API lists:** A largest page size, a choice of fields, and a limit on calls. Done when asking for a million rows gets one page. ([Use The Index, Luke, paging](https://use-the-index-luke.com/no-offset); no source, a judgement call)

## 12. Room to grow

Speed with ten rows says nothing about speed with a hundred thousand. Start: always.

- **12.1 A year's data:** A command fills a copy with made-up data, ten times and a hundred times today's. Done when one command does it, and never on the live site. ([PostgreSQL, using EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html))
- **12.2 What breaks first:** Run the main screens and jobs on it and write down the size at which each passes its target. Done when the audit has the table. ([The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/))
- **12.3 Many at once:** Send the expected number of visitors, then three times as many, to a copy, not to the live site without the owner's yes. Note the slowest one in a hundred, not only the average. Done when the first limit is known: server, database or another service. ([Site Reliability Engineering, Google](https://sre.google/sre-book/monitoring-distributed-systems/))
- **12.4 What grows without end:** For each table, log and folder: how fast it grows, and what cleans or moves it. Done when each has a line. ([The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/))
- **12.5 Limits you pay for:** Rows, connections, storage and calls included in the plan, and how near they are. Done when the owner has the list. ([Bannerbear, technical mistakes](https://bannerbear.com/blog/technical-mistakes-i-made-growing-a-saas-to-k-mrr))

## 13. The server

A setting left as it came is often the cheapest thing to fix. Start: only if you run or rent the server. On a hosted platform, check the same points in its settings.

- **13.1 Close to people:** The server and the database are in the same place, near most users. Done when the audit gives the round trip from the main country. ([High Performance Browser Networking, Ilya Grigorik](https://www.hpbn.co/optimizing-application-delivery/); [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb))
- **13.2 Workers:** The number of workers is chosen on purpose, from the cores and the memory, for the web and for the queue. Done when the settings file says the number and why. ([web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb); no source, a judgement call)
- **13.3 Live settings:** Debug off, code cache on, ready-made configuration, new workers after a deploy. Done when a check at deploy covers each. (no source, a judgement call)
- **13.4 Database settings:** Memory and connections fit the server. A pool stands between when many workers connect. Done when the numbers are written down with the reason. (no source, a judgement call)
- **13.5 How full it is:** Processor, memory, disk and connections are watched, with an alert before they are full. Done when each alert was tried once. ([Site Reliability Engineering, Google](https://sre.google/sre-book/monitoring-distributed-systems/))

## 14. Keep it fast

Most fast apps get slow one small change at a time. Start: always.

- **14.1 Budget:** A largest size for scripts, styles and pictures on each main page, a little above today's. A pull request that passes it fails, or gives its reason. Done when a test with a file that is too large fails. ([web.dev, performance budgets](https://web.dev/articles/performance-budgets-101))
- **14.2 Count of queries:** Tests count the queries of the main screens. Done when adding a loop breaks one. ([Laravel News, stopping hidden queries](https://laravel-news.com/disable-eloquent-lazy-loading-during-development); no source, a judgement call)
- **14.3 Real visitors over time:** Collect the four numbers from real visits, without personal data, by page type and country. Done when the owner can see last week and the week before. ([web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp); [Site Reliability Engineering, Google](https://sre.google/sre-book/monitoring-distributed-systems/))
- **14.4 Server over time:** Time, number, errors and how full it is, for each main route and job. Look at the slowest visits, not the average. Done when an alert comes for what people notice, and only then. ([Site Reliability Engineering, Google](https://sre.google/sre-book/monitoring-distributed-systems/))
- **14.5 After each deploy:** Compare the main numbers with those before. Done when the pull request that made it slower can be found. ([Bannerbear, technical mistakes](https://bannerbear.com/blog/technical-mistakes-i-made-growing-a-saas-to-k-mrr); no source, a judgement call)
- **14.6 Stop:** When the targets are met, stop. Write down what was left out and why. Done when the audit ends with that list. (no source, a judgement call)

## What the sources are

The targets in 1.3 are Google's own limits for "good", counted for three visits out of four. The Web Almanac measures millions of public home pages, not apps behind a sign-in. The posts by founders show what went wrong for one person each. For the two books, one chapter each was read, in summary, not the whole book. The numbers 30 KB, 50 ms and 200 ms in task 5 are our own rules of thumb.
