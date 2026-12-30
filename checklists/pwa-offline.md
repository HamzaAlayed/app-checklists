# Installable and offline web apps checklist

Review a web app that can be installed, registers a service worker or promises offline use. Check install, service worker updates, stored data and offline work on the browsers and platforms the project supports.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use a test origin and a throwaway browser profile. Never unregister a live worker, clear real users' storage, change a live manifest or publish to a store. Browser behaviour changes between versions, so record the browser and version for each check. Ask the owner for dated evidence from real devices where an emulator cannot show the behaviour.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 6: Map what is installed and cached

START: when the site has a web app manifest or a service worker, or promises offline use.

GOAL: know what is installed, what is stored on the device and what should work offline.

- [ ] 1.1 **Inventory.** List each web app manifest, each service worker with its script URL and scope, and each cache and other store on the device with its purpose and measured size. DONE WHEN the audit matches what developer tools show on a used test profile, and every registration, cache and store has an owner or is flagged as unexplained.
- [ ] 1.2 **Offline promise.** For each main journey, record the owner's decision on whether it works offline, is read-only offline or needs a connection. DONE WHEN every journey in the audit has one of the three answers and any public claim of offline use matches it.
- [ ] 1.3 **Support matrix.** Name the browsers and platforms where the project supports install and offline use, and how install happens on each. DONE WHEN the matrix gives each supported browser and platform pair an install route or the words not installable, and each later result names the pairs it was tested on.
- [ ] 1.4 **Priorities.** Classify every later item and rank users stuck on an old version, lost unsent work and private data left on a device first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 6: Manifest and install

START: when the app can be installed.

GOAL: the installed app has the right name, icon, start page and scope on every supported platform.

- [ ] 2.1 **Manifest fields.** Check that every page links the manifest and that the name, short name, start URL, scope, display mode and colours are set on purpose. Compare the manifest with the current install requirements of each supported browser. DONE WHEN developer tools report no manifest errors or warnings, the start URL is inside the scope, and after ordinary use of the page each browser in the support matrix offers install on the test origin or its unmet requirement is recorded.
- [ ] 2.2 **Stable identity.** Set an explicit `id` in the manifest and keep it the same in every release. Treat a changed `id`, or a changed start URL when no `id` is set, as a new app for installed users. DONE WHEN the manifest has an `id`, developer tools show the same app identity before and after a test release that moves the start URL, and a release check fails when the `id` value changes.
- [ ] 2.3 **Maskable icon.** Provide a separate icon with the maskable purpose and keep the logo inside its safe zone. Leave the ordinary icon without extra padding. DONE WHEN a mask preview, such as the minimum safe area view in developer tools, shows the whole logo on the maskable icon, and no image is declared for both purposes.
- [ ] 2.4 **Install offer.** Show the app's own install button or banner only after the browser signals that install is possible, and keep it out of the main journey. Let the user dismiss it and remember that choice. DONE WHEN the button or banner is absent in installed mode and in browsers that send no such signal, a dismissed offer stays hidden on later visits until a recorded condition is met, and it never covers a sign-in, payment or form step.
- [ ] 2.5 **Manual install platforms.** Where a supported platform has no install prompt, such as Add to Home Screen on iOS and iPadOS, show short instructions in browser mode only and test the route on a real device. DONE WHEN dated owner evidence from a real device shows the app added from the share menu and opening without browser controls under the intended name and icon, and the instructions are hidden in installed mode. Without device evidence the item stays Unverified.
- [ ] 2.6 **Start state.** Launch the installed app from its icon when signed out, with an expired session, with the network off and with empty storage, as on a second install. DONE WHEN each launch shows a usable screen, a sign-in page or the app's offline page, and never a blank page, a browser error or another user's data.
- [ ] 2.7 **Standalone navigation.** Use the installed app where it has no browser bar. Check Back, reload, links to other sites, sign-in through another origin, payment windows and pop-ups. DONE WHEN each of these can be completed and returned from in installed mode on each supported platform, every page meant to be part of the app is inside the manifest scope, and no screen is a dead end.
- [ ] 2.8 **Manifest changes.** Record how a change to the name, icon or start URL reaches an app that is already installed on each supported platform. Keep the previous start URL working. DONE WHEN the audit states the update route per platform, a test change is seen on an installed test app wherever the platform updates it, and the old start URL still opens the app.

