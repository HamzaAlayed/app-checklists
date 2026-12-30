# Notifications by SMS, push and in-app checklist

Review text messages, push notifications and in-app notices from trigger to delivery, withdrawal or failure. Check the rules of the actual providers, destination countries and devices. Email, marketing permission and the strength of security codes have their own checks in the email, privacy and security checklists.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use a mock provider, the provider's test credentials or a sandbox that delivers to no real phone, with an emulator or a local test browser profile in place of a device. Never message a real phone or device, register a sender, change live sending limits or remove a real opt-out. Simulate provider callbacks and replies yourself, because test credentials may send none. Ask the owner for redacted configuration and delivery evidence.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 6: Inventory

START: when the app sends text messages, automated calls, push notifications or in-app notices.

GOAL: know each message's route, sender and the cost of its failure.

- [ ] 1.1 **Message map.** Prepare a notification audit listing each trigger, recipient source, channel, template and the message type set at the provider, with what happens to the person if the message is late, repeated or lost. DONE WHEN every send call found in the code appears in the map, security codes and safety notices are marked as critical, and each message that costs money per send is flagged.
- [ ] 1.2 **Senders and credentials.** List each phone number, sender name, short code, push signing key, push certificate and provider account with its environment and owner, and note what replacing it would break. DONE WHEN every active route has an owner and dated configuration evidence or a named gap, each push key's entry says which subscriptions depend on it, and test and live credentials are shown to be different.
- [ ] 1.3 **Priorities.** Classify every later item and rank lost security codes, missed safety notices, private details shown to the wrong person and uncapped cost first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 6: Channels and preferences

START: for every message that is optional or can use more than one channel.

GOAL: each person gets one notice per event, on a channel they chose, at a reasonable hour.

- [ ] 2.1 **Preference coverage.** Check each message in the map against the settings screen. Every optional message needs one category, and each category needs a separate switch for each channel it uses. Document the default of each switch. DONE WHEN a new test account matches the documented defaults, turning off any one category and channel pair stops that pair at the mock provider while the other channels of the same category still arrive, and a test fails when a message has no category.
- [ ] 2.2 **One event, one notice.** Decide which channels each event uses and in what order. Clear the other channels when the person reads the notice on one. DONE WHEN one test event produces only the intended channels in the intended order, and reading it in the app marks it read in the list and withdraws or suppresses the pending push and text for that event.
- [ ] 2.3 **Fallback.** For each critical message, name a second route for when the first is switched off, has no valid destination or is not opened within a set time. Record the owner's decision on the waiting time. DONE WHEN a test user with push denied, and another whose push is sent but not opened within the waiting time, each get the critical notice once by the second route, and a user who opened the first notice gets no second copy.
- [ ] 2.4 **Quiet hours.** Hold non-urgent messages outside allowed hours in the recipient's stored time zone, and send them later or drop them by rule. Record the owner's decision on the hours for each destination country and on which messages may break through. DONE WHEN with a controlled clock a non-urgent text and push queued in the recipient's night are held until the allowed hour, a security code is sent at once, and a recipient with no stored time zone gets the documented default.
- [ ] 2.5 **Grouping.** Combine a burst of similar events for one person into one summary before sending. Keep critical messages out of summaries. DONE WHEN a fixture of many similar events inside the grouping window sends one summary that states the count and links to the full list, and a critical event in the same window is still sent alone.
- [ ] 2.6 **Stale notices.** Recheck the event just before sending, and withdraw notices already shown when the event is done, cancelled, deleted or expired. DONE WHEN a queued reminder for a task completed in the meantime is never sent, a shown push for a cancelled event is closed or replaced in the emulator or test browser profile, and the in-app list no longer presents it as needing action.

## Task 3 of 6: Text messages

START: when the app sends SMS or automated calls.

GOAL: texts reach verified numbers through approved senders without paying for fraud.

