# Internationalisation and localisation checklist – reasons and sources

Find the same item number in the [Internationalisation and localisation checklist](../checklists/internationalisation.md). Language, script, market, currency and time zone are separate choices. W3C and Unicode describe the mechanisms. Agree supported combinations, wording and fallback policy with the product owner.

## 1. Define support

- **1.1 Coverage.** A language can be used across many countries and currencies. [W3C, internationalisation](https://www.w3.org/International/questions/qa-i18n) · [W3C, Accept-Language](https://www.w3.org/International/questions/qa-accept-lang-locales)
- **1.2 Sample journeys.** Translating the homepage can leave later steps unusable. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/) · [Unicode CLDR, dates](https://www.unicode.org/reports/tr35/tr35-dates.html)
- **1.3 Priorities.** Trade-offs in market support require a decision about real user needs. [W3C, internationalisation](https://www.w3.org/International/questions/qa-i18n)

## 2. Language and direction

- **2.1 Initial choice.** A traveller can use a device configured in another language. [W3C, Accept-Language](https://www.w3.org/International/questions/qa-accept-lang-locales)
- **2.2 Language tags.** A script variant can matter even with a shared language name. [W3C, language tags](https://www.w3.org/International/questions/qa-choosing-language-tags) · [W3C, language in HTML](https://www.w3.org/International/questions/qa-html-language-declarations)
- **2.3 Switching.** Losing the current view forces the user to repeat navigation they may not understand. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/)
- **2.4 Direction.** Language metadata alone does not set the visual direction. [W3C, page direction](https://www.w3.org/International/questions/qa-html-dir)
- **2.5 Mixed content.** Surrounding direction changes how neutral punctuation is displayed. [W3C, mixed-direction text](https://www.w3.org/International/articles/inline-bidi-markup/)
- **2.6 Language links and caches.** The right translation can be invisible behind a cached variant. [Google, language variants](https://developers.google.com/search/docs/specialty/international/localized-versions) · [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- **2.7 Messages sent later.** A background job has no browser to ask, so the language must come from a stored choice. [W3C, Accept-Language](https://www.w3.org/International/questions/qa-accept-lang-locales)

## 3. Translation and layout

- **3.1 Complete messages.** Word order and agreement can change with the language. [ICU, messages](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
- **3.2 Plural rules.** A singular and plural pair cannot express every language's distinctions. [Unicode CLDR, plural rules](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html) · [ICU, messages](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
- **3.3 Coverage and fallback.** Hidden states may be the only instructions people see during a failure. [Unicode CLDR, locale inheritance](https://www.unicode.org/reports/tr35/#Locale_Inheritance)
- **3.4 Expansion and shaping.** Short labels can double or triple in length when translated, and line metrics differ across scripts even at the same CSS size. [W3C, text size in translation](https://www.w3.org/International/articles/article-text-size) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **3.5 Review in context.** An isolated string can be correct but misleading on its button. [W3C, internationalisation](https://www.w3.org/International/questions/qa-i18n)
- **3.6 Images and examples.** Text inside a graphic escapes the translation files, and a symbol or example can mislead in another culture. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/)

## 4. Data entry and storage

- **4.1 Encoding.** A single incompatible connection or export setting can corrupt a complete pipeline. [W3C, multilingual forms](https://www.w3.org/International/questions/qa-forms-utf-8)
- **4.2 Names and addresses.** One mandatory naming pattern can exclude people whose legal name has a different structure. [W3C, personal names](https://www.w3.org/International/questions/qa-personal-names) · [W3C, internationalisation tips](https://www.w3.org/International/quicktips/)
- **4.3 Character limits.** A visible symbol can span several code points, and the browser's length limit counts UTF-16 code units. [Unicode UAX 29, text boundaries](https://www.unicode.org/reports/tr29/) · [WHATWG HTML, maxlength](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#attr-fe-maxlength) · [WHATWG Infra, string length](https://infra.spec.whatwg.org/#string-length)
- **4.4 Matching.** Text equivalence for search is not necessarily identity equivalence. [Unicode UAX 15, normalisation](https://www.unicode.org/reports/tr15/) · [MDN, locale-sensitive ordering](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)
- **4.5 Email support.** A frontend validator cannot establish SMTP transport capability. [RFC 6531, SMTPUTF8](https://www.rfc-editor.org/rfc/rfc6531.html)
- **4.6 Phone numbers.** Validation built on one country's area codes or lengths rejects valid numbers from elsewhere. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/) · [ITU-T, E.164 numbering plan](https://www.itu.int/rec/T-REC-E.164)
- **4.7 Composed input.** Key events also fire while an input method is composing, so a handler that acts on Enter can send half-typed text. [MDN, isComposing](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/isComposing) · [W3C, UI Events composition](https://www.w3.org/TR/uievents/#events-compositionevents)

## 5. Regional meaning and release

- **5.1 Numbers.** The same punctuation may denote grouping or a fraction. [Unicode CLDR, numbers](https://www.unicode.org/reports/tr35/tr35-numbers.html)
- **5.2 Currency.** Changing display language is independent of currency conversion. [Unicode CLDR, numbers](https://www.unicode.org/reports/tr35/tr35-numbers.html) · [PostgreSQL, numeric types](https://www.postgresql.org/docs/current/datatype-numeric.html)
- **5.3 Dates.** Converting a calendar date to midnight UTC can shift it a day. [Unicode CLDR, dates](https://www.unicode.org/reports/tr35/tr35-dates.html) · [PostgreSQL, dates and times](https://www.postgresql.org/docs/current/datatype-datetime.html)
- **5.4 Schedules.** Future offsets can change and do not identify a full region. [PostgreSQL, dates and times](https://www.postgresql.org/docs/current/datatype-datetime.html) · [Unicode CLDR, dates](https://www.unicode.org/reports/tr35/tr35-dates.html)
- **5.5 Release review.** Passing one locale is weak evidence for another script or input method. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/)
- **5.6 Weeks, calendars and clocks.** The week starts on a different day and the clock runs on a different cycle from one region to the next, even within one language. [Unicode CLDR, week data](https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data) · [Unicode CLDR, time data](https://www.unicode.org/reports/tr35/tr35-dates.html#Time_Data)
- **5.7 Units of measure.** Unit preferences vary by region and by what is being measured, and the language does not reveal them. [Unicode CLDR, unit preferences](https://www.unicode.org/reports/tr35/tr35-info.html#Unit_Preferences) · [W3C, Accept-Language](https://www.w3.org/International/questions/qa-accept-lang-locales)
