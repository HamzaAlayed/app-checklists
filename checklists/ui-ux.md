# UI/UX checklist

Follow the main path through a website or web app. Use the checks that fit the people, devices and languages it serves.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test environment, test accounts and made-up data. Keep personal details and secrets out of screenshots, logs and reports. Ask before adding a package, font, service or tracking.
6. Leave prices, password policy, legal text, stored user data and visibility rules to the owner. Don't send real messages or make live purchases.
7. Add regression tests where the project supports them. For visual changes capture the relevant states at 360 and 1280 CSS px in each theme and main language. Run keyboard and screen reader checks separately.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 14: Know the project

START: always, before making changes.

GOAL: identify the main journey and the barriers that matter most to users.

- [ ] 1.1 **Audit file.** Write `docs/ux-audit.md`. Describe the app, users, devices and languages. List the screens by route or view, including signed-out and restricted states. DONE WHEN the audit lists tested screens, documents exclusions and ranks the biggest barriers.
- [ ] 1.2 **Main path.** Trace the most important journey from first visit to the result the user came for. Count screens, required fields and actions. DONE WHEN the audit names a starting state, a repeatable sequence and an observable result.
- [ ] 1.3 **What exists.** Find shared buttons, fields, messages, design tokens and translation files. DONE WHEN the audit points to the components and files to reuse or extend.
- [ ] 1.4 **Every item below.** Apply the four statuses to every item from task 2 onwards. DONE WHEN each number has a status and evidence or a reason, including any device, language or assistive technology you couldn't test.
- [ ] 1.5 **Order.** Rank barriers to completing the main path first, then delays and visual polish. DONE WHEN each priority links to an item and a proposed task for the owner to choose.

## Task 2 of 14: The main path

START: always.

GOAL: a new user can tell what to do and how to recognise success.

- [ ] 2.1 **First screen.** Explain what the user can achieve and name the first step in their words. DONE WHEN a first-time reviewer can describe the result and point to the starting action without a hint.
- [ ] 2.2 **Every screen.** Make the main action clear where a screen has one. Give equally valid choices equal weight. DONE WHEN a reviewer can pick the next step and, where consent is requested, find both choices.
- [ ] 2.3 **After each step.** Confirm the result and show the next useful action, or make it clear the task is finished. DONE WHEN the final screen tells the user whether anything remains to do.
- [ ] 2.4 **Setup with several parts.** Show one list of the parts, each with Done or To do worked out from the data. Say what is needed and what is optional. DONE WHEN the progress list matches saved data for empty, partial and finished test accounts and optional steps never block completion.
- [ ] 2.5 **Last step (publish, send, finish).** Explain any prerequisite beside the action and link to what is missing. DONE WHEN a keyboard user can find the reason, correct the omission and finish without losing earlier answers.
- [ ] 2.6 **Unfinished work.** Where drafts are supported, offer to resume the signed-in user's saved work. Respect the app's retention rules. DONE WHEN signing back in restores the right draft and switching accounts never reveals it.
- [ ] 2.7 **Facts typed before.** Reuse answers within the same journey unless re-entry is essential, protects security or the earlier value is stale. DONE WHEN a repeat field offers the previous answer or has a documented exception.

## Task 3 of 14: Sign-up and sign-in

START: only if people have accounts.

GOAL: a new user gets in on a phone, first time, without meeting a hidden rule.

