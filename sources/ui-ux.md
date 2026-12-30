# UI/UX checklist – reasons and sources

Find a number from the [UI/UX checklist](../checklists/ui-ux.md) to see why the check matters. Links give background. Entries marked “Project choice” describe this workflow. The examples and tests are ways to apply the linked guidance within its scope.

## 1. Know the project

- **1.1 Audit file.** A route list alone can miss several distinct steps shown at the same address. [GOV.UK, mapping user journeys](https://www.gov.uk/service-manual/design/map-a-users-whole-problem)
- **1.2 Main path.** Without a starting state, a returning user's saved details can hide work a new user must do. [GOV.UK, mapping user journeys](https://www.gov.uk/service-manual/design/map-a-users-whole-problem) · [GOV.UK, usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **1.3 What exists.** A fix in a shared component can remove the same barrier from many screens. [GOV.UK, spacing](https://design-system.service.gov.uk/styles/spacing/)
- **1.4 Every item below.** Project choice. Screens that look alike can behave differently in another language or on a phone.
- **1.5 Order.** Project choice. A blocked submission usually matters more than the spacing around it.

## 2. The main path

- **2.1 First screen.** People need to decide whether the service meets their needs before committing time. [GOV.UK, start using a service](https://design-system.service.gov.uk/patterns/start-using-a-service/) · [GOV.UK, usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **2.2 Every screen.** A single prominent choice helps with sequential tasks but can steer a decision that should be neutral. [GOV.UK, buttons](https://design-system.service.gov.uk/components/button/)
- **2.3 After each step.** A clear ending reduces repeat submissions when people are unsure whether the app saved their work. [GOV.UK, confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages)
- **2.4 Setup with several parts.** Optional steps can look like blockers if the list gives every task the same weight. [GOV.UK, task lists](https://design-system.service.gov.uk/patterns/complete-multiple-tasks)
- **2.5 Last step (publish, send, finish).** A disabled control may be skipped entirely in the tab order. [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/) · [W3C, validation](https://www.w3.org/WAI/tutorials/forms/validation/)
- **2.6 Unfinished work.** Shared devices make drafts a privacy concern. [W3C, multi-page forms](https://www.w3.org/WAI/tutorials/forms/multi-page/) · [OWASP, tenant isolation](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- **2.7 Facts typed before.** Re-entering details costs time and creates opportunities for conflicting answers. [WCAG 3.3.7, redundant entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) · [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages)

## 3. Sign-up and sign-in

- **3.1 Sign-up.** Each extra field is a new reason to abandon a form before seeing any value. [web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices) · [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages)
- **3.2 Password.** An unexplained rule or a typing mistake on a phone can force several attempts. [web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices) · [NIST SP 800-63B-4, §3.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html)
- **3.3 Password rules.** Users often meet forced character combinations in predictable ways. [NIST SP 800-63B-4, §3.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html)
- **3.4 Fields.** People who cannot reliably transcribe a password need a way to enter it without retyping. [WCAG 3.3.8, accessible authentication](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) · [web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices)
- **3.5 Codes by message or email.** A row of separate boxes can force memorisation if pasting fills only the first one. [WCAG 3.3.8, accessible authentication](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) · [web.dev, code forms](https://web.dev/articles/sms-otp-form) · [GOV.UK, confirm a phone number](https://design-system.service.gov.uk/patterns/confirm-a-phone-number/)
- **3.6 Wrong password.** A helpful next step can be offered without revealing whether a person has an account. [OWASP, authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- **3.7 Confirm your email.** A typo should be recoverable without granting access to the wrong mailbox. [GOV.UK, email confirmation](https://design-system.service.gov.uk/patterns/confirm-an-email-address/)
- **3.8 Wording.** Switching between “register”, “join” and “create account” can suggest three different actions. [Nielsen Norman Group, ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) · [WCAG 3.2.4 (AA), Consistent Identification](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification)
- **3.9 Expired session.** Losing a session mid-form can cause both data loss and unintended retries. [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [W3C, multi-page forms](https://www.w3.org/WAI/tutorials/forms/multi-page/)
- **3.10 One entry.** Typing the same value twice adds work for everyone and makes no sense when the browser fills the field. [web.dev, sign-in forms](https://web.dev/articles/sign-in-form-best-practices) · [web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices)

## 4. Forms

- **4.1 Labels.** Placeholders disappear as soon as someone enters an answer. [WCAG 3.3.2, labels and instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)
- **4.2 Needed and optional.** An unexplained star can be missed or read simply as punctuation. [Baymard, checkout](https://baymard.com/research-articles/current-state-of-checkout-ux) · [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [WCAG 3.3.2 (A), Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions)
- **4.3 Errors, content.** A correction should fix one mistake without forcing the person to start again. [GOV.UK, error summary](https://design-system.service.gov.uk/components/error-summary/) · [W3C, form notifications](https://www.w3.org/WAI/tutorials/forms/notifications/)
- **4.4 Errors, code.** A message visible below the fold can be missed unless the user is directed to it. [W3C, form notifications](https://www.w3.org/WAI/tutorials/forms/notifications/) · [W3C, marking wrong fields](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21) · [GOV.UK, error summary](https://design-system.service.gov.uk/components/error-summary/)
- **4.5 When to check.** A partially typed answer is often indistinguishable from an invalid one. [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/) · [Baymard, inline validation](https://baymard.com/research-articles/inline-form-validation)
- **4.6 What is accepted.** Silently discarding punctuation can turn a decimal price into a much larger amount. [W3C, validation](https://www.w3.org/WAI/tutorials/forms/validation/) · [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- **4.7 Right kind of field.** The length and familiarity of options matter more than a fixed count. [GOV.UK, choice of controls](https://design-system.service.gov.uk/components/select/) · [WCAG 2.1.1 (A), Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard)
- **4.8 Long forms.** Reviewing a long form is easier when the user can correct one answer in place. [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages) · [GOV.UK, check answers](https://design-system.service.gov.uk/patterns/check-answers)
- **4.9 Unsaved changes.** Mobile browsers can close a page without firing a leave event. A warning cannot guarantee recovery. [MDN, beforeunload](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event)
- **4.10 Keyboard and autofill.** A number spinner on a card field or a missing autofill hint turns one tap into a line of typing. [web.dev, payment and address forms](https://web.dev/articles/payment-and-address-form-best-practices)
- **4.11 Length limits.** A field that silently stops accepting characters cuts off a pasted answer without telling the person. [GOV.UK, character count](https://design-system.service.gov.uk/components/character-count/)

## 5. Buttons and answers from the app

- **5.1 Buttons.** Precise wording matters most when two adjacent actions have different consequences. [Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/) · [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/) · [GOV.UK, buttons](https://design-system.service.gov.uk/components/button/)
- **5.2 Looks.** Native controls bring expected keyboard behaviour and accessible roles. [W3C, buttons](https://www.w3.org/WAI/ARIA/apg/patterns/button/) · [W3C, links](https://www.w3.org/WAI/ARIA/apg/patterns/link/)
- **5.3 After a press.** A slow response can look like an ignored click. UI feedback complements server-side duplicate protection. [GOV.UK, buttons](https://design-system.service.gov.uk/components/button/) · [Google AIP-155, request IDs](https://google.aip.dev/155)
- **5.4 Messages.** People using a screen reader can miss changes outside the focused control. [WCAG 4.1.3, status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) · [WCAG 1.4.1, use of colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- **5.5 Removing things.** A specific confirmation or a tested undo path protects against a stray press. [Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/) · [WCAG 3.3.4 (AA), Error Prevention (Legal, Financial, Data)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data)
- **5.6 Everyday actions.** Frequent low-value prompts teach people to accept confirmations without reading. [Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/)
- **5.7 Actions that show only on hover.** A menu that closes across a small pointer gap can be impossible to use at high magnification. [WCAG 1.4.13, hover and focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)

## 6. Empty, waiting and broken

- **6.1 Every list and panel.** An account full of data rarely reveals how a new user experiences the screen. [Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states)
- **6.2 Empty at first.** An invitation to create something is frustrating when the user lacks permission. [Carbon, empty states](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states)
- **6.3 Empty after a search or filter.** No matches calls for a broader search. No records calls for a different first action. [Baymard, no results](https://baymard.com/research-articles/no-results-page)
- **6.4 Waiting.** A fabricated percentage or endless spinner cannot tell someone whether to wait. [Azure, asynchronous requests](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply) · [WCAG 4.1.3, status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- **6.5 While content loads.** A shifting target can turn a tap into the wrong action. [web.dev, page speed limits](https://web.dev/articles/defining-core-web-vitals-thresholds)
- **6.6 Something failed.** Losing the response doesn't tell the browser whether the server completed a request. [Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states)
- **6.7 Connection lost.** Unclear submission status invites duplicate work and lost input. [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [W3C, multi-page forms](https://www.w3.org/WAI/tutorials/forms/multi-page/)
- **6.8 Not found and no access.** Even an error page can disclose the existence or name of a private resource. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **6.9 Partial success.** A single success banner can hide records that still need attention. [WCAG 4.1.3, status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **6.10 Live updates after a gap.** When a browser event stream reconnects, it reports the last event ID it received to the server. How the app resends missed changes and shows that a view is out of date are project choices. [WHATWG HTML, server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)

## 7. Finding your way

- **7.1 Menu.** A fixed number of clicks says little about how easily people recognise the right destination. [Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf) · [WCAG 3.2.3 (AA), Consistent Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation)
- **7.2 Titles.** People use the tab title to distinguish tasks when switching windows. [WCAG 2.4.2, page titles](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html)
- **7.3 Back.** Returning to the top of a long list makes the user repeat the search for their place. [web.dev, back/forward cache](https://web.dev/articles/bfcache)
- **7.4 Addresses.** URLs can persist in browser history and be shared with unintended recipients. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **7.5 Search.** Forgiving a spelling mistake can help with names but can be wrong for an exact identifier. [MDN, locale-sensitive ordering](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)
- **7.6 Tables and long lists.** “Select all” can mean a page or the entire result. An explicit count prevents costly mistakes. [Carbon, data tables](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines)
- **7.7 Tables on a phone.** Two-dimensional data can need its own scrolling area while surrounding instructions still fit the page. [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **7.8 Help.** A familiar location helps people find support when they are already stuck. [WCAG 3.2.6, consistent help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help.html)
- **7.9 Search quality.** Frequent search terms with no results often point to misspellings or to wanted information that the search engine cannot find. [Nielsen Norman Group, search-log analysis](https://www.nngroup.com/articles/search-log-analysis/)

## 8. Look and reading

- **8.1 Sizes.** Shared values let a single change improve spacing across multiple views. [GOV.UK, spacing](https://design-system.service.gov.uk/styles/spacing/)
- **8.2 What stands out.** A prominent number can be misleading when its unit or time period is hard to find. [Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m) · [GOV.UK, usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **8.3 Grouping.** Proximity can attach a heading to the wrong paragraph even when the words are clear. [GOV.UK, spacing](https://design-system.service.gov.uk/styles/spacing/) · [WCAG 1.3.1 (A), Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships)
- **8.4 Colour.** A difference in hue can disappear for users with colour vision deficiencies. [WCAG 1.4.1, use of colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- **8.5 Text.** Font metrics and writing systems vary. A fixed number of characters per line cannot guarantee legibility. [WCAG 1.4.12, text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) · [Practical Typography](https://practicaltypography.com/summary-of-key-rules.html)
- **8.6 Contrast.** An input can have legible text and still be hard to locate if its only visible boundary blends into the background. [WCAG 1.4.3, text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [WCAG 1.4.11, non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- **8.7 Words.** Switching terms can make a familiar task appear to be a new one. [Nielsen Norman Group, ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- **8.8 Real content.** Samples chosen for a mock-up rarely expose overflow or missing content. [GOV.UK, layout](https://design-system.service.gov.uk/styles/layout/) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **8.9 Themes.** People set a colour preference once on the device and expect each app to honour it. [web.dev, prefers-color-scheme](https://web.dev/articles/prefers-color-scheme) · [MDN, forced colours](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)
- **8.10 Word list.** People should not have to wonder whether different words mean the same thing. [Nielsen Norman Group, ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

## 9. Keyboard, screen reader and zoom

- **9.1 Keyboard.** A forward-only walkthrough can miss traps on the way back from an error. [WCAG 2.4.3, focus order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) · [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [WCAG 2.1.1 (A), Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard) · [WCAG 2.1.2 (A), No Keyboard Trap](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap)
- **9.2 Where you are.** A focus outline offers little help if a fixed bar covers the control. [WCAG 2.4.11, focus visibility](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) · [WCAG 2.4.7 (AA), Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible)
- **9.3 Modal dialogs.** After deleting an item, its button may no longer exist to receive focus. [W3C, modal dialogs](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- **9.4 Structure.** Automated checks cannot tell whether the heading order explains the task or the skip link lands in a useful place. [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [W3C, skip links](https://www.w3.org/WAI/WCAG22/Techniques/general/G1) · [WCAG 1.3.1 (A), Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships)
- **9.5 Pictures and icons.** The same picture may communicate data, act as a link or simply decorate a page. [W3C, images](https://www.w3.org/WAI/tutorials/images/)
- **9.6 Size to press.** Closely packed controls increase accidental presses. The larger phone target is a design goal. WCAG 2.5.8 includes exceptions such as inline links. [WCAG 2.2, target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- **9.7 Dragging.** Keyboard access alone leaves out people using a touch screen who cannot sustain a drag. [WCAG 2.5.7, dragging](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) · [WCAG 2.1.1 (A), Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard)
- **9.8 Zoom and reflow.** Text resizing exposes clipped labels. A narrow viewport reveals layouts that force users to pan along every line. [WCAG 1.4.4, resize text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **9.9 Movement and sound.** A motion setting cannot confirm that a player has captions or usable controls. [WCAG 1.2.2, captions](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html) · [WCAG 2.2.2, pause or stop](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) · [W3C, optional motion guidance](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- **9.10 In-page navigation.** Replacing a focused element can strand the user at the start of the document. Moving focus on each keystroke disrupts typing. [WCAG 2.4.2, page titles](https://www.w3.org/WAI/WCAG22/Understanding/page-titled.html) · [WCAG 2.4.3, focus order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) · [WCAG 4.1.3, status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

## 10. Phones and speed

- **10.1 Phone layout.** A desktop screenshot at phone width misses the space taken by the on-screen keyboard. [MDN, on-screen keyboards](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard_API) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **10.2 Core Web Vitals.** A lab page load misses interactions and layout shifts that happen later in a visit. [web.dev, Core Web Vitals](https://web.dev/articles/vitals) · [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences)
- **10.3 Pictures.** The first image in the document may be a logo while a later photo determines loading time. [web.dev, optimising LCP](https://web.dev/articles/optimize-lcp) · [web.dev, lazy loading](https://web.dev/articles/browser-level-image-lazy-loading)
- **10.4 Fonts and scripts.** A small font can still delay the first readable text. [web.dev, fonts](https://web.dev/articles/font-best-practices) · [web.dev, script execution](https://web.dev/articles/optimize-javascript-execution)
- **10.5 Uploads.** Compressing every photo can discard detail the user needs, especially for documents. [GOV.UK, file uploads](https://design-system.service.gov.uk/components/file-upload/) · [OWASP, uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- **10.6 Rotation and input.** Some devices are mounted and some users cannot rotate them. [WCAG 1.3.4 (AA), Orientation](https://www.w3.org/WAI/WCAG22/Understanding/orientation) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

## 11. Prices, checkout and subscriptions

- **11.1 Prices.** Unexpected charges make it impossible to make an informed decision. [Your Europe, distance selling information](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm) · [Baymard, cart abandonment reasons](https://baymard.com/blog/cart-abandonment-rate) · [WCAG 3.3.4, error prevention](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)
- **11.2 Plans.** A concrete comparison lets people choose without reverse-engineering a price table. [FTC, advertising claims](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
- **11.3 Checkout, account.** Requiring an account introduces an extra decision before the purchase. [Baymard, checkout](https://baymard.com/research-articles/current-state-of-checkout-ux) · [Baymard, checkout fields](https://baymard.com/research-articles/checkout-flow-average-form-fields)
- **11.4 Checkout, fields.** Shipping, tax and payment requirements vary. A universal field count can exclude legitimate customers. [Baymard, checkout fields](https://baymard.com/research-articles/checkout-flow-average-form-fields)
- **11.5 Payment declined or pending.** An interrupted connection can hide a successful payment. Repeating it blindly risks a second charge. [Stripe, payment lifecycle](https://docs.stripe.com/payments/payment-intents) · [Stripe, idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- **11.6 Subscriptions.** A renewal commitment needs to be visible at the moment of agreement. [FTC, free trials and renewals](https://consumer.ftc.gov/articles/getting-and-out-free-trials-auto-renewals-and-negative-option-subscriptions)
- **11.7 Cancelling.** An exit screen alone leaves the subscriber unsure whether another payment will be taken. [FTC, free trials and renewals](https://consumer.ftc.gov/articles/getting-and-out-free-trials-auto-renewals-and-negative-option-subscriptions)
- **11.8 After paying.** Receipts give users a durable record if the confirmation screen disappears. [GOV.UK, confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages)
- **11.9 Live prices and payments.** A production payment or price change can affect real customers. [Stripe, testing](https://docs.stripe.com/testing)

## 12. Trust, privacy and messages

- **12.1 Permissions.** Users can judge whether to grant access when they know which action needs it. [web.dev, asking permission](https://web.dev/articles/push-notifications-permissions-ux)
- **12.2 Notifications and emails.** A single switch for every message can suppress information needed to regain access. [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en)
- **12.3 Personal facts.** Unexplained fields make it hard to judge the consequences of sharing a detail. [Baymard, checkout](https://baymard.com/research-articles/current-state-of-checkout-ux) · [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages)
- **12.4 Fair choices.** Making refusal harder can turn apparent consent into an accident. [FTC, dark patterns report (2022)](https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers) · [FTC, subscription dark patterns (2021)](https://www.ftc.gov/news-events/news/press-releases/2021/10/ftc-ramp-enforcement-against-illegal-dark-patterns-trick-or-trap-consumers-subscriptions)
- **12.5 Proof.** An outdated customer count can mislead even if it was once accurate. [FTC, advertising claims](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
- **12.6 AI content.** Someone relying on a generated answer needs to know how to challenge a mistake. [European Commission, AI Act Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) · [Nielsen Norman Group, disclosing AI](https://www.nngroup.com/articles/disclose-ai-paced/)
- **12.7 Contact.** People may need support precisely because they cannot sign in. [GOV.UK, contact a department or service team](https://design-system.service.gov.uk/patterns/contact-a-department-or-service-team/) · [Stripe, website checklist](https://docs.stripe.com/get-started/checklist/website)
- **12.8 Changing a choice.** A one-time prompt can leave a person unable to correct an accidental choice. [EDPB, lawful processing and consent](https://www.edpb.europa.eu/sme/be-compliant/process-personal-data-lawfully_en) · [EDPB, individual rights in the EU](https://www.edpb.europa.eu/sme/be-compliant/respect-individuals-rights_en)

## 13. Arabic and other languages

- **13.1 Language menu.** A user who cannot read the selected language still needs to find their own. [W3C, choosing a language](https://www.w3.org/International/questions/qa-navigation-select) · [W3C, language in HTML](https://www.w3.org/International/questions/qa-html-language-declarations)
- **13.2 Texts.** A complete translation file can still leave a hard-coded validation error or a misleading date. [ICU, messages](https://unicode-org.github.io/icu/userguide/format_parse/messages/) · [Unicode CLDR, numbers](https://www.unicode.org/reports/tr35/tr35-numbers.html) · [Unicode CLDR, dates](https://www.unicode.org/reports/tr35/tr35-dates.html)
- **13.3 Long words.** A compact label in one language can become a phrase in another. [W3C, internationalisation tips](https://www.w3.org/International/quicktips/) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **13.4 Direction.** Setting the language alone does not establish the page's base direction. [W3C, page direction](https://www.w3.org/International/questions/qa-html-dir)
- **13.5 Icons.** A navigation arrow describes movement through a sequence. A clock still turns the same way. [Material Design, right to left](https://m1.material.io/usability/bidirectionality.html)
- **13.6 Mixed text.** Adjacent text can change the visual position of neutral punctuation and numbers. [W3C, mixed-direction text](https://www.w3.org/International/articles/inline-bidi-markup/)
- **13.7 Arabic reading.** A Latin font's line metrics may leave too little space above and below Arabic letters. [W3C, Arabic layout](https://www.w3.org/TR/alreq/)
- **13.8 Digits.** An identifier made of digits can lose meaning if treated as a quantity. [W3C, Arabic layout](https://www.w3.org/TR/alreq/) · [Unicode CLDR, numbers](https://www.unicode.org/reports/tr35/tr35-numbers.html)
- **13.9 Arabic wording.** A literal translation may be grammatically correct but unfamiliar in context. [Unicode CLDR, plural rules](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html) · [W3C, internationalising HTML](https://www.w3.org/International/techniques/authoring-html)

## 14. Last check

- **14.1 Main path, fresh start.** Saved preferences and old sessions can hide first-run problems. [GOV.UK, usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **14.2 Keyboard, screen reader, zoom.** A screenshot cannot show what a screen reader announced or where focus went. [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) · [WCAG 1.4.4, resize text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) · [WCAG 1.4.10, reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- **14.3 Speed.** Changing the device or network can hide a regression. [web.dev, lab and field data](https://web.dev/articles/lab-and-field-data-differences)
- **14.4 Counting.** Missing events can look like abandonment when users actually finished. [GOV.UK, completion rate](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate)
- **14.5 Real people.** Watching someone try the task without hints can uncover problems that a familiar reviewer learned to avoid. [GOV.UK, usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **14.6 What is left.** Project choice. A reviewer should be able to distinguish an outstanding barrier from a test that was never run.

## Where the sources disagree

[Baymard](https://baymard.com/research-articles/inline-form-validation) favours checking a field when a person leaves it. [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/) favours checking on submission. Item 4.5 keeps the project's approach and avoids interrupting a first attempt.

## Limits

These checks cover websites and web apps. They sample accessibility barriers and cannot establish full WCAG conformance. Treat typography, step counts and phone sizes as design choices. Confirm subscription and privacy obligations for the markets you serve.