- [ ] 3.1 **Sender registration.** List each destination country with the sender type used there. Record the owner's decision on the sender registration each destination country requires, with the provider's confirmation. Refuse sends to countries outside the list. DONE WHEN every destination country in use has a dated decision and registration status, a send to a country outside the list is refused before it reaches the mock provider, and missing registration evidence stays Unverified.
- [ ] 3.2 **Reply keywords.** Check how the provider handles stop, start and help replies, and keep the app's own record in step with the provider's block list. Treat a send the provider refuses because the number opted out as opted out, not as a failure to retry. DONE WHEN a simulated stop reply marks the number opted out in the app and the settings screen shows it, the next send to that number never reaches the mock provider, a simulated opted-out rejection is recorded once without a retry, a start reply restores sending, and a help reply returns the sender's name and a contact route.
- [ ] 3.3 **Number ownership.** Send nothing except the verification code to a number that has not been confirmed by a code. When a number changes, move or cancel queued messages and stop using the old number. Mark a number unverified when the provider reports it invalid or out of service, or when a recorded check shows it has a new owner. DONE WHEN an unconfirmed number receives only the verification code, a reminder queued before a number change never goes to the old number, and a simulated permanent failure or reassigned-number result stops further sends until the number is confirmed again.
- [ ] 3.4 **Pumping fraud.** Limit code and link requests per number prefix and per destination country. Switch off automated calls where the app does not use them. Track the share of sent codes that are then used, by country. DONE WHEN a scripted run of requests across many numbers sharing one prefix is cut off at the prefix limit while a normal user elsewhere still gets a code, a call request is refused when calls are not in the message map, and a simulated fall in the share of codes used in one country alerts a test responder.
- [ ] 3.5 **Length and encoding.** Render every text template with its longest realistic values in each supported language, and count the segments with the provider's own tool or library. Record the owner's decision on the highest segment count per template. Send links only on a domain the project controls. DONE WHEN a test fails if any template can exceed its recorded segment count, a fixture with an emoji or curly quote is either converted or counted at its real size, a long name cannot cut off the code or the link, and every link in a captured text uses an approved HTTPS domain.
- [ ] 3.6 **Code format.** For one-time codes read on the web, end the text with a last line that names the site's host after `@` and the code after `#`. Name the service and the action the code confirms in the text above it. DONE WHEN a captured text for each code type has a last line that starts with `@`, the host of the page that asks for the code, one space and `#` with the code, and the wording above names the service and the action.

## Task 4 of 6: Push notifications

START: when the app sends web or mobile push.

GOAL: push reaches only the current device of the intended person and shows nothing private on a locked screen.

- [ ] 4.1 **Subscription lifecycle.** Store each subscription or token with its account, device and last-seen time. Remove it when the push service says it is gone, and replace it when the device reports a new one. DONE WHEN a mock push service answering 404 or 410, or the provider's unregistered error, removes that subscription and no later send targets it, a temporary error removes nothing, and a simulated subscription change leaves one current record for the device, not two.
- [ ] 4.2 **Sign-out and shared devices.** Detach the device's subscription from the account at sign-out, session revocation and account deletion. Check the account again at send time. DONE WHEN after user A signs out and user B signs in on the same test browser, an event for A sends no push to that browser, B's events still arrive, and a subscription whose account was deleted is never used.
- [ ] 4.3 **Lock-screen content.** Classify each push template by what its title and body reveal to someone holding a locked device. Keep codes, health, money and other people's private words out of them, or use the platform's private or hidden lock-screen setting. For web push, check that the payload is encrypted on its way through the push service. DONE WHEN every template has a recorded class, sensitive templates show only a neutral line on a locked emulator, a web push request captured at the mock push service contains no readable title or body, and a mobile push request for a sensitive template carries no private text.
- [ ] 4.4 **Opening a notice.** Handle the tap for every push type. Open the item's own screen, reuse an open window where one exists, and send a signed-out person through sign-in first. DONE WHEN a tap opens the right item and closes the notice, a tap with the app already open focuses that window and opens no second one, a tap while signed out reaches the item only after sign-in, a tap while signed in as a different account shows nothing from the first account, and a tap for a deleted item shows a clear not-found message.
- [ ] 4.5 **Replace and expire.** Set a time to live and an urgency for each push class, and give updates about the same thing a shared topic and display tag. DONE WHEN requests captured at the mock push service carry a time to live no longer than the documented life of that class, two updates about one item carry the same topic at the mock push service and show as one notice in the emulator or test browser profile, a routine class is sent at a lower urgency than a critical one, and no class relies on a library default without a recorded reason.
- [ ] 4.6 **Permission state.** Read the real browser or device permission on each visit and reconcile the stored setting with it. DONE WHEN with permission blocked in a test profile the settings screen shows push as off and explains how to allow it in the browser or device settings, the app issues no further permission request, and after permission is withdrawn from a subscribed profile the next visit marks that subscription inactive so the fallback in 2.3 applies.

