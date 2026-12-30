# Notifications by SMS, push and in-app checklist – reasons and sources

Find the same item number in the [Notifications by SMS, push and in-app checklist](../checklists/notifications.md). Twilio, Amazon, Firebase and Android pages describe those providers' own rules and products. Sender registration, allowed sending hours and opt-out duties differ by country and carrier. Confirm them with each provider, and refer legal questions to the owner's adviser. Entries marked “Project choice” describe this workflow.

## 1. Inventory

- **1.1 Message map.** Amazon SNS routes critical texts for reliability and promotional texts for cost, so each message needs a known type. [Amazon SNS, SMS preferences](https://docs.aws.amazon.com/sns/latest/dg/sms_preferences.html)
- **1.2 Senders and credentials.** Replacing a push signing key means every browser has to subscribe again, so each key needs a known owner. [RFC 8292, VAPID](https://www.rfc-editor.org/rfc/rfc8292.html) · [Amazon SNS, SMS preferences](https://docs.aws.amazon.com/sns/latest/dg/sms_preferences.html)
- **1.3 Priorities.** Project choice. The owner sets the order. Texts and calls cost money for each send, and a lost code blocks sign-in. [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)

## 2. Channels and preferences

- **2.1 Preference coverage.** Android lets people change one notification channel and leave the rest, so each type of message needs its own category. [Android, notification channels](https://developer.android.com/develop/ui/views/notifications/channels)
- **2.2 One event, one notice.** Project choice. The same event on three channels reads as three alerts. The Notifications standard applies the same idea to several open tabs. [WHATWG, Notifications API](https://notifications.spec.whatwg.org/)
- **2.3 Fallback.** Project choice. A push service drops a message it cannot deliver in time, so a critical notice needs a second route. [web.dev, web push protocol](https://web.dev/articles/push-notifications-web-push-protocol)
- **2.4 Quiet hours.** Some countries limit the hours for promotional texts. Twilio gives France and India as examples. [Twilio, international SMS guide](https://www.twilio.com/docs/messaging/guides/sending-international-sms-guide)
- **2.5 Grouping.** Many separate alerts in a short time read as spam. [MDN, using the Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API) · [Android, notification groups](https://developer.android.com/develop/ui/views/notifications/group)
- **2.6 Stale notices.** A notice that is no longer relevant should be removed, for example when the person has already read it elsewhere. [MDN, using the Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)

## 3. Text messages

- **3.1 Sender registration.** Countries and carriers set different rules for application texts. Twilio says anyone sending them to the US over a 10DLC number must register, and unregistered traffic meets more filtering and extra carrier fees. [Twilio, international SMS guide](https://www.twilio.com/docs/messaging/guides/sending-international-sms-guide) · [Twilio, A2P 10DLC](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc) · [AWS End User Messaging, registration](https://docs.aws.amazon.com/sms-voice/latest/userguide/registrations.html)
- **3.2 Reply keywords.** Twilio blocks a number that sends a stop word on its own side, so the app's record goes stale unless it listens for the reply. [Twilio, advanced opt-out](https://www.twilio.com/docs/messaging/tutorials/advanced-opt-out)
- **3.3 Number ownership.** A phone number can pass to a new person, who then gets the previous owner's messages. Twilio offers a reassigned-number check for US numbers only. [Twilio, reassigned number lookup](https://www.twilio.com/docs/lookup/v2-api/reassigned-number) · [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) · [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **3.4 Pumping fraud.** Fraudsters request texts and calls to number ranges they earn from. Twilio advises a limit per number range and an alert when fewer codes are used. [Twilio, preventing fraud in Verify](https://www.twilio.com/docs/verify/preventing-toll-fraud) · [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **3.5 Length and encoding.** Twilio bills each segment, and one emoji or curly quote switches the whole text to an encoding with shorter segments. [Twilio, SMS character limit](https://www.twilio.com/docs/glossary/what-sms-character-limit) · [Twilio, link shortening](https://www.twilio.com/docs/messaging/features/link-shortening)
- **3.6 Code format.** The last-line format tells the browser which website a code is meant for, which reduces the phishing risk. [WICG, origin-bound one-time codes](https://wicg.github.io/sms-one-time-codes/) · [Chrome, WebOTP](https://developer.chrome.com/docs/identity/web-apis/web-otp) · [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)

## 4. Push notifications

- **4.1 Subscription lifecycle.** A push service answers 404 or 410 for a subscription that can no longer be used, and the server is expected to remove it. [web.dev, web push protocol](https://web.dev/articles/push-notifications-web-push-protocol) · [Firebase, managing registration tokens](https://firebase.google.com/docs/cloud-messaging/manage-tokens) · [W3C, Push API](https://www.w3.org/TR/push-api/)
- **4.2 Sign-out and shared devices.** Project choice. A push subscription belongs to the browser's service worker and not to a signed-in session, so it keeps working after sign-out unless the app detaches it. [W3C, Push API](https://www.w3.org/TR/push-api/)
- **4.3 Lock-screen content.** Android lets an app limit what a notification shows on the lock screen, and NIST says a device should not display a code while it is locked. [Android, lock screen visibility](https://developer.android.com/develop/ui/views/notifications/build-notification) · [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) · [RFC 8291, message encryption for Web Push](https://www.rfc-editor.org/rfc/rfc8291.html)
- **4.4 Opening a notice.** A click on a web notification does nothing unless the service worker handles it. [web.dev, notification behaviour](https://web.dev/articles/push-notifications-notification-behaviour) · [web.dev, common notification patterns](https://web.dev/articles/push-notifications-common-notification-patterns)
- **4.5 Replace and expire.** A push service stores messages for an offline device, so with a long time to live and no topic the device comes back to outdated and repeated notices. [RFC 8030, HTTP push](https://www.rfc-editor.org/rfc/rfc8030.html) · [web.dev, web push protocol](https://web.dev/articles/push-notifications-web-push-protocol) · [WHATWG, Notifications API](https://notifications.spec.whatwg.org/)
- **4.6 Permission state.** Once a person blocks the browser's prompt, the app cannot ask again, and only the browser's own settings can change it. [web.dev, permission UX](https://web.dev/articles/push-notifications-permissions-ux) · [MDN, using the Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API/Using_the_Notifications_API)

## 5. In-app notices

- **5.1 Read state and counts.** Project choice. A badge that disagrees with the list teaches people to ignore it. W3C asks authors to keep badges for states that truly merit attention. [W3C, Badging API](https://www.w3.org/TR/badging/) · [MDN, Badging API](https://developer.mozilla.org/en-US/docs/Web/API/Badging_API)
- **5.2 Access at read time.** Access has to be checked on every request for the specific item, not once when the notice was written. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **5.3 Kept after the toast.** Project choice. A toast that closes by itself is easy to miss, so an event that matters later needs a lasting entry. The accessibility checklist covers announcing and timing. [WCAG 4.1.3 (AA), Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages)
- **5.4 Mentions and fan-out.** Project choice. One action that notifies many people can be used to spam them or to learn who has an account. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## 6. Delivery and recovery

- **6.1 Outcome states.** A push service's acceptance does not show that the device got the message, and Twilio reports sent and delivered as separate states. [RFC 8030, HTTP push](https://www.rfc-editor.org/rfc/rfc8030.html) · [Twilio, outbound message status callbacks](https://www.twilio.com/docs/messaging/guides/outbound-message-status-in-status-callbacks)
- **6.2 Provider failure.** Firebase tells senders to honour its Retry-After header and to back off when its server is overloaded. [Firebase, FCM error codes](https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode) · [web.dev, web push protocol](https://web.dev/articles/push-notifications-web-push-protocol)
- **6.3 Monitoring.** Firebase's delivery data answers whether messages arrive and why they are dropped. Split it by message class so a failing critical class is not hidden. [Firebase, understanding message delivery](https://firebase.google.com/docs/cloud-messaging/understand-delivery) · [Amazon SNS, SMS preferences](https://docs.aws.amazon.com/sns/latest/dg/sms_preferences.html)
- **6.4 Close the audit.** Project choice. A dated record lets the next reviewer repeat the checks and see what was left open.