## Task 3 of 6: Service worker lifecycle

START: when a service worker is registered.

GOAL: every user gets a new version promptly, and a faulty worker can be removed.

- [ ] 3.1 **Scope and registration.** Register one worker at the intended scope. Keep admin areas, other apps on the origin and paths that must never be intercepted outside the scope, or exclude them in the fetch handler. DONE WHEN developer tools show one registration per intended scope with no overlap, a page outside the scope has no controlling worker, and a request to an excluded path reaches the network unchanged.
- [ ] 3.2 **Update delivery.** Serve the worker script from the same URL in every release. Check how the script and the scripts it imports are cached, and state how soon a release must reach an app that is already open. Trigger an update check from the page where the browser's own checks are too rare for that. DONE WHEN after a test release each supported browser finds the new worker on the next navigation, a tab left open receives it within the stated time, and a change made only in an imported script is picked up too.
- [ ] 3.3 **Several tabs.** Record the owner's decision on whether a new worker waits for old tabs to close or takes over at once. Where it takes over at once, keep pages loaded by the old version working or ask the user to reload. DONE WHEN with two tabs open on the old version a test release leaves both usable, a tab that needs the new version shows a reload prompt that keeps unsaved input, and no tab silently mixes old and new files.
- [ ] 3.4 **Old versions.** Test an upgrade from a release several versions back, not only from the last one. Check that a screen cached by an old release fails safely when it asks for a file or an API response that has changed. DONE WHEN a test profile left on the oldest release still in use upgrades in one step, and an old cached screen that requests a removed file or a changed API shows an update message instead of a blank page or a wrong result.
- [ ] 3.5 **Kill switch.** Keep a no-op worker ready to replace the live one at the same script URL, with a documented way to delete its caches. Rehearse it on the test origin. DONE WHEN a test profile controlled by a deliberately broken worker loads from the network again after the no-op worker is deployed, without the user clearing anything, the broken worker's caches are gone after the documented step, and the runbook names who may trigger it.
- [ ] 3.6 **Worker failure.** Make the fetch handler respond only to the requests it is meant to serve. Give every cached route a fallback for a cache miss, a rejected promise and a slow network. DONE WHEN with the caches emptied and with a forced error in one strategy a navigation still loads from the network, a network-first route on a stalled connection answers from its cache or the offline page within its recorded timeout, and write requests and unlisted routes pass through without a response from the worker.

## Task 4 of 6: Caches and storage

START: when responses or data are stored on the device.

GOAL: stored data is fresh enough, bounded and gone when it should be.

- [ ] 4.1 **Strategy per resource.** Record the caching strategy for pages, API responses, static files and media. Use a network-only strategy where an old answer is worse than no answer, such as prices, stock, balances and permissions. DONE WHEN every route pattern in the worker maps to a recorded strategy, and on a network-only route a fixture whose server value changed is never shown from a cache.
- [ ] 4.2 **Old caches.** Delete the caches that the current version no longer uses when the new worker activates. Give this app's cache names their own prefix and leave other names alone. DONE WHEN after an upgrade the cache list holds only current names, stored size does not grow from release to release, and a cache that belongs to another app on the same origin is untouched.
- [ ] 4.3 **Quota and eviction.** Compare stored size with the browser's storage estimate, cap caches that grow while the app runs and handle a failed write. Treat removal of all the origin's data by the browser as a normal event. DONE WHEN a simulated quota error during a cache or database write is caught without breaking the page, runtime caches stop at their recorded limit, and a profile whose site data was removed starts cleanly and fetches what it needs again.
- [ ] 4.4 **Cross-origin and media.** Decide on purpose whether to cache responses from other origins and audio or video. Request cached cross-origin files with CORS, keep opaque responses out of cache-first routes and test range requests against cached media. DONE WHEN a failed cross-origin response is not served from a cache on the next load, any cached opaque responses are capped in number, and cached media plays and seeks offline or is recorded as online only.
- [ ] 4.5 **Data left after uninstall.** Record what stays on the device after the app is uninstalled or its icon is removed on each supported platform. Tell users how to remove it, and record the owner's decision on what a shared device may keep. DONE WHEN the audit lists per supported platform what the browser still holds for the origin after the test app is uninstalled, and the published removal steps clear it on a test profile.