- [ ] 3.1 **Sign-up.** Ask only for what the account needs now. Let people see what the app does before asking, where that is possible. DONE WHEN the audit identifies the immediate need for each field and a new test user can finish using only required answers.
- [ ] 3.2 **Password.** Show password rules before typing and provide an accessible show or hide button. DONE WHEN the rules agree with the server and toggling visibility keeps both the value and keyboard focus usable.
- [ ] 3.3 **Password rules.** Compare the current policy with NIST guidance on length, common or compromised passwords, composition and periodic changes. DONE WHEN differences are listed for the owner and the policy is unchanged.
- [ ] 3.4 **Fields.** Set the correct input type, keyboard and autocomplete purpose, including `username`, `new-password`, `current-password` and `one-time-code` where relevant. DONE WHEN the audit lists each field's `type`, `inputmode` and `autocomplete` values, a phone shows the matching keyboard for email and code fields, and pasting and a password manager both work on the applicable forms.
- [ ] 3.5 **Codes by message or email.** Explain where the code goes without disclosing account details. Show expiry, resend timing and recovery options. DONE WHEN a complete code can be pasted in one action, and wrong, expired and resent codes give clear next steps.
- [ ] 3.6 **Wrong password.** Keep the email typed, link to reset, and don't say whether the account exists. DONE WHEN an unknown address and a known address with a wrong password give the same public message.
- [ ] 3.7 **Confirm your email.** On the pending sign-up screen, let the user correct the address and resend verification. DONE WHEN a corrected address must be verified and the old link can no longer confirm it.
- [ ] 3.8 **Wording.** Use consistent, distinct terms for sign-up and sign-in in titles, links and buttons. DONE WHEN each action has one consistent label per language and the links lead to the intended forms.
- [ ] 3.9 **Expired session.** Explain expiry, restrict private content and preserve permitted work through reauthentication. DONE WHEN after simulated expiry, the right user resumes safely, another account sees no draft and a pending action is never submitted twice.
- [ ] 3.10 **One entry.** Ask for the email address and the new password once each. Remove “confirm email” and “confirm password” fields and rely on the show button and the confirmation message instead. DONE WHEN sign-up and password change each have one email field and one password field, and a mistyped address can still be corrected from the pending screen in 3.7.

## Task 4 of 14: Forms

START: only if the app has forms.

GOAL: every field is easy to understand, fill in and correct.

- [ ] 4.1 **Labels.** Keep a visible label associated with each field. Group related options under a shared question. DONE WHEN selecting a label activates its control and a screen reader announces the field and group names.
- [ ] 4.2 **Needed and optional.** Explain which answers are required and expose that state to assistive technology. DONE WHEN a user can identify required fields by sight and with a screen reader before submitting.
- [ ] 4.3 **Errors, content.** Describe the problem and a correction beside the field. Keep safe answers and explain any sensitive fields that need re-entry. DONE WHEN one bad answer leaves unrelated, non-sensitive answers intact and the message explains how to proceed.
- [ ] 4.4 **Errors, code.** Associate each error with its field, for example with `aria-invalid` and `aria-describedby`. Focus the first invalid field or a linked error summary. DONE WHEN after two errors a keyboard and screen reader user can find, hear and correct both, then submit successfully.
- [ ] 4.5 **When to check.** Check on submission, or on leaving a field if the app already does that. Clear corrected errors. DONE WHEN no error interrupts an initial answer and a corrected field loses its invalid state.
- [ ] 4.6 **What is accepted.** Accept familiar formatting where unambiguous. Validate the resulting value on the server. DONE WHEN common local phone, price and web address formats keep their meaning and ambiguous inputs prompt a correction.
- [ ] 4.7 **Right kind of field.** Use controls suited to the choices. Offer search for unwieldy lists and a keyboard path through date entry. DONE WHEN a user can find and change the last option in a list and enter a valid date by touch and keyboard where applicable.
- [ ] 4.8 **Long forms.** Group related questions. Keep safe answers on Back. Before a final commitment, show a summary with a way to edit each answer. DONE WHEN changing one answer returns to an updated summary with the other answers intact.
- [ ] 4.9 **Unsaved changes.** Show saving, saved and failed states. Protect unsaved edits on in-app navigation. Use a browser warning only while needed and where supported. DONE WHEN cancelling navigation keeps edits, failed saves stay recoverable and a successful save clears the warning.
- [ ] 4.10 **Keyboard and autofill.** Beyond sign-in, give every name, address, phone, email and payment field the matching `type`, `inputmode` and `autocomplete` value. Use a text field with a numeric keyboard for numbers that are not quantities, such as card numbers and codes. DONE WHEN a test browser profile with made-up saved contact and card details fills a test form in one action, and a phone shows the matching keyboard for each field.
- [ ] 4.11 **Length limits.** Where a field has a length limit, state the limit before typing and show how much room is left. Let people paste or type past the limit and then shorten the text, and reject over-long input on the server with a message. DONE WHEN pasting text longer than the limit keeps all of it, shows by how much it is over, and submitting it returns an error beside the field with the text intact.

