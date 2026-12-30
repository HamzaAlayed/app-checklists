# Internationalisation and localisation checklist

Use for apps serving different languages, scripts, regions or time zones. Even a single-language app may receive names and data in other scripts.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Use invented examples and approved translation tools. Never submit customer text to a translation service during an audit. Flag legal wording, market scope and changes to stored data for the owner.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 5: Define support

START: when the app shows or accepts text, and again before adding a language, market or regional format.

GOAL: list the combinations people can actually use.

- [ ] 1.1 **Coverage.** Prepare a locale audit covering devices, languages, scripts, regions, writing directions, formats, time zones and channels. DONE WHEN every promised combination is assigned a fixture or marked unverified.
- [ ] 1.2 **Sample journeys.** Create a fixture set with differing scripts, text lengths, digits and calendar boundaries from supported markets. DONE WHEN it covers registration, recovery, a main task and applicable emails, documents and transactions.
- [ ] 1.3 **Priorities.** Assess each later item and rank data loss, exclusion and mistaken amounts first. DONE WHEN the owner sees a status and evidence for every item and a proposed order.

## Task 2 of 5: Language and direction

START: where locale or writing direction can vary.

GOAL: keep the selected language meaningful throughout a visit.

- [ ] 2.1 **Initial choice.** Treat the browser language as a hint and let the person override it. Avoid inferring currency or location solely from language. DONE WHEN an unsupported language gets a documented fallback and an explicit choice survives the next visit as promised.
- [ ] 2.2 **Language tags.** Use appropriate BCP 47 tags for pages and passages, including script or region when needed. DONE WHEN language metadata follows route changes and a screen reader selects the intended pronunciation where supported.
- [ ] 2.3 **Switching.** Label language options in their own language and keep the equivalent route and permitted form state. DONE WHEN switching during a task preserves safe answers, current record and permissions.
- [ ] 2.4 **Direction.** Set base direction independently of language. Use logical alignment for layout that follows text. DONE WHEN right-to-left and left-to-right fixtures place reading order, controls, arrows and focus correctly.
- [ ] 2.5 **Mixed content.** Isolate inserted names, IDs, phone numbers, prices and punctuation. Use automatic direction where unknown. DONE WHEN mixed examples remain legible on screen, when copied and in exported documents.
- [ ] 2.6 **Language links and caches.** For public variants use stable URLs and consistent language links. Keep locale variants separate in caches. DONE WHEN a direct link and warm cache both show the intended language and public alternates point to the proper equivalents.
- [ ] 2.7 **Messages sent later.** Render emails, texts, push messages, exports and generated documents in the recipient's stored language, formats and time zone. Do not use the locale of the request, worker or person that triggered them. DONE WHEN an action by a user in one locale produces a message for a recipient with another stored locale in the recipient's language, formats and time zone, and a recipient with no stored choice gets the documented fallback.

## Task 3 of 5: Translation and layout

START: where user-facing text is localised.

GOAL: let translators express the entire thought without breaking the interface.

- [ ] 3.1 **Complete messages.** Use complete translatable messages with named variables and context instead of joining fragments. DONE WHEN a fixture reorders variables without losing grammar, punctuation or meaning.
- [ ] 3.2 **Plural rules.** Apply locale-specific cardinal and ordinal forms where the message needs them. DONE WHEN examples cover each relevant category including zero and fractions where applicable.
- [ ] 3.3 **Coverage and fallback.** Check labels, validation errors, screen reader text, notification templates and offline pages for untranslated keys. DONE WHEN missing entries use a deliberate fallback and release checks identify incomplete required translations.
- [ ] 3.4 **Expansion and shaping.** Test longer translations, joined scripts, combining marks and missing fonts on narrow and enlarged layouts. DONE WHEN labels wrap, glyphs render, marks stay visible and every action remains reachable.
- [ ] 3.5 **Review in context.** Prepare screenshots and sample flows with the relevant terminology and plural forms for a fluent reviewer. DONE WHEN the reviewer checks meaning in context and corrections are retested. Leave missing human review Unverified.
- [ ] 3.6 **Images and examples.** List images, icons, videos and sample content that carry text or culture-specific symbols, gestures, colours or examples. Replace text baked into images with real text or supply a localised version. DONE WHEN the sample journeys in each supported locale show no untranslated text inside an image and a fluent reviewer has checked the listed items. Leave missing human review Unverified.

