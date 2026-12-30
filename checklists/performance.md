# Performance checklist

Measure where people wait in a website or web app. For a check asking for an improvement, an existing result within the agreed target plus evidence that the relevant safeguard works can count as Verified. Skip the change and record that baseline.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use synthetic data on an isolated copy. Simulate external services and disable outgoing messages, payments and tracking. Never generate load against production or someone else's service. Use only existing, approved, aggregate visitor data.
6. Keep access checks and privacy protections in place. Never change live settings or clear live caches during a test. Ask before adding a package, service or tracking. Leave changes to features, appearance, real data and infrastructure spending to the owner.
7. Start with the smallest change. Compare like runs using the same route, data, build settings, device, network and cache state. Record units, run counts and spread. Compare cold and warm cache runs separately. Set a target before testing and use it for every claim of improvement. If the difference is within normal variation, repeat the test or mark the claimed improvement Unverified. Leave changes without a demonstrated benefit out of the pull request.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 14: Measure first

START: always, before making changes.

GOAL: a short audit shows where people wait and what a meaningful improvement would look like.

- [ ] 1.1 **Audit file.** Write `docs/performance-audit.md`. List the main journeys, routes, device types and connection assumptions. DONE WHEN a short summary identifies the slowest steps and links to the baseline measurements.
- [ ] 1.2 **Real visitors.** Look for existing data from real users, such as the Chrome UX Report (CrUX). Separate page, origin and server measurements. DONE WHEN each figure has a source, scope, time window and sample size if available. Flag missing coverage.
- [ ] 1.3 **Core Web Vitals.** For real visits, compare the 75th percentile on mobile and desktop separately. Aim for Largest Contentful Paint (LCP) ≤ 2.5 s, Interaction to Next Paint (INP) ≤ 200 ms and Cumulative Layout Shift (CLS) ≤ 0.1. Track time to first byte (TTFB) separately as a diagnostic, using 0.8 s as a guide. DONE WHEN the audit lists all three metrics and TTFB for each measured group, identifies missed targets and labels missing field evidence Unverified.
- [ ] 1.4 **Repeatable lab runs.** Use a production build with a mid-range phone profile and throttled network. Repeat each case at least three times, including signed-in paths. DONE WHEN the results include the tool, settings, cache state, actions, median and range. Keep Total Blocking Time (TBT) and scripted interactions separate from field INP.
- [ ] 1.5 **Where the time goes.** Trace each slow screen through the network, server, database, downloads and rendering. DONE WHEN the audit points to the largest measured delay on the critical path and identifies any missing timings.
- [ ] 1.6 **Order.** Classify each item from task 2 onwards using the four statuses. Prioritise by users affected, delay and confidence. DONE WHEN every number is covered and each proposed change names a baseline, target and retest for the owner to consider.
- [ ] 1.7 **Journey timing.** Define a start and completion signal for a key action, including any background step the user waits for. DONE WHEN a repeatable trace reports time to feedback, time to the completed result and failure rate separately.

## Task 2 of 14: The first view

START: always.

GOAL: find what determines when the main text or picture appears and remove avoidable delay.

- [ ] 2.1 **Main content in the page.** Identify the LCP element. Make its content or resource discoverable early where the architecture permits. DONE WHEN a trace shows less delay before it loads or renders and the same content is visible to the right user.
- [ ] 2.2 **Main picture.** Load the likely LCP image eagerly, never lazily, and give that one image a high fetch priority. Keep high priority to one or two images on a page. DONE WHEN the trace shows earlier discovery or less queueing, a single download and LCP within target or measurably improved without delaying other essential resources.
- [ ] 2.3 **What blocks the page.** Defer avoidable blocking scripts. Keep render-blocking styles to those the first view needs and load the rest later. DONE WHEN a trace identifies remaining blockers, records their purpose and shows the first view is styled correctly.
- [ ] 2.4 **Redirects.** Point internal links at the final URL where possible. Preserve required HTTPS, language and sign-in redirects. DONE WHEN each remaining redirect on the main path has a documented purpose.
- [ ] 2.5 **Other hosts.** Check which external hosts the first view needs. Keep early connections only where they save time and respect consent. DONE WHEN the trace shows each early connection being used and the effect on load time.
- [ ] 2.6 **While the server works.** Where the server needs measurable time to build a page, consider 103 Early Hints for the critical stylesheet, script or host. Skip this when the response is already fast. DONE WHEN a trace shows each hinted file or connection starting before the final response arrives and being used, and the first view is no slower.