## Task 5 of 6: In-app notices

START: when the app has a notification list, an unread badge or toasts.

GOAL: the in-app list is accurate and shows only what the person may still see.

- [ ] 5.1 **Read state and counts.** Keep one server-side record of what each person has read, and derive every badge from it. DONE WHEN for a fixture longer than one page the unread badge equals the number of unread entries, reading a notice in one tab updates a second tab and a second signed-in device within the documented delay, marking all as read gives zero in every open tab and device, and removed notices are not counted.
- [ ] 5.2 **Access at read time.** Check the person's current access to the underlying item whenever the list, a count, a push still in the queue or the notice's link is served. DONE WHEN after a test user is removed from a project, earlier notices about it show no title, excerpt or author in the page or the API response, they no longer add to the unread count, a queued push about it is not sent, and the link gives the same response as for any item the user cannot see.
- [ ] 5.3 **Kept after the toast.** Give every toast about an event, as opposed to the result of the person's own action, a matching entry in the notification list. DONE WHEN each event toast that closes by itself leaves a list entry with the same meaning and link, and an event that arrives while the tab is hidden or the app is closed appears in the list on return.
- [ ] 5.4 **Mentions and fan-out.** Limit how many people one action can notify, and restrict who may notify a whole group. Check each recipient's access to the item before creating their notice. DONE WHEN a member without the right cannot trigger a notify-all, mentioning a user who cannot see the item sends nothing and does not confirm that the user exists, one post that names more people than the limit is refused or capped, and a person named both alone and through a group gets one notice.

## Task 6 of 6: Delivery and recovery

START: as soon as a provider or push service handles delivery.

GOAL: know what was delivered and recover from failure without duplicates.

- [ ] 6.1 **Outcome states.** Separate queued, accepted by the provider, delivered where the channel reports it, failed, expired and suppressed, for each channel. DONE WHEN simulated provider events move the right message to the right state, a late callback cannot move a delivered message back to sent, a push accepted by the push service is shown as accepted and not as delivered, and nothing is marked as read without a read event.
- [ ] 6.2 **Provider failure.** Classify each provider response as retry, give up or remove the destination. Bound retries by count and by the life of the message, and obey the wait the provider asks for. DONE WHEN a mock provider that fails temporarily and then recovers yields exactly one message, a stated retry delay is honoured, a permanent rejection is not retried, a security code whose life has passed is never sent late, and a timeout after the provider accepted the message does not produce a second copy.
- [ ] 6.3 **Monitoring.** Track delivery rate, time from event to acceptance and to delivery, failures and cost by message class, channel and destination country, with redacted identifiers. Alert on critical classes. DONE WHEN a simulated drop in delivery of one critical class reaches a test responder while other classes stay healthy, a delayed security code can be traced from event to provider result without its contents, and the cost report separates classes and countries.
- [ ] 6.4 **Close the audit.** Update the notification audit with observed results, owners and deferred risks. DONE WHEN every later ID retains evidence or a reason, unresolved production evidence stays Unverified and no test reached a real phone or device.