## Task 5 of 14: Buttons and answers from the app

START: always.

GOAL: people know what a press will do, that it worked, and how to undo it.

- [ ] 5.1 **Buttons.** Use specific labels such as “Save address” and “Delete draft”. DONE WHEN each action on the main path describes its result when read with its immediate context.
- [ ] 5.2 **Looks.** Use links for navigation and buttons for actions. DONE WHEN each navigation control on the main path is a link with a real address that can be opened in a new tab, and each action control works with both Enter and Space.
- [ ] 5.3 **After a press.** Show progress immediately and prevent duplicate submission while a request is pending. DONE WHEN two quick presses create one record and a failed request leaves a safe way to try again.
- [ ] 5.4 **Messages.** Show success and error messages in words. Announce status changes without moving focus unnecessarily. DONE WHEN a screen reader announces each result once, colour isn't needed and errors remain available until resolved or dismissed.
- [ ] 5.5 **Removing things.** Offer undo. Where it can't be undone, ask first, say what will be lost, and name both outcomes on the buttons. DONE WHEN undo restores a removable item, or cancelling the confirmation leaves an irreversible action unexecuted.
- [ ] 5.6 **Everyday actions.** Don't ask "Are you sure?" about things that are easy to undo. DONE WHEN each remaining confirmation protects a named consequence and a reversible low-risk change can be undone.
- [ ] 5.7 **Actions that show only on hover.** Make hover actions available by touch and keyboard. Keep extra content usable while the pointer moves to it. DONE WHEN users can reveal, use and dismiss the content without a mouse and without losing their place.

## Task 6 of 14: Empty, waiting and broken

START: always.

GOAL: no screen is ever blank, stuck or a dead end.

- [ ] 6.1 **Every list and panel.** Check waiting, empty, error and filled states for each dynamic list or panel. DONE WHEN a fixture or screenshot shows each reachable state and the action available there.
- [ ] 6.2 **Empty at first.** Explain what belongs here. Offer a first action the current user may take. DONE WHEN an editor can add the first item and a read-only user sees why the list is empty.
- [ ] 6.3 **Empty after a search or filter.** Say that nothing matched, keep what was typed, and offer to clear the filter. DONE WHEN clearing the filter restores the previous list and a no-match message differs from a first-use message.
- [ ] 6.4 **Waiting.** Acknowledge delays and show measurable progress when available. For long jobs explain how to check back. DONE WHEN a slowed response shows a waiting state that ends on success or failure and a returning user can find any background job.
- [ ] 6.5 **While content loads.** Reserve space for delayed content. DONE WHEN on a slow connection the arriving content leaves nearby controls in place.
- [ ] 6.6 **Something failed.** Explain a failure and offer a safe next step. Retry only when repeating the action is safe. DONE WHEN a simulated failure leaves unrelated controls usable, hides technical details and causes no duplicate action on recovery.
- [ ] 6.7 **Connection lost.** Explain a lost connection and retain safe unsent answers in the current form. DONE WHEN an offline submission shows no false success and reconnecting lets the user finish once.
- [ ] 6.8 **Not found and no access.** Offer a localised way back for missing pages and denied access. Follow the app's disclosure rules. DONE WHEN both states offer a permitted next step without revealing private records.
- [ ] 6.9 **Partial success.** For multi-item actions distinguish successes, failures and unknown outcomes. DONE WHEN a mixed result shows the affected items and a safe retry leaves completed items alone.
- [ ] 6.10 **Live updates after a gap.** Where a screen updates itself, show that it may be out of date while its connection is down, then fetch the missed changes on reconnect. DONE WHEN a change made during a simulated disconnection appears once after reconnecting without a manual reload, and while disconnected the view says it is not live and when it last updated.

## Task 7 of 14: Finding your way

START: always.