## Task 3 of 14: Pictures and video

START: if the app shows pictures, video, maps or other embeds.

GOAL: deliver the detail users need without making them wait for unnecessary downloads.

- [ ] 3.1 **Size.** Serve responsive sizes for the displayed width and pixel density. DONE WHEN phone and desktop traces identify the chosen files, dimensions and bytes, and high-density screens retain sharp detail.
- [ ] 3.2 **Format.** Compare formats such as WebP and AVIF against the existing file. Use trusted vector artwork where appropriate. DONE WHEN a supported version loads in each target browser, preserves detail and reduces bytes.
- [ ] 3.3 **Late loading.** Defer offscreen images and eagerly load visible ones. DONE WHEN the main image starts promptly and distant images wait until the browser approaches them.
- [ ] 3.4 **Space kept.** Width and height, or a fixed shape, on every picture, video and frame. DONE WHEN a throttled load shows no layout shift caused by those elements.
- [ ] 3.5 **Made once.** Reuse generated image variants. Precompute common sizes if on-demand generation is a measured delay. DONE WHEN a repeat request uses the existing variant and replacing the source updates it.
- [ ] 3.6 **Same address.** Keep stable, versioned URLs for public images. Preserve expiry and authorisation for private images. DONE WHEN unchanged public images are reused, replacements appear and private access still expires.
- [ ] 3.7 **Video and maps.** Show a lightweight preview before loading an optional player or map. Respect consent and offer a keyboard action. DONE WHEN the initial trace excludes the heavy embed and activating it works with keyboard and touch.
- [ ] 3.8 **Video files.** For video the site hosts itself, set a poster image, stop the browser fetching the file before play unless it autoplays, and replace animated GIFs with muted video. DONE WHEN the initial trace shows the poster and no video bytes beyond metadata for videos that do not autoplay, and each replaced animation is smaller than the GIF it replaced.

## Task 4 of 14: Styles and fonts

START: always.

GOAL: text can be read at once, and nothing jumps when the font arrives.

- [ ] 4.1 **How many.** Check actual font use and avoid unnecessary weights and families. Preserve script coverage and brand requirements. DONE WHEN each font file has a use on the page that loads it.
- [ ] 4.2 **Files.** Use compressed web fonts and language subsets where useful. Keep fallback coverage for mixed text. DONE WHEN language samples, names, digits and punctuation render correctly and no unused subset is fetched.
- [ ] 4.3 **While it loads.** Text shows in another font first, close in size. Choose whether to swap or to keep it. DONE WHEN text remains readable when the font is blocked and replacing it stays within the layout budget.
- [ ] 4.4 **Early loading.** Preload a font only if it delays the first view. DONE WHEN the browser uses the preload once, gives no unused-preload warning and the first text appears sooner.
- [ ] 4.5 **Unused styles.** Remove unused styles only after checking conditional states, themes and locales. DONE WHEN CSS bytes decrease and an error state, an open menu and each theme still render correctly.

## Task 5 of 14: Scripts

START: only if the site runs scripts.

GOAL: keep the main thread available while the page loads and responds to input.