## Task 4 of 5: Data entry and storage

START: when accepting names, messages or identifiers.

GOAL: preserve a person's input from entry through storage and export.

- [ ] 4.1 **Encoding.** Verify UTF-8 or an equivalent lossless path across forms, services, storage and exports. DONE WHEN an accented name, Arabic text, an emoji sequence and mixed punctuation round-trip without corruption.
- [ ] 4.2 **Names and addresses.** Allow real local naming and address patterns. Ask only for fields necessary for the service. DONE WHEN fixtures cover single names, multiple family names, non-Latin text and supported regions without a universal postal code format.
- [ ] 4.3 **Character limits.** Specify whether each limit counts bytes, UTF-16 code units, code points or perceived characters. The browser's `maxlength` counts UTF-16 code units. Avoid splitting visible clusters. DONE WHEN near-limit accents, joined emoji and non-Latin input survive editing and truncation, and the server and client accept and reject the same values.
- [ ] 4.4 **Matching.** Describe comparison, normalisation and collation separately from display. Preserve original spelling where needed. DONE WHEN equivalent forms, case and accents sort and match as intended without merging distinct accounts.
- [ ] 4.5 **Email support.** State which internationalised addresses the full delivery path supports. DONE WHEN a local mail fixture accepts supported forms and unsupported ones receive a clear explanation before account creation.
- [ ] 4.6 **Phone numbers.** Accept numbers from every supported country with the country calling code chosen or typed. Keep the number as text with its country, and avoid fixed lengths or a single national pattern. DONE WHEN fixtures from at least two supported countries with different lengths, a pasted number with spaces and a leading plus, and a number typed in national form with a leading zero each save with the right country, display as expected and receive a simulated message.
- [ ] 4.7 **Composed input.** Test fields that react to keys, such as send on Enter, live search, input masks and counters, with an input method that composes text or with simulated composition events. DONE WHEN the Enter that confirms a candidate does not submit or send, no handler changes the text during composition and a composed Japanese, Chinese or Korean fixture saves intact.

## Task 5 of 5: Regional meaning and release

START: where numbers, dates, prices or schedules are shown.

GOAL: display local formats without changing underlying values.

- [ ] 5.1 **Numbers.** Parse supported separators and digit sets explicitly. Keep account codes and phone numbers as identifiers. DONE WHEN local decimal and grouping examples yield intended values, ambiguous inputs prompt clarification and leading zeros survive.
- [ ] 5.2 **Currency.** Use the actual transaction currency, precision and approved rounding. Make ambiguous symbols clear. DONE WHEN the same order in two locales preserves amount and currency across review, receipt and export.
- [ ] 5.3 **Dates.** Distinguish birthdays and other date-only values from instants. Show unambiguous local formats. DONE WHEN a date-only value stays on its intended date across time zones and comparable instants display correctly.
- [ ] 5.4 **Schedules.** Preserve the intended local time and zone for recurring events. Define gap and repeated-hour behaviour. DONE WHEN a fixture spanning clock changes and a recipient in another zone both match the stated schedule.
- [ ] 5.5 **Release review.** Repeat representative journeys for each supported combination and record the rendering and input outcomes. DONE WHEN the audit links to evidence, unresolved language issues and the reviewer for each market.
- [ ] 5.6 **Weeks, calendars and clocks.** Take the first day of the week, weekend days, 12 or 24 hour clock and calendar system from the user's region data or stated preference. Do not derive them from the language alone or hard-code them. DONE WHEN date pickers, weekly views and times in two supported regions with different conventions show the expected first day and clock, and the stored values are identical.
- [ ] 5.7 **Units of measure.** Store each quantity in one defined unit. Convert for display by the user's region or stated preference and label the unit every time. Record the owner's decision on the measurement systems and paper sizes each market gets. DONE WHEN the same stored quantity displays correctly in a metric and a non-metric fixture, an edit in either saves without drift and generated documents use the chosen paper size.