GOAL: people know where they are and find what they want.

- [ ] 7.1 **Menu.** Keep navigation consistent and mark the current location visually and programmatically. DONE WHEN a user can find each main destination and tell where they are on desktop and phone.
- [ ] 7.2 **Titles.** Give each view a descriptive browser title and main heading. DONE WHEN the tab and heading identify the current task after navigation, including views that change without a reload.
- [ ] 7.3 **Back.** Restore permitted list state on Back. Recheck access after sign-out or a role change. DONE WHEN opening an item and going back restores the same filters, position and selected row for an authorised user, while signing out hides private data.
- [ ] 7.4 **Addresses.** Give shareable views stable URLs. Exclude secrets and sensitive filters. DONE WHEN a copied link restores the view for an authorised user and still enforces access for other users.
- [ ] 7.5 **Search.** Keep the search term visible and explain the results. Handle case, accents and spelling as the language and data allow. DONE WHEN tests cover an exact match, a supported variation and no matches.
- [ ] 7.6 **Tables and long lists.** Label table headers, expose sort direction, and offer paging or “Show more” for long lists. Make the scope of bulk actions explicit. DONE WHEN keyboard tests with zero, one and many rows confirm order, selection and the affected count across pages.
- [ ] 7.7 **Tables on a phone.** Keep page content within the viewport. Where a table needs horizontal scrolling, confine it to the table and keep headers usable. DONE WHEN at 320 CSS px users can reach the last column and its controls without scrolling the whole page sideways.
- [ ] 7.8 **Help.** Keep repeated help options in a predictable order across pages. DONE WHEN contact or help appears in the same relative position in each comparable layout.
- [ ] 7.9 **Search quality.** Ask the owner for a redacted sample of recent search terms with result counts. Review the most frequent terms and the most frequent terms with no results. DONE WHEN each reviewed term has a recorded outcome, and each frequent failed term returns a relevant result in the test copy or has an owner decision. If searches are not logged, mark this Unverified and propose a logging plan for approval.

## Task 8 of 14: Look and reading

START: always.

GOAL: a calm screen where the eye lands on the right thing first.

- [ ] 8.1 **Sizes.** One short scale for space, text, corners and shadows, kept in one place. DONE WHEN changed screens use existing values or document the reason for an exception.
- [ ] 8.2 **What stands out.** Emphasise the main fact or action while keeping supporting labels readable. DONE WHEN a reviewer can identify the main fact and its label without a hint.
- [ ] 8.3 **Grouping.** Things that belong together are closer to each other than to the rest. DONE WHEN a reader can associate each heading with its content at narrow and wide widths, including when reading without layout.
- [ ] 8.4 **Colour.** Use colours consistently and pair each meaningful colour with text, shape or an icon. DONE WHEN removing colour still leaves selections, errors, warnings and links identifiable.
- [ ] 8.5 **Text.** Start with readable body text and spacing suited to the script. Allow users to enlarge text and override spacing. DONE WHEN at 200% text size and separately with WCAG 1.4.12 spacing overrides, the longest page keeps its content and controls.
- [ ] 8.6 **Contrast.** Measure ordinary text at 4.5:1 or better and large text (at least 18 pt or 14 pt bold) at 3:1. Essential visual cues for controls, states and graphics need 3:1 against adjacent colours. DONE WHEN the recorded ratios meet those thresholds in every theme and applicable state, including errors and focus, or a documented WCAG exception applies.
- [ ] 8.7 **Words.** Use familiar words and put the point first. DONE WHEN each instruction on the main path names the action or decision, and repeated actions use the same term.
- [ ] 8.8 **Real content.** Try very long names, missing pictures, large numbers and no data. DONE WHEN nothing overlaps or is cut off without a way to read it.
- [ ] 8.9 **Themes.** Where the app has light and dark themes, follow the device setting on first visit and keep any manual choice the user makes. Check the main path in the browser's forced colours mode as well. DONE WHEN switching the device between light and dark changes a fresh session to match, a manual choice survives a reload, and with forced colours on every control, focus indicator and state on the main path is still visible.
- [ ] 8.10 **Word list.** Keep one list of the names the product uses for its objects, roles and states, with the alternatives to avoid. Compare interface text, help pages and messages with it. DONE WHEN a search of interface strings, help content and message templates finds no avoided alternative, or each remaining use has a recorded reason.