- [ ] 5.1 **What each page loads.** Inspect the largest scripts by route and split out code used only elsewhere. DONE WHEN the public page transfers fewer bytes and the first signed-in navigation still meets its target.
- [ ] 5.2 **Large packages.** Find the largest dependencies by transferred size. Import only the parts used or use an existing browser feature where equivalent. DONE WHEN bytes decrease and tests cover the affected behaviour, including locales where relevant.
- [ ] 5.3 **Heavy parts.** Defer optional editors, charts and maps until needed. DONE WHEN unused code stays out of the first view and opening the feature shows timely feedback, including on failure.
- [ ] 5.4 **Other people's scripts.** List third-party scripts by owner, purpose, consent and cost. Defer optional ones and flag unused ones for removal. DONE WHEN runs with the scripts enabled and blocked show their cost, and no consent-dependent request starts early.
- [ ] 5.5 **Long work.** Trace main-thread tasks longer than 50 ms that delay input. Treat TBT as a lab diagnostic. Split or defer the expensive work. DONE WHEN repeating the same interaction shows shorter blocking periods and quicker feedback.
- [ ] 5.6 **Repeated use.** Repeat navigation, opening and closing a heavy view, and leaving it idle. Observe retained resources and duplicate work. DONE WHEN after warm-up, memory stays within the stated budget and each interaction triggers the expected number of handlers and requests.
- [ ] 5.7 **Minified output.** Check that the production build minifies the scripts and styles it serves, including inline blocks and vendored copies. DONE WHEN an audit of the built pages lists no unminified script or stylesheet served by the project and the pages still pass their tests.
- [ ] 5.8 **Code for old browsers.** Compare the build's browser targets with the browsers the project supports. Remove polyfills and transforms for features every supported browser already has. DONE WHEN the recorded targets match the support policy, script bytes decrease and tests pass in the oldest supported browser.

## Task 6 of 14: Presses and moving layout

START: always.

GOAL: users get prompt feedback and controls stay in place.

- [ ] 6.1 **Answer to a press.** Measure delay from a click, tap or keypress to the next visual response. Show progress while longer work runs. DONE WHEN the same scripted actions meet the agreed response target and completion remains clear.
- [ ] 6.2 **Typing.** Avoid redundant searches. Cancel or ignore stale responses. Simulate out-of-order replies and clearing the field during a search. DONE WHEN only the latest input determines the results and an old response never repopulates a cleared field.
- [ ] 6.3 **Long lists and tables.** Page or virtualise large lists if rendering holds up the user. DONE WHEN a large synthetic list meets the scrolling target and keyboard navigation, selection and screen reader access still work.
- [ ] 6.4 **What comes late.** Reserve space for late content and keep overlays clear of controls. DONE WHEN a trace through load and interaction shows the source of shifts and a repeat run meets the layout budget.
- [ ] 6.5 **Movement.** Prefer transforms and opacity for motion where appropriate. Respect reduced motion. DONE WHEN the trace shows less layout work and reduced motion leaves every action usable.
- [ ] 6.6 **Back button.** Check Back and Forward through a list and detail view. Test whether each page can use the browser's back/forward cache and fix avoidable blockers. DONE WHEN the browser's back/forward cache test restores the page or lists each remaining blocker with a reason, position and filters return, and going Back after sign-out reveals no private content.
- [ ] 6.7 **Size of the page.** Count the elements on the heaviest screens and measure style and layout time after an interaction. Remove needless wrappers and create hidden or repeated content only when it is needed. DONE WHEN the audit records the element count for each screen and a trace of the same interaction shows less style and layout time, or the count is already within the agreed budget.
- [ ] 6.8 **Forced layout.** Find scripts that read sizes or positions straight after changing the page. Group the reads before the writes. DONE WHEN a trace of the same interaction reports no forced layout from the project's own code, or lists each remaining case with its cost and reason.
- [ ] 6.9 **Phone viewport.** Check that every page template sets a viewport with a width, normally the device width, and an initial scale of at least 1. Leave zoom enabled. DONE WHEN the rendered HTML of each template contains one such setting and a mobile audit reports no viewport warning.

## Task 7 of 14: Caches and delivery

START: always.

GOAL: reuse work where it is safe and serve the right version to the right person.

