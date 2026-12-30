# Performance checklist – reasons and sources

Find a number from the [Performance checklist](../checklists/performance.md) to see why the check matters. Links give background. Entries marked “Project choice” describe this workflow. The examples and tests are ways to apply the linked guidance within its scope.

## 1. Measure first

- **1.1 Audit file.** A fast landing page can hide a slow checkout or signed-in screen. [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences)
- **1.2 Real visitors.** A result for a whole origin can conceal an expensive page. A server timer ends before the browser finishes rendering. [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences) · [web.dev, Core Web Vitals](https://web.dev/articles/vitals)
- **1.3 Core Web Vitals.** The three metrics cover loading, responsiveness and stability. TTFB helps diagnose loading delays separately. [web.dev, Core Web Vitals](https://web.dev/articles/vitals) · [web.dev, time to first byte](https://web.dev/articles/ttfb)
- **1.4 Repeatable lab runs.** A navigation-only lab run has no user interaction to measure. Three runs are a starting point for spotting noise. [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences) · [web.dev, Core Web Vitals](https://web.dev/articles/vitals) · [Lighthouse, variability](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md)
- **1.5 Where the time goes.** Parallel requests overlap. Adding their durations can overstate how long a person waited. [web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp) · [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb) · [MDN, navigation timing](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming) · [MDN, server timing](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing)
- **1.6 Order.** Project choice. A modest improvement on a frequent action can save more time than a large gain on a rarely used screen.
- **1.7 Journey timing.** A fast first paint can hide a long wait after submission. [MDN, user timing](https://developer.mozilla.org/en-US/docs/Web/API/Performance/measure) · [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)

## 2. The first view

- **2.1 Main content in the page.** A resource hidden behind a sequence of scripts starts later. A full rendering rewrite may cost more than the delay warrants. [web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp)
- **2.2 Main picture.** Giving every image high priority takes away the browser's ability to favour the one that matters. [web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp) · [web.dev, fetch priority](https://web.dev/articles/fetch-priority) · [web.dev, responsive preload](https://web.dev/articles/preload-responsive-images)
- **2.3 What blocks the page.** Deferring a critical stylesheet can trade one delay for a flash of unstyled content. [web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp)
- **2.4 Redirects.** Every avoidable hop delays discovery of the page's other resources. [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb)
- **2.5 Other hosts.** Opening connections speculatively can consume resources or contact a third party before the user chooses to. [web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript) · [High Performance Browser Networking, Ilya Grigorik](https://hpbn.co/optimizing-application-delivery/)
- **2.6 While the server works.** The connection sits idle while the server prepares the page, and a hint for a file the page never uses wastes the visitor's bandwidth. [Chrome for Developers, Early Hints](https://developer.chrome.com/docs/web-platform/early-hints) · [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb)

## 3. Pictures and video

- **3.1 Size.** CSS width alone cannot tell you how many source pixels a screen needs. [web.dev, responsive images](https://web.dev/articles/serve-responsive-images)
- **3.2 Format.** The smallest file is a poor choice if it makes a diagram unreadable. [web.dev, image formats](https://web.dev/articles/choose-the-right-image-format) · [web.dev, responsive images](https://web.dev/articles/serve-responsive-images)
- **3.3 Late loading.** Browsers can start fetching before an image becomes visible, especially on slower connections. [web.dev, loading images late](https://web.dev/articles/browser-level-image-lazy-loading)
- **3.4 Space kept.** Reserving space gives the browser a layout before it has the file dimensions. [web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls)
- **3.5 Made once.** Precomputing every possible size can waste storage on variants nobody requests. [Azure, caching](https://learn.microsoft.com/en-us/azure/architecture/best-practices/caching)
- **3.6 Same address.** A long-lived URL is helpful for a logo and dangerous for a restricted document. [web.dev, HTTP cache](https://web.dev/articles/http-cache) · [AWS, presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)
- **3.7 Video and maps.** An unused embed can download an entire application before the visitor starts reading. [web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript)
- **3.8 Video files.** An animated GIF can weigh several megabytes, and a video below the fold can download before anyone presses play. [web.dev, video performance](https://web.dev/learn/performance/video-performance) · [web.dev, GIFs to video](https://web.dev/articles/replace-gifs-with-videos)

## 4. Styles and fonts

- **4.1 How many.** Unused weights add transfer and processing costs. [web.dev, fonts](https://web.dev/articles/font-best-practices)
- **4.2 Files.** A page in Arabic may still display a Latin name or email address. [web.dev, fonts](https://web.dev/articles/font-best-practices)
- **4.3 While it loads.** Fallback fonts with similar metrics help keep line breaks stable during loading. [web.dev, fonts](https://web.dev/articles/font-best-practices) · [web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls) · [web.dev, web fonts](https://web.dev/articles/optimize-webfont-loading)
- **4.4 Early loading.** An unnecessary font preload competes with the main picture or stylesheet. [web.dev, fonts](https://web.dev/articles/font-best-practices) · [web.dev, web fonts](https://web.dev/articles/optimize-webfont-loading)
- **4.5 Unused styles.** A coverage report for a successful visit can mark all error styles unused. [web.dev, main content (LCP)](https://web.dev/articles/optimize-lcp)

## 5. Scripts

- **5.1 What each page loads.** A smaller first download can shift the wait to the very next click. [web.dev, code splitting](https://web.dev/articles/reduce-javascript-payloads-with-code-splitting) · [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp)
- **5.2 Large packages.** Package size on disk and the cost in a production build can differ sharply. [web.dev, performance budgets](https://web.dev/articles/performance-budgets-101) · [web.dev, script execution](https://web.dev/articles/optimize-javascript-execution)
- **5.3 Heavy parts.** Moving a long wait from page load to first use can make a frequent task slower. [web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript) · [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp)
- **5.4 Other people's scripts.** Third parties can add network and main-thread work even when their widgets are hidden. [web.dev, other people's scripts](https://web.dev/articles/efficiently-load-third-party-javascript)
- **5.5 Long work.** Total blocking time during load and the delay after a particular click measure different things. [web.dev, long tasks](https://web.dev/articles/optimize-long-tasks) · [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp) · [web.dev, Core Web Vitals](https://web.dev/articles/vitals)
- **5.6 Repeated use.** Retained views can slow later actions even when the first visit looks fast. [Chrome for Developers, memory problems](https://developer.chrome.com/docs/devtools/memory-problems) · [MDN, page visibility](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- **5.7 Minified output.** Comments, spacing and long names add bytes to every visit and time to every parse. [Chrome for Developers, minify JavaScript](https://developer.chrome.com/docs/lighthouse/performance/unminified-javascript) · [Chrome for Developers, minify CSS](https://developer.chrome.com/docs/lighthouse/performance/unminified-css)
- **5.8 Code for old browsers.** A build aimed at browsers the project no longer supports ships extra code to everyone else. [Chrome for Developers, legacy JavaScript](https://developer.chrome.com/docs/performance/insights/legacy-javascript)

## 6. Presses and moving layout

- **6.1 Answer to a press.** A quick first paint acknowledges the action. People still need to know whether it finished. [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp) · [web.dev, input delay](https://web.dev/articles/optimize-input-delay)
- **6.2 Typing.** A slow reply to the first letter can overwrite the correct result for the full word. [MDN, cancelling requests](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- **6.3 Long lists and tables.** Rendering fewer rows helps only if users can still reach every result. [web.dev, answer to a press (INP)](https://web.dev/articles/optimize-inp) · [web.dev, content visibility](https://web.dev/articles/content-visibility) · [web.dev, long lists](https://web.dev/articles/virtualize-long-lists-react-window)
- **6.4 What comes late.** A banner can push a target away just as the visitor taps. [web.dev, moving layout (CLS)](https://web.dev/articles/optimize-cls)
- **6.5 Movement.** Animating dimensions can make the browser recalculate layout every frame. [web.dev, animations](https://web.dev/articles/animations-guide) · [W3C, optional motion guidance](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- **6.6 Back button.** A restored page may contain data that has become stale or private since the user left. [web.dev, back/forward cache](https://web.dev/articles/bfcache)
- **6.7 Size of the page.** A very large page tree makes every style and layout pass slower and uses more memory. [Chrome for Developers, DOM size](https://developer.chrome.com/docs/performance/insights/dom-size)
- **6.8 Forced layout.** Reading a size after a change makes the browser lay the page out at once, and doing so in a loop repeats that work many times in one frame. [Chrome for Developers, forced reflow](https://developer.chrome.com/docs/performance/insights/forced-reflow) · [web.dev, layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)
- **6.9 Phone viewport.** Without a mobile viewport a browser can delay each tap by up to 300 ms. [Chrome for Developers, viewport](https://developer.chrome.com/docs/performance/insights/viewport)

## 7. Caches and delivery

- **7.1 Files with a fingerprint.** The fingerprint allows long reuse without trapping users on yesterday's code. [web.dev, HTTP cache](https://web.dev/articles/http-cache)
- **7.2 Each kind of page.** The browser and a shared intermediary can have different permissions to reuse a response. [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [web.dev, HTTP cache](https://web.dev/articles/http-cache)
- **7.3 Public pages near the visitor.** An edge cache can reduce round trips while multiplying the reach of a mistaken cache rule. [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb)
- **7.4 Clearing.** One failed batch can leave a small set of pages stale long after a release. [Azure, cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) · [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs)
- **7.5 Empty cache.** Many misses for the same value can overload the database precisely when the cache is least helpful. [web.dev, HTTP cache](https://web.dev/articles/http-cache) · [Azure, caching](https://learn.microsoft.com/en-us/azure/architecture/best-practices/caching)
- **7.6 Results of work.** The same record number may identify different data for different customers. [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [Azure, cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside)
- **7.7 Compression and protocol.** Measuring only the origin can miss a proxy that changes delivery. [High Performance Browser Networking, Ilya Grigorik](https://hpbn.co/optimizing-application-delivery/) · [MDN, HTTP compression](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression)
- **7.8 Offline and application caches.** The Cache API leaves storage and expiry decisions to the application. HTTP response headers alone cannot enforce its policy. [MDN, Cache API](https://developer.mozilla.org/en-US/docs/Web/API/Cache) · [MDN, service workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- **7.9 Checking again.** Without a validator an expired response is downloaded again in full even when nothing has changed. [RFC 9111, validation](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3) · [web.dev, HTTP cache](https://web.dev/articles/http-cache)

## 8. The database

- **8.1 Find the slow ones.** A cheap query run many times can account for more delay than a rare slow one. [PostgreSQL, query statistics](https://www.postgresql.org/docs/current/pgstatstatements.html)
- **8.2 Look at the plan.** A plan for a tiny table can differ from one for a mature account. Some analysis commands also perform the write being studied. [PostgreSQL, reading query plans](https://www.postgresql.org/docs/current/using-explain.html)
- **8.3 Indexes.** A scan can be cheaper when a query needs much of the table. Extra indexes also cost space and write time. [PostgreSQL, reading query plans](https://www.postgresql.org/docs/current/using-explain.html) · [PostgreSQL, building indexes](https://www.postgresql.org/docs/current/sql-createindex.html) · [PostgreSQL, multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html)
- **8.4 Queries in a loop.** A list can look quick in development with a single row and issue dozens of queries in production. [Laravel News, stopping hidden queries](https://laravel-news.com/disable-eloquent-lazy-loading-during-development) · [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying)
- **8.5 Only what is shown.** Reading large values uses memory and transfer capacity even when the page hides them. [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying)
- **8.6 Pages of lists.** An offset can force the database to walk earlier rows. A non-unique cursor can lose the last row tied at a page boundary. [Use The Index, Luke, paging](https://use-the-index-luke.com/no-offset) · [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying)
- **8.7 Counts and totals.** An approximate count can work for discovery but mislead someone reconciling transactions. [PostgreSQL wiki, slow counting](https://wiki.postgresql.org/wiki/Slow_Counting) · [PostgreSQL, planner statistics](https://www.postgresql.org/docs/current/planner-stats.html)
- **8.8 Search.** An index suited to prefix matches may be a poor fit for words inside a phrase. [PostgreSQL, index types](https://www.postgresql.org/docs/current/indexes-types.html) · [PostgreSQL, full text search](https://www.postgresql.org/docs/current/textsearch-intro.html)
- **8.9 Changes to large tables.** Even a concurrent index build can wait for transactions and use significant resources. [PostgreSQL, building indexes](https://www.postgresql.org/docs/current/sql-createindex.html)
- **8.10 Upkeep and statistics.** Stale statistics lead the planner to poor plans, and rows left behind by updates make tables and indexes larger to scan. [PostgreSQL, routine vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html) · [PostgreSQL, planner statistics](https://www.postgresql.org/docs/current/planner-stats.html)

## 9. Work behind the scenes

- **9.1 Out of the request.** A worker may start before the data it needs is visible. [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs) · [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **9.2 Time limits.** Unbounded work can tie up the entire queue. [Amazon Builders' Library, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs)
- **9.3 Run again.** A worker can finish the external action and stop before recording success. [Amazon Builders' Library, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **9.4 Only what changed.** A timestamp alone can miss updates with identical times or late arrivals. [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs)
- **9.5 In portions.** Batching gains disappear if the code keeps every earlier result in memory. [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying)
- **9.6 One at a time.** A lock with no recovery path can stop a scheduled task indefinitely. [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs)
- **9.7 Queue delay.** A fast request can move an unacceptable wait into the background. [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)

## 10. Calls to other services

- **10.1 Time limit.** A connection timeout by itself leaves the caller waiting for a stalled response. [Amazon Builders' Library, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **10.2 Without them.** A fallback that is safe for a recommendation could grant an unpaid order. [Amazon Builders' Library, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **10.3 Side by side.** Unbounded parallelism can move the queue to the next service. [High Performance Browser Networking, Ilya Grigorik](https://hpbn.co/optimizing-application-delivery/) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **10.4 Trying again.** Several layers each doing a few retries can multiply traffic during an outage. [Amazon Builders' Library, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## 11. Signed-in screens and APIs

- **11.1 Weight of the answer.** A large field can slow every visit even when only one view uses it. [High Performance Browser Networking, Ilya Grigorik](https://hpbn.co/optimizing-application-delivery/) · [Google AIP-180, compatibility](https://google.aip.dev/180)
- **11.2 Shared data.** A small repeated cost becomes important when every page pays it. [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying) · [web.dev, performance budgets](https://web.dev/articles/performance-budgets-101)
- **11.3 Next screen.** A prediction can be wrong. Fetching an unused page can steal bandwidth from the current one. [MDN, speculative loading](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Speculative_loading)
- **11.4 Asking again.** An idle tab can send more traffic over a day than a short active session. [MDN, page visibility](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- **11.5 API lists.** An unbounded list can monopolise workers even if the usual client asks for a small page. [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/) · [Google AIP-158, pagination](https://google.aip.dev/158) · [OWASP, resource consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## 12. Room to grow

- **12.1 Representative data.** A database with one large customer can behave differently from one with many equally small accounts. [PostgreSQL, reading query plans](https://www.postgresql.org/docs/current/using-explain.html) · [Google SRE, launch review](https://sre.google/sre-book/launch-checklist/)
- **12.2 What breaks first.** A passing result tells you how much the system handled under the tested conditions. The actual limit may be higher. [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **12.3 Many at once.** An average can hide the slowest requests. Small samples make high percentiles unstable. [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **12.4 What grows without end.** A slow accumulation of files may first show up as a failed write. [PostgreSQL, monitoring disk usage](https://www.postgresql.org/docs/current/diskusage.html) · [The Bootstrapped Founder, databases at scale](https://thebootstrappedfounder.com/indie-hacking-databases-at-scale/)
- **12.5 Limits you pay for.** A quota can be the first limit reached even with spare CPU and memory. [AWS, service quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) · [FinOps, forecasting](https://www.finops.org/framework/capabilities/forecasting/)
- **12.6 Sustained demand.** A brief peak can miss retained connections or a growing backlog. [Google SRE, overload](https://sre.google/sre-book/handling-overload/) · [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)

## 13. The server

- **13.1 Close to people.** A distant database can add a full network round trip for each sequential query. [High Performance Browser Networking, Ilya Grigorik](https://hpbn.co/optimizing-application-delivery/) · [web.dev, first byte (TTFB)](https://web.dev/articles/optimize-ttfb)
- **13.2 Workers.** A queue can consume every connection while the web workers are idle. [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **13.3 Live settings.** An old worker can keep running the previous code after the files have changed. [Google SRE, launch review](https://sre.google/sre-book/launch-checklist/)
- **13.4 Database settings.** A pool per instance can still exhaust the database when several instances start together. [PostgreSQL, connections](https://www.postgresql.org/docs/current/runtime-config-connection.html)
- **13.5 How full it is.** A threshold is only useful if someone can act before resources run out. [Site Reliability Engineering, Google](https://sre.google/sre-book/monitoring-distributed-systems/)

## 14. Keep it fast

- **14.1 Budget.** Adding a margin to an already slow page makes that delay the new baseline. [web.dev, performance budgets](https://web.dev/articles/performance-budgets-101)
- **14.2 Count of queries.** A query-count test can catch a loop before enough data exists to make it visibly slow. [Laravel News, stopping hidden queries](https://laravel-news.com/disable-eloquent-lazy-loading-during-development) · [Microsoft, efficient queries](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying)
- **14.3 Real visitors over time.** Comparing visits from different device groups can disguise a slowdown. Adding monitoring can change what the app collects. [web.dev, Core Web Vitals](https://web.dev/articles/vitals) · [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences)
- **14.4 Server over time.** An alert needs to identify a symptom that a responder can investigate. [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)
- **14.5 After each deploy.** A deployment and a change in traffic can coincide. The timing alone cannot establish the cause. [Google SRE, canary releases](https://sre.google/workbook/canarying-releases/)
- **14.6 Stop.** Project choice. Stopping with a measured result protects the project from speculative complexity.

## How to read the numbers

Use [Core Web Vitals](https://web.dev/articles/vitals) for real visits. Keep [time to first byte](https://web.dev/articles/ttfb) as a diagnostic. Lab runs, example row counts and suggested budgets help compare changes within a project. Choose workloads that reflect the app and label estimates. PostgreSQL examples illustrate how to read plans. Check the engine and version the project actually uses.