## Task 5 of 6: Offline use

START: when any journey is promised offline.

GOAL: offline work is honest about its state, and queued changes are neither lost nor duplicated.

- [ ] 5.1 **Offline page.** Serve the app's own page when a navigation fails, with the network off and with the server unreachable. Store that page and the files it needs when the worker installs. DONE WHEN in each supported browser opening an uncached URL inside the scope shows the app's offline page with a way to retry, not the browser's error page, both with the network off and with the server unreachable, and the page renders without a network request.
- [ ] 5.2 **Stale labels.** Show when offline data was last updated. Disable actions that need a connection and give the reason. DONE WHEN an offline test session shows the age of each cached list or record, every action that cannot work offline is disabled or explained before the user tries it, and nothing from a cache is presented as live.
- [ ] 5.3 **Queued changes.** Store each change made offline on the device, show it as pending and send it when the connection returns. Give each change a stable identifier and reuse it on every retry. Where background sync is missing, send the queue when the app is next opened. DONE WHEN in each supported browser a change made offline survives closing and reopening the app, shows as pending until the server confirms it, leaves the queue empty after a reconnect, and a captured retry carries the same identifier as the first attempt.
- [ ] 5.4 **Rejected sync.** Decide what happens when the server refuses a queued change because the session expired, the record changed meanwhile or the data is no longer valid. Keep the user's input and tell them. DONE WHEN a queued change that meets an expired session stays queued until the user signs in again, and one that meets a conflict or a validation error is shown to the user with their input intact and is not retried without end.
- [ ] 5.5 **Unsynced work at risk.** Tell users which work exists only on this device until it syncs, and what clearing site data or uninstalling would lose. Request persistent storage where unsynced work matters. DONE WHEN the app shows which changes are not yet synced, its help or settings text says that clearing site data or uninstalling loses them, and the audit records for each supported browser whether a test profile was granted persistent storage.

## Task 6 of 6: Platform features and release

START: when the app uses installed-app features, is listed in a store or ships releases to installed users.

GOAL: extra capabilities work or degrade cleanly, and installed mode is tested before each release.

- [ ] 6.1 **Share, file and link handling.** Test each declared share target, file handler and link handler with ordinary and with hostile input. Validate what arrives as untrusted input, on the server as well. DONE WHEN sharing text, a link and a file into the installed test app opens the right screen, each declared file and link handler opens the right screen too, a share with missing, swapped or oversized fields is rejected or cleaned without an error page or a script running, and the receiving page works offline or shows the offline page.
- [ ] 6.2 **Shortcuts and badges.** Check that each manifest shortcut opens a working screen inside the scope, including when signed out. Where the app sets an icon badge, clear it when the items are read, and treat both features as optional. DONE WHEN each shortcut opens the intended screen in installed mode or a sign-in page that returns to it, a test badge is set and then cleared on a platform that supports it, and the app raises no error where badges or shortcuts are missing.
- [ ] 6.3 **Store packaging.** Where the app is wrapped for a store, check that the wrapper proves its link to the site and that the listing matches the live app. DONE WHEN for an Android wrapper the site serves a valid asset links statement naming the release signing certificate and the test build opens the site full screen, and for every store the listing's name, icon and screenshots match the tested build. Store review results stay Unverified until the owner supplies them.
- [ ] 6.4 **Installed-mode checks.** Add installed mode to the release tests for each supported platform, and record the display mode in usage and error reports. DONE WHEN the release record shows the main journey passing in installed mode on each supported platform, and a test session launched from the icon is reported as installed while one in a browser tab is not.
- [ ] 6.5 **Close the audit.** Update the audit with observed results, owners and deferred risks. DONE WHEN every later ID retains evidence or a reason and the browsers, versions and devices tested are explicit.