- [ ] 7.1 **Files with a fingerprint.** Give public, fingerprinted assets long cache lifetimes and change the URL when the content changes. DONE WHEN a warm visit reuses unchanged files and a new build fetches the changed version.
- [ ] 7.2 **Each kind of page.** List each response type, who may store it, its lifetime and how it expires. Exclude private responses from shared caches. DONE WHEN header checks and two test accounts on the same URL confirm the policy.
- [ ] 7.3 **Public pages near the visitor.** Use an existing CDN for genuinely public pages where it reduces delay. DONE WHEN a cache hit returns the correct language and content, a change becomes visible on schedule and personalised pages bypass the shared cache.
- [ ] 7.4 **Clearing.** Invalidate affected entries in bounded, retryable batches. DONE WHEN a simulated failure mid-batch can resume and the last affected address eventually serves fresh content.
- [ ] 7.5 **Empty cache.** Measure a cold start on the isolated copy. Coordinate simultaneous rebuilds of popular entries. DONE WHEN a burst stays within the agreed limit for latency and rebuilds, without serving expired permissions or private data.
- [ ] 7.6 **Results of work.** Cache costly, repeated results only with a clear key, lifetime and invalidation rule. DONE WHEN tests cover an update, expiry, changes of permissions and two customers asking for the same record number.
- [ ] 7.7 **Compression and protocol.** Check compression for eligible text assets and the protocol negotiated with the browser. Preserve exclusions for sensitive responses. DONE WHEN the report compares encoding, negotiated protocol and transferred bytes for representative assets and pages.
- [ ] 7.8 **Offline and application caches.** If a service worker or client cache stores responses, limit stored data and clear private state when access ends. DONE WHEN after sign-out and an account switch, online and offline views reveal no previous user's data. A version update also replaces stale public assets.
- [ ] 7.9 **Checking again.** Give pages and other unversioned responses a validator such as an entity tag, and answer conditional requests correctly. DONE WHEN a repeat request carrying the stored validator returns 304 with no body for unchanged content and the full new response after a change.

## Task 8 of 14: The database

START: only if the app has one.

GOAL: find expensive queries and improve them without changing results or slowing writes unduly.

- [ ] 8.1 **Find the slow ones.** Use existing aggregate query statistics or collect them on the test copy. Rank by total time. DONE WHEN the audit lists frequent costly query patterns, call counts and durations without query values or customer data.
- [ ] 8.2 **Look at the plan.** Compare execution plans on representative synthetic data. Use an isolated, disposable database for tools that execute the statement, including `EXPLAIN ANALYZE`. DONE WHEN the report compares estimated and actual rows, work and time for the same inputs.
- [ ] 8.3 **Indexes.** Test candidate indexes against actual filter, join and ordering patterns. Keep a faster scan when appropriate. Check existing indexes before adding one. DONE WHEN the report compares plans, read times, write cost and storage against the target and flags proposed removals for review.
- [ ] 8.4 **Queries in a loop.** Batch related lookups and guard against a query per row. DONE WHEN a test counts queries for 1 and 50 rows, checks the results and fails on a new per-row lookup.
- [ ] 8.5 **Only what is shown.** Select the rows and fields each view needs, including those required for access checks. DONE WHEN a trace confirms unused large fields are absent and permissions and displayed results are unchanged.
- [ ] 8.6 **Pages of lists.** For slow deep pages consider a cursor with a stable order and unique tie-breaker. DONE WHEN early and deep pages meet the budget and rows with equal sort values appear exactly once across pages on a fixed data set.
- [ ] 8.7 **Counts and totals.** Optimise expensive counts only where measured. Keep exact totals where required and label approximations. DONE WHEN tests compare the displayed total with the permitted rows after inserts and deletes, within the agreed freshness window.
- [ ] 8.8 **Search.** Choose a search strategy that matches the language, data and query types. DONE WHEN representative rare, common and multi-word searches meet the target and still return the expected permitted results.
- [ ] 8.9 **Changes to large tables.** Plan large changes in resumable steps. Use the database's online index options where suitable. DONE WHEN a rehearsal on a copy records duration, lock waits, write impact, free space and a recovery plan for an interrupted run.
- [ ] 8.10 **Upkeep and statistics.** Check that routine maintenance reaches the busiest tables, that space from deleted and updated rows is reclaimed and that planner statistics are refreshed after large data changes. Use existing approved figures for the live database. DONE WHEN a plan taken after a bulk load and a statistics refresh on the test copy shows estimated rows close to actual rows, and the audit lists the last maintenance and statistics times for each large table or marks them Unverified.