## Task 9 of 14: Keyboard, screen reader and zoom

START: always.

GOAL: people can finish the main path with a keyboard, a screen reader or enlarged text.

- [ ] 9.1 **Keyboard.** Use the keyboard alone. Tab forward and back, use arrow keys within grouped controls and activate or dismiss each widget with its expected keys. DONE WHEN the main path and error recovery work in a logical order without traps.
- [ ] 9.2 **Where you are.** Make keyboard focus visible. Check sticky headers, footers and consent banners. DONE WHEN tabbing both ways at normal and enlarged sizes keeps the focused control and indicator in view.
- [ ] 9.3 **Modal dialogs.** Give the dialog an accessible name. Move focus inside, keep Tab and Shift+Tab inside and support Escape and a close control. DONE WHEN both tab directions stay within the open dialog, both dismissal methods work and focus returns to the opener or a logical successor.
- [ ] 9.4 **Structure.** Use headings, landmarks, lists and native controls. Set the page language and provide a way past repeated navigation. DONE WHEN a screen reader identifies the language and sections, the skip link reaches main content and any automated findings are reviewed.
- [ ] 9.5 **Pictures and icons.** Describe informative images in context and hide purely decorative images from assistive technology. Name icon buttons by action. DONE WHEN a screen reader conveys the essential information and distinguishes repeated actions such as “Edit address” and “Edit phone”.
- [ ] 9.6 **Size to press.** Check pointer targets against 24 × 24 CSS px. For the spacing exception, centre a 24 CSS px diameter circle on each undersized target. It must miss other targets and other such circles. Aim for 44 × 44 on primary phone controls. DONE WHEN measurements or a named WCAG exception cover each small target.
- [ ] 9.7 **Dragging.** Provide a single-pointer alternative to dragging unless dragging is essential. DONE WHEN a user can move an item or change a slider value by tapping without dragging, and can complete the action by keyboard.
- [ ] 9.8 **Zoom and reflow.** Allow zoom. Test text resizing to 200% and, separately, reflow at 320 CSS px wide (1280 CSS px at 400% zoom). DONE WHEN both runs preserve content and actions. Only elements that need two dimensions, such as a map, scroll sideways within their own area.
- [ ] 9.9 **Movement and sound.** Respect reduced motion. Let users pause moving content, keep audio off until requested and caption spoken video. DONE WHEN with reduced motion on, unnecessary movement stops, pause works by keyboard and captions convey speech and relevant sounds.
- [ ] 9.10 **In-page navigation.** When a new view replaces the current one without a reload, update the title and move focus to a useful starting point. Preserve focus for small updates. DONE WHEN a screen reader identifies the new view, Tab continues in it and filtering a list keeps focus in the filter.

## Task 10 of 14: Phones and speed

START: always.

GOAL: the app feels quick on an ordinary phone and connection.

- [ ] 10.1 **Phone layout.** Test main actions and form fields on a phone, including the on-screen keyboard. DONE WHEN at 360 CSS px the user can edit the last field, see any error and reach the action without closing the form.
- [ ] 10.2 **Core Web Vitals.** For real visits, check the 75th percentile separately on mobile and desktop. Aim for Largest Contentful Paint (LCP) ≤ 2.5 s, Interaction to Next Paint (INP) ≤ 200 ms and Cumulative Layout Shift (CLS) ≤ 0.1. DONE WHEN each metric has a source, time window and passing result. Keep lab results separate and mark missing field evidence Unverified.
- [ ] 10.3 **Pictures.** Reserve image space, supply suitable sizes for the display density and load the main image promptly. Defer offscreen images. DONE WHEN phone and desktop network traces show the selected files and the main image starts without waiting for a scroll.
- [ ] 10.4 **Fonts and scripts.** Keep text visible while fonts load and defer scripts the current screen can do without. DONE WHEN text remains readable with the font blocked and the report compares transfer sizes before and after.
- [ ] 10.5 **Uploads.** Show upload limits up front and give progress, cancellation and a way to retry. Preserve required image quality. DONE WHEN a supported file uploads, an oversized file explains the limit, cancelling stops the transfer and a retry recovers after interruption.
- [ ] 10.6 **Rotation and input.** Try the main path in both orientations, including when a hardware keyboard or zoom changes the available space. DONE WHEN required controls stay reachable and changing orientation preserves the current step unless a documented exception applies.

