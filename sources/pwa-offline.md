# Installable and offline web apps checklist – reasons and sources

Find the same item number in the [Installable and offline web apps checklist](../checklists/pwa-offline.md). Browser guidance describes behaviour when each page was written, and Chrome, Safari and Firefox differ. Test on the browsers the project supports, and treat any figure on a linked page as that vendor's value at the time.

## 1. Map what is installed and cached

- **1.1 Inventory.** A service worker and its caches reach every visitor, not only people who install the app. [MDN, caching](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching)
- **1.2 Offline promise.** Project choice. Later offline checks need a stated promise to test against. [web.dev, offline UX guidelines](https://web.dev/articles/offline-ux-design-guidelines)
- **1.3 Support matrix.** Whether and how an app can be installed differs by browser and by platform. [MDN, making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable)
- **1.4 Priorities.** A faulty worker can leave returning users with a blank or stale page. [Chrome, removing buggy service workers](https://developer.chrome.com/docs/workbox/remove-buggy-service-workers)

## 2. Manifest and install

- **2.1 Manifest fields.** Chromium browsers require certain manifest members before they offer install, and other browsers differ. [MDN, making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable) · [web.dev, install criteria](https://web.dev/articles/install-criteria)
- **2.2 Stable identity.** Without an `id` the browser uses the start URL as the identity, and a manifest with a new identity is treated as a different app. [MDN, manifest id](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/id) · [W3C, Web Application Manifest](https://www.w3.org/TR/appmanifest/)
- **2.3 Maskable icon.** Platforms crop maskable icons to different shapes, and only the safe zone is sure to stay visible. [W3C, Web Application Manifest](https://www.w3.org/TR/appmanifest/) · [web.dev, maskable icons](https://web.dev/articles/maskable-icon)
- **2.4 Install offer.** An install offer that interrupts a journey or returns after being dismissed annoys users. [web.dev, promoting install](https://web.dev/articles/promote-install)
- **2.5 Manual install platforms.** iOS and iPadOS show no install prompt, so users add the app by hand from the share menu. [web.dev, Learn PWA: installation](https://web.dev/learn/pwa/installation) · [WebKit, Home Screen web apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
- **2.6 Start state.** On Apple devices each installed copy has its own storage, so the app can start with no session. [web.dev, Learn PWA: installation](https://web.dev/learn/pwa/installation)
- **2.7 Standalone navigation.** Pages outside the scope open with browser controls, and a sign-in on another origin returns only when it reaches a URL inside the scope. [MDN, manifest scope](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope) · [web.dev, Learn PWA: window management](https://web.dev/learn/pwa/windows)
- **2.8 Manifest changes.** Some platforms apply a changed manifest only when the user installs the app again. [web.dev, Learn PWA: update](https://web.dev/learn/pwa/update) · [W3C, Web Application Manifest](https://www.w3.org/TR/appmanifest/)

## 3. Service worker lifecycle

- **3.1 Scope and registration.** A worker can intercept every request for pages in its scope, and overlapping scopes make it harder to tell which worker controls a page. [MDN, register()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register)
- **3.2 Update delivery.** Imported scripts can still come from the HTTP cache, and a worker served from a new file name may never reach users who hold the old one. [web.dev, the service worker lifecycle](https://web.dev/articles/service-worker-lifecycle) · [Chrome, fresher service workers](https://developer.chrome.com/blog/fresher-sw)
- **3.3 Several tabs.** A new worker waits until old tabs close, and one that skips the wait ends up controlling pages loaded by the old version. [web.dev, the service worker lifecycle](https://web.dev/articles/service-worker-lifecycle) · [Chrome, handling service worker updates](https://developer.chrome.com/docs/workbox/handling-service-worker-updates)
- **3.4 Old versions.** A returning user may hold a worker many versions old, not the previous one. [web.dev, the service worker lifecycle](https://web.dev/articles/service-worker-lifecycle)
- **3.5 Kill switch.** A no-op worker at the same URL replaces a faulty one. Deleting the file leaves the old worker registered, and unregistering takes effect only on later navigations. [Chrome, removing buggy service workers](https://developer.chrome.com/docs/workbox/remove-buggy-service-workers) · [web.dev, Learn PWA: update](https://web.dev/learn/pwa/update) · [W3C, Service Workers](https://www.w3.org/TR/service-workers/)
- **3.6 Worker failure.** An error in a fetch handler can leave a blank page, while a request the worker does not handle goes to the network as usual. [Chrome, removing buggy service workers](https://developer.chrome.com/docs/workbox/remove-buggy-service-workers)

## 4. Caches and storage

- **4.1 Strategy per resource.** Resources differ in how fresh they must be, and for some an outdated response is worse than none. [MDN, caching](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching)
- **4.2 Old caches.** A new worker does not remove earlier caches by itself, and cache storage is shared by every app on the origin. [web.dev, Learn PWA: update](https://web.dev/learn/pwa/update) · [web.dev, Learn PWA: caching](https://web.dev/learn/pwa/caching)
- **4.3 Quota and eviction.** A write beyond the quota fails with an error, and a browser that evicts an origin deletes all of its data together. [MDN, storage quotas and eviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) · [WebKit, storage policy](https://webkit.org/blog/14403/updates-to-storage-policy/)
- **4.4 Cross-origin and media.** The status of an opaque response cannot be read, so a cached error can keep being served, and media streamed at runtime is only fetched in part. [Chrome, caching resources during runtime](https://developer.chrome.com/docs/workbox/caching-resources-during-runtime) · [Chrome, serving cached audio and video](https://developer.chrome.com/docs/workbox/serving-cached-audio-and-video)
- **4.5 Data left after uninstall.** Removing the icon may leave the app's stored data on the device. [web.dev, Learn PWA: installation](https://web.dev/learn/pwa/installation)

## 5. Offline use

- **5.1 Offline page.** Without a fallback page the user gets nothing useful when a navigation fails offline. [web.dev, offline fallback page](https://web.dev/articles/offline-fallback-page)
- **5.2 Stale labels.** Users need to know the app's state and which actions they can still take without a connection. [web.dev, offline UX guidelines](https://web.dev/articles/offline-ux-design-guidelines)
- **5.3 Queued changes.** Background sync is missing in some browsers, and the browser chooses when to retry a failed sync, so a queued change can arrive late or twice. [Chrome, retrying requests when back online](https://developer.chrome.com/docs/workbox/retrying-requests-when-back-online) · [WICG, Web Background Synchronization](https://wicg.github.io/background-sync/spec/)
- **5.4 Rejected sync.** A sync library may retry only network failures, so a change the server refuses can vanish unless the app handles the response. [Chrome, retrying requests when back online](https://developer.chrome.com/docs/workbox/retrying-requests-when-back-online)
- **5.5 Unsynced work at risk.** Browser storage can be removed without the user being asked unless it has been made persistent. [WHATWG, Storage Standard](https://storage.spec.whatwg.org/) · [MDN, storage quotas and eviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)

## 6. Platform features and release

- **6.1 Share, file and link handling.** Other apps can send anything to a share target, in any field. [MDN, manifest share_target](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target) · [Chrome, Web Share Target API](https://developer.chrome.com/docs/capabilities/web-apis/web-share-target)
- **6.2 Shortcuts and badges.** The platform decides whether shortcuts and badges appear at all. [MDN, manifest shortcuts](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/shortcuts) · [MDN, badges on the app icon](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Display_badge_on_app_icon)
- **6.3 Store packaging.** An Android Trusted Web Activity expects the app and the site to come from the same developer, and checks this through a published Digital Asset Links statement. [Android, Trusted Web Activities](https://developer.android.com/develop/ui/views/layout/webapps/trusted-web-activities) · [Google, Digital Asset Links](https://developers.google.com/digital-asset-links/v1/getting-started)
- **6.4 Installed-mode checks.** An installed window can behave differently from a browser tab, and the display mode shows which one a session used. [web.dev, Learn PWA: installation](https://web.dev/learn/pwa/installation) · [web.dev, Learn PWA: detection](https://web.dev/learn/pwa/detection)
- **6.5 Close the audit.** Project choice. A result holds only for the browser versions and devices that were tested.