## Task 9 of 14: Work behind the scenes

START: only if the app sends mail, makes files, imports or calls other services.

GOAL: nobody waits on a screen for work that can be done after the answer.

- [ ] 9.1 **Out of the request.** Queue slow work that can finish later. Keep required decisions in the request and enqueue after any dependent transaction commits. DONE WHEN the screen reports progress and eventual success or failure, and a rolled-back change triggers no work.
- [ ] 9.2 **Time limits.** Set bounded job timeouts and divide work that may exceed them. DONE WHEN the largest supported case completes and a forced timeout leaves a recoverable state.
- [ ] 9.3 **Run again.** Make retries safe after partial completion. Limit attempts and increase the delay with some randomness. Interrupt a test job after a side effect and replay it. DONE WHEN the replay leaves one completed effect and persistent failure stops at the retry limit.
- [ ] 9.4 **Only what changed.** Process only changes where practical. DONE WHEN a repeat run produces no duplicate results and a late change is picked up on the next run.
- [ ] 9.5 **In portions.** Read large inputs in batches. DONE WHEN small and large runs process every row and their recorded peak memory fits the same budget.
- [ ] 9.6 **One at a time.** Prevent unsafe overlap between scheduled runs. Provide recovery if one worker stops. DONE WHEN two simultaneous starts cannot duplicate work and a later run can recover after an interruption.
- [ ] 9.7 **Queue delay.** Measure oldest pending work and end-to-end completion under a bounded burst. DONE WHEN after the burst the queue returns to its target within the recovery window and stale jobs follow expiry rules.

## Task 10 of 14: Calls to other services

START: only if the app calls other services while it works.

GOAL: a slow or unavailable service has a predictable effect on the app.

- [ ] 10.1 **Time limit.** Set connection and overall deadlines from measured latency and the time available to the caller. DONE WHEN a simulated slow connection and slow response both stop within the budget.
- [ ] 10.2 **Without them.** Degrade optional features when a service fails. Stop actions that require an unavailable permission or payment decision. DONE WHEN a simulated outage leaves unrelated work usable and no unconfirmed action marked successful.
- [ ] 10.3 **Side by side.** Run independent calls together only within agreed concurrency and service limits. DONE WHEN elapsed time improves and peak simultaneous calls stay within the limit, even with one slow dependency.
- [ ] 10.4 **Trying again.** Retry only transient failures on safe operations. Bound attempts and total time in one layer. DONE WHEN simulated failures show the expected attempts, no retries on a permanent error and no duplicate side effect.

## Task 11 of 14: Signed-in screens and APIs

START: if people sign in, views share data or the app provides APIs.

GOAL: signed-in screens and APIs meet their own response and size budgets.

- [ ] 11.1 **Weight of the answer.** Compare the largest responses to what their consumers use. Preserve documented API contracts. DONE WHEN the before and after sizes show a reduction and existing clients still receive the required fields.
- [ ] 11.2 **Shared data.** Measure shared menu and user data on each main view. DONE WHEN the query count and transferred bytes stay within the agreed per-view budgets.
- [ ] 11.3 **Next screen.** Consider prefetching a likely next page only for safe, read-only requests. Respect permissions, data-saving preferences and connection limits. DONE WHEN the measured navigation gain meets its target, extra bytes stay within budget and unused requests cause no changes.
- [ ] 11.4 **Asking again.** Set a refresh interval and a freshness target. Pause unnecessary polling in hidden tabs and avoid duplicate subscriptions. DONE WHEN a timed background test stays within the request budget and the view catches up once on return.
- [ ] 11.5 **API lists.** Bound list size and request rate on the server. Allow only permitted fields. DONE WHEN omitted and excessive sizes stay bounded, invalid sizes follow the contract, excess calls are limited and restricted fields stay hidden.

## Task 12 of 14: Room to grow