## Task 11 of 14: Prices, checkout and subscriptions

START: only if the app takes money.

GOAL: people know what they pay, for what, and how to stop.

- [ ] 11.1 **Prices.** Show the total, currency, applicable tax, fees and billing frequency before commitment. Flag estimates until the final amount is known. DONE WHEN the last review total matches the test charge.
- [ ] 11.2 **Plans.** Say who each is for and what differs. Don't hide the cheapest. DONE WHEN a reviewer can find the least costly eligible plan and compare its limits and renewal cost with the next option.
- [ ] 11.3 **Checkout, account.** Allow buying without an account where the product permits. Offer the account afterwards. DONE WHEN a guest can finish a test order and retrieve confirmation without registering.
- [ ] 11.4 **Checkout, fields.** Remove unnecessary fields. Reuse the delivery address for billing when appropriate and make it easy to change. DONE WHEN a test order works with both matching and separate addresses and the remaining fields have a stated purpose.
- [ ] 11.5 **Payment declined or pending.** Distinguish a decline from an unknown outcome. Preserve safe order details, keep card data with the provider and check payment status before offering a retry. DONE WHEN simulated declines and lost responses leave at most one successful payment and a clear next step.
- [ ] 11.6 **Subscriptions.** Cost, renewal and how to cancel stand beside the button. No box is ticked in advance. DONE WHEN the price, billing interval, renewal rule and cancellation route are readable beside the button without opening another screen, no renewal or add-on box is selected on load, and agreeing to renewal is a clear choice of its own.
- [ ] 11.7 **Cancelling.** Make cancellation easy to find in the app. Explain the effective date and what happens to access. DONE WHEN a test subscriber can cancel, see confirmation and verify the renewal status on return.
- [ ] 11.8 **After paying.** Show the items, amount and next steps. Make a receipt available. DONE WHEN closing and reopening the test checkout preserves the correct order and the receipt is available through the promised channel.
- [ ] 11.9 **Live prices and payments.** Change no price, plan or live payment setting. Use a local simulation or the provider's test mode. DONE WHEN the evidence identifies the simulator or test environment and shows no live payment action.

## Task 12 of 14: Trust, privacy and messages

START: always.

GOAL: nobody is surprised by what the app does, shows or sends.

- [ ] 12.1 **Permissions.** Request permissions only when needed and explain why. DONE WHEN first arrival triggers no prompt and denying a request leaves unrelated features working.
- [ ] 12.2 **Notifications and emails.** Let people turn off optional messages by category. Explain necessary account or security messages separately. DONE WHEN opting out stops the selected category in a test inbox while required account recovery still works.
- [ ] 12.3 **Personal facts.** Say beside the field why you ask and who will see it. DONE WHEN each applicable field explains its purpose and audience, and unnecessary fields are flagged for review.
- [ ] 12.4 **Fair choices.** No false countdowns, no guilt in the refuse button, no hidden refusal. DONE WHEN a reviewer can accept or decline with comparable effort, each choice takes effect as described, the refuse label is neutral, and every countdown or scarcity claim still matches a real deadline or quantity after a reload.
- [ ] 12.5 **Proof.** Ask the owner to verify numbers, reviews and logos. DONE WHEN each published claim has evidence or the owner has resolved it. Flag pending decisions.
- [ ] 12.6 **AI content.** Where AI generates content, identify it at the point of use and offer a correction or reporting path. DONE WHEN a reviewer can recognise a generated result and reach the reporting or editing control.
- [ ] 12.7 **Contact.** Make support, terms and privacy information accessible before sign-in. DONE WHEN a signed-out visitor can reach the published policies and a working contact option.
- [ ] 12.8 **Changing a choice.** Provide a discoverable return path for optional permissions and product preferences. DONE WHEN changing a saved choice affects the next eligible action and reopening the screen shows the current value.

## Task 13 of 14: Arabic and other languages

START: only if the app has more than one language, or one written right to left.

GOAL: users can read and complete the same tasks in each supported language. Apply 13.1 and 13.3 to multilingual apps, 13.2 to every app this task covers, 13.4–13.6 to relevant writing directions and 13.7–13.9 to Arabic where supported.

- [ ] 13.1 **Language menu.** List languages in their own names, including on sign-in pages. DONE WHEN switching language preserves the current view and safe form answers, and the page language changes with the text.
- [ ] 13.2 **Texts.** Use the project's translation and locale tools for labels, errors, plurals, dates, numbers and money. DONE WHEN representative counts, dates and prices display correctly in each language with no missing keys.
- [ ] 13.3 **Long words.** Allow labels, buttons and tabs to grow or wrap. DONE WHEN long translations at 360 CSS px remain readable and actionable without overlap.
- [ ] 13.4 **Direction.** Set `lang` and `dir` for the active language, including `dir="rtl"` for right-to-left pages. Use logical start and end where layout follows reading order. DONE WHEN the header, forms and navigation align correctly in each supported direction.
- [ ] 13.5 **Icons.** Mirror navigation icons that follow reading order. Keep logos and icons with physical meanings intact. DONE WHEN Back and Next match the actual direction of navigation and a reviewer checks the exceptions.
- [ ] 13.6 **Mixed text.** Isolate inserted names with `<bdi>` or an equivalent. Use `dir="auto"` for unknown text direction and explicit direction for known formats. DONE WHEN a supported right-to-left sentence mixed with a Latin name, a phone number and brackets keeps punctuation and the plus sign in place.
- [ ] 13.7 **Arabic reading.** Choose a font with Arabic shaping and allow room for diacritics. Avoid spacing that breaks joins. DONE WHEN joined letters, vowel marks and multiline labels render without clipping at normal and enlarged sizes.
- [ ] 13.8 **Digits.** Support Arabic-Indic and Latin digits in numeric fields where the format allows. Preserve leading zeros in identifiers and leave passwords untouched. DONE WHEN “٠١٢٣” and “0123” produce the same intended identifier, including the zero.
- [ ] 13.9 **Arabic wording.** List the main path's Arabic wording for a fluent reviewer, including errors and plurals. DONE WHEN the reviewer confirms the wording in context and any corrections are retested. Leave pending review Unverified.

## Task 14 of 14: Last check

START: always, after the others.

GOAL: the main path works for a new user, and what is left is written down.

- [ ] 14.1 **Main path, fresh start.** Walk the main path as a new visitor or with a fresh test account at 360 and 1280 CSS px in each theme and main language. DONE WHEN each combination reaches the result defined in 1.2 and has a recorded outcome.
- [ ] 14.2 **Keyboard, screen reader, zoom.** Repeat the main path by keyboard, with a screen reader, with enlarged text and at narrow width. DONE WHEN each run reaches the result from 1.2. Record the browser, assistive technology and results. Leave missing runs Unverified.
- [ ] 14.3 **Speed.** Measure the main screens again using the same conditions. DONE WHEN comparable before and after results are shown by screen, with lab and field results in separate groups and regressions identified.
- [ ] 14.4 **Counting.** Use existing approved analytics, if available, to review the main path. Ask before adding tracking. DONE WHEN the report names the steps already measured and any gaps, without exposing individual visits.
- [ ] 14.5 **Real people.** Prepare a short usability test for the owner to run without hints. Never contact participants yourself. DONE WHEN the script gives a starting state, a goal in the user's words, a success condition and space to record where people get stuck.
- [ ] 14.6 **What is left.** Update `docs/ux-audit.md` with the four statuses, evidence and next steps. DONE WHEN every item from task 2 onwards is accounted for, with unresolved barriers first.