START: when the app has traffic, storage or data growth to plan for.

GOAL: find the first limit within a safe test range, or record how far the test went.

- [ ] 12.1 **Representative data.** Prepare a repeatable way to fill a disposable copy with synthetic data. Choose sizes from expected growth and available capacity. DONE WHEN the generator refuses a non-test target and records row counts and distribution.
- [ ] 12.2 **What breaks first.** Run the same journeys and jobs at increasing data sizes. DONE WHEN a table shows latency and errors at each size, the first missed target or the largest passing case tested.
- [ ] 12.3 **Many at once.** On the isolated copy, set ceilings for load, duration and resource use. Increase gradually and stop at the first limit. DONE WHEN the report gives workload, concurrency, duration, throughput, error rate, latency percentiles (p50, p95 and p99 where sample size permits) and the first bottleneck or highest safe run.
- [ ] 12.4 **What grows without end.** Estimate growth for tables, logs and files. Check existing retention and cleanup rules. DONE WHEN the audit identifies growth rate, capacity and cleanup responsibility for each major store.
- [ ] 12.5 **Limits you pay for.** Compare expected use with plan limits for connections, requests and storage. DONE WHEN the owner has the current limits and remaining capacity for each applicable resource. Mark missing figures Unverified.
- [ ] 12.6 **Sustained demand.** Run a time-bounded workload on the isolated copy with defined abort thresholds. DONE WHEN the report records throughput, errors, resource trends and recovery after demand stops, with any threshold breach left Open.

## Task 13 of 14: The server

START: if you operate a server or have access to equivalent hosting settings.

GOAL: keep capacity available for interactive work even while heavy jobs run.

- [ ] 13.1 **Close to people.** Measure the round trip from the main user regions and between the app and its database, using approved reports. DONE WHEN the audit identifies the costly link and any region or data residency constraints.
- [ ] 13.2 **Workers.** Size web and queue workers against available memory, CPU and database connections. DONE WHEN a mixed test stays inside all three budgets and interactive requests still meet latency targets.
- [ ] 13.3 **Live settings.** Check the production build and deployment configuration for debug settings, appropriate caches and worker reloads. DONE WHEN a rehearsal picks up the new version with debug off and no stale configuration.
- [ ] 13.4 **Database settings.** Budget database connections and memory across all app instances, workers and pools. DONE WHEN peak demand leaves room for maintenance and measured connection waits meet the target.
- [ ] 13.5 **How full it is.** Watch processor, memory, disk and connection use. DONE WHEN a simulated threshold crossing reaches the test alert receiver and recovery clears the alert.

## Task 14 of 14: Keep it fast

START: always.

GOAL: catch regressions in testing and monitor the results after release.

- [ ] 14.1 **Budget.** Set route budgets for scripts, styles and images based on acceptable load times. Specify whether sizes are compressed. DONE WHEN a test build over budget identifies the route, resource and excess, and an in-budget build passes.
- [ ] 14.2 **Count of queries.** Record a query-count budget for each main list and enforce it in the automated test run. DONE WHEN the run fails and names the list and count when a budget is exceeded, and passes at the recorded baseline.
- [ ] 14.3 **Real visitors over time.** Use approved aggregate field data by page type and device. Exclude identifiers and sensitive URLs. DONE WHEN the report compares equivalent time windows and states coverage. If data is missing, mark this Unverified and propose a collection plan for approval.
- [ ] 14.4 **Server over time.** Track request volume, latency percentiles, errors and resource saturation for important routes and jobs. DONE WHEN a simulated user-visible failure triggers a useful test alert and recovery clears it.
- [ ] 14.5 **After each deploy.** Use release markers to compare like periods before and after an authorised deploy. DONE WHEN the report names the versions, affected routes, measured change and any confounding factors. Keep pending field checks Unverified.
- [ ] 14.6 **Stop.** Stop when agreed targets are met. Update `docs/performance-audit.md` with results, remaining gaps and reasons to defer further work. DONE WHEN each item from task 2 onwards retains a status and the owner can see what still needs evidence.
