# UI/UX checklist: reasons and sources

The reason and the source of each item in [the UI/UX checklist](../checklists/ui-ux.md). The numbers match. Sources were opened in December 2026.

## 1. Know the project

This task changes no code. It stops Claude Code from applying rules the project doesn't need. Start: always, and before any code.

- **1.1 Audit file:** Write docs/ux-audit.md: what the app does, who uses it, on which devices and in which languages, and every screen with its address or route. Done when each screen in the code is in the list or named as left out. (no source, a judgement call)
- **1.2 Main path:** Name the one path that matters most, from first visit to the result the user came for. Count its screens, fields and presses. Done when the owner can read it in ten lines. (no source, a judgement call)
- **1.3 What exists:** List the shared parts already there: buttons, fields, messages, colours, sizes, text files. Use these first and build no second version. Done when each later pull request reuses or extends a part from this list. ([Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m); no source, a judgement call)
- **1.4 Every item below:** Mark it Applies, Already done, or Doesn't apply, with the screen and a reason of a few words. Done when no item is without a mark. (no source, a judgement call)
- **1.5 Order:** Put the items that apply in order: first what blocks the main path, then what slows it, then looks. Done when the owner has read the audit and said which tasks to start. (no source, a judgement call)

## 2. The main path

People leave where a screen ends without saying what comes next. Start: always.

- **2.1 First screen:** Say in one sentence what the user gets, with one main button that names the first step. Done when a person who has never seen the app can say what it does and what to press. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf); [Indie Hackers post](https://www.indiehackers.com/post/audited-a-food-business-website-builder-the-one-above-fold-gap-that-costs-conversions-b37dfe1b4f))
- **2.2 Every screen:** One main button per screen. The others look quieter. Done when no screen has two buttons in the main style. ([Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m); [Laws of UX](https://lawsofux.com/index.md))
- **2.3 After each step:** Say what was done and show the next step as a button. Done when no success message ends without a way on. ([GOV.UK, confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages))
- **2.4 Setup with several parts:** Show one list of the parts, each with Done or To do worked out from the data. Say what is needed and what is optional. Done when tests cover an empty, a half-done and a finished account. ([GOV.UK, task lists](https://design-system.service.gov.uk/patterns/complete-multiple-tasks); [Laws of UX](https://lawsofux.com/index.md))
- **2.5 Last step (publish, send, finish):** Don't grey it out without a reason. Pressed too early, it names what is missing and links to it. Done when a test presses it with something missing. ([Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/))
- **2.6 Unfinished work:** A user who closes the tab finds the work again on the first screen after sign-in. Done when it works after signing out and in. ([Laws of UX](https://lawsofux.com/index.md); no source, a judgement call)
- **2.7 Facts typed before:** Never ask twice for the same thing on one path. Fill it in, or offer it. Done when no field repeats one from an earlier step, apart from security checks. ([W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/); [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages))

## 3. Sign-up and sign-in

Each extra field and each unstated rule here costs users before they have seen anything. Start: only if people have accounts.

- **3.1 Sign-up:** Ask only for what the account needs now. Let people see what the app does before asking, where that is possible. Done when each field has a reason in the pull request. ([web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices); [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages); [Product Hunt discussion](https://www.producthunt.com/p/general/how-much-should-your-landing-page-explain-before-asking-users-to-sign-up))
- **3.2 Password:** One password field with a button that shows it. Rules are visible before typing and built from the real rules in the code. Done when no refusal names a rule that wasn't on the screen. ([web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices); [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/); [NIST, passwords](https://pages.nist.gov/800-63-4/sp800-63b/authenticators))
- **3.3 Password rules:** Don't change them. If they demand a mix of symbols or regular changes, tell the owner that NIST advises length and a check against leaked passwords instead. Done when it is a line for the owner, not a change. ([NIST, passwords](https://pages.nist.gov/800-63-4/sp800-63b/authenticators))
- **3.4 Fields:** Set type, inputmode and autocomplete (email, new-password, current-password, one-time-code). Pasting and password managers work. Done when a password manager fills both forms. ([web.dev, sign-up forms](https://web.dev/articles/sign-up-form-best-practices); [W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/))
- **3.5 Codes by message or email:** Say where the code was sent and how long it lasts. Pasting works, also with spaces. Sending again shows its wait, and there is always another way. Done when tests cover a pasted, a wrong and an expired code. ([web.dev, code forms](https://web.dev/articles/sms-otp-form); [GOV.UK, confirm a phone number](https://design-system.service.gov.uk/patterns/confirm-a-phone-number); [Hacker News, code fields](https://news.ycombinator.com/item?id=40063331))
- **3.6 Wrong password:** Keep the email typed, link to reset, and don't say whether the account exists. Done when both cases give the same message. (no source, a judgement call)
- **3.7 Confirm your email:** Show the address, a way to correct it, and a way to send again. Done when a mistyped address can be fixed without a new account. (no source, a judgement call)
- **3.8 Wording:** One name for one thing: the same words for sign-up and sign-in in titles, links and buttons. Done when a search of the texts finds one wording per language. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf))

## 4. Forms

Forms are where most apps lose people, and most of the fixes are small. Start: only if the app has forms.

- **4.1 Labels:** Every field has a label that stays visible. No label or needed hint sits only inside the empty field. Done when a click on each label moves to its field. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/))
- **4.2 Needed and optional:** Mark both, in words. Done when no star stands without an explanation. ([Baymard, checkout](https://baymard.com/blog/current-state-of-checkout-UX); [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **4.3 Errors, content:** Say what is wrong and how to fix it, next to the field, in the user's words. Keep everything they typed. Done when no message reads only "invalid". ([GOV.UK, error summary](https://design-system.service.gov.uk/components/error-summary/); [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/))
- **4.4 Errors, code:** Tie each message to its field with aria-invalid and aria-describedby. After sending, move to the first wrong field. Done when it works with the keyboard alone. ([W3C, marking wrong fields](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21); [GOV.UK, error summary](https://design-system.service.gov.uk/components/error-summary/))
- **4.5 When to check:** Check on send, then clear each message once its field is right. If the project already checks field by field, wait until the user leaves the field. Done when no error shows while someone is still typing a first answer. ([Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/); [Baymard, inline validation](https://baymard.com/blog/inline-form-validation))
- **4.6 What is accepted:** Accept spaces, dashes and a missing https://. Clean them up in the code. Done when tests cover the common ways to type a phone, a web address and a price. ([Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/); no source, a judgement call)
- **4.7 Right kind of field:** Few choices are shown openly, long lists can be searched, dates can be typed. Done when no menu hides fewer than four choices, and no list of over fifteen lacks a search. (no source, a judgement call)
- **4.8 Long forms:** Group under headings, or one subject per page, with Back that keeps the answers. Before something final, show the answers with a Change link each. Done when Change returns to the summary, not to the start. ([GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages); [GOV.UK, check answers](https://design-system.service.gov.uk/patterns/check-answers))
- **4.9 Unsaved changes:** Warn before leaving. Save shows that it is working, then that it is saved. Done when closing the tab and pressing a link both warn. (no source, a judgement call)

## 5. Buttons and answers from the app

An app that stays silent gets pressed twice. Start: always.

- **5.1 Buttons:** Name the outcome: "Save address", not "OK" or "Submit". Done when no button reads Submit, OK or Click here where something clearer fits. ([Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/); [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/))
- **5.2 Looks:** Links look like links, and buttons like buttons. A real link opens in a new tab with the usual keys. Done when no plain box or text acts as a button in the code. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf); [Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj))
- **5.3 After a press:** Something changes at once. A press that sends stops a second press until it has an answer. Done when two quick presses create one record. ([J. M. Duke on Nielsen's time limits](https://www.jmduke.com/posts/response-times.md); [Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj))
- **5.4 Messages:** Success and error messages have a word or icon as well as a colour, are read out by screen readers, and stay long enough to read. Done when errors never vanish by themselves. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); no source, a judgement call)
- **5.5 Removing things:** Offer undo. Where it can't be undone, ask first, say what will be lost, and name both outcomes on the buttons. Done when one press never destroys anything for good. ([Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/))
- **5.6 Everyday actions:** Don't ask "Are you sure?" about things that are easy to undo. Done when each question left has a reason in the pull request. ([Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/))
- **5.7 Actions that show only on hover:** Give them a place that works by touch and by keyboard too. Done when every action can be reached on a phone. ([Inclusive Components, toggletips](https://inclusive-components.design/tooltips-toggletips/))

## 6. Empty, waiting and broken

These states are easy to miss, because the maker's own account is full and fast. Start: always.

- **6.1 Every list and panel:** It has four states: waiting, empty, error, filled. Done when the pull request shows a picture of each. ([Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states))
- **6.2 Empty at first:** Say what will be here and give the button that adds the first one. Done when a brand-new account shows no blank panel. ([Carbon, empty states](https://carbondesignsystem.com/patterns/empty-states-pattern/); [Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states))
- **6.3 Empty after a search or filter:** Say that nothing matched, keep what was typed, and offer to clear the filter. Done when it reads differently from empty at first. ([Baymard, no results](https://baymard.com/blog/no-results-page); [Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states))
- **6.4 Waiting:** Show a sign of work after about one second. Over ten seconds, show how far it is, and let people leave and come back. Done when checked with a slowed connection. ([J. M. Duke on Nielsen's time limits](https://www.jmduke.com/posts/response-times.md); [Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states))
- **6.5 While content loads:** Hold its place in the right size. Done when nothing jumps when it arrives. ([Carbon, data tables](https://carbondesignsystem.com/components/data-table/usage/); [web.dev, page speed limits](https://web.dev/articles/defining-core-web-vitals-thresholds))
- **6.6 Something failed:** Plain words, what to do now, and "Try again". One broken part doesn't take down the page. Done when checked with the server call blocked. No technical text shows. ([Australian agriculture department, loading and errors](https://design-system.agriculture.gov.au/patterns/loading-error-empty-states))
- **6.7 Connection lost:** Say so and keep what was typed. Done when sending a form offline loses nothing. (no source, a judgement call)
- **6.8 Not found and no access:** Say what happened in the user's language, with links to the main places. Done when both keep the menu and offer a next step. (no source, a judgement call)

## 7. Finding your way

People scan and pick the first thing that looks right. Start: always.

- **7.1 Menu:** The same menu in the same place on every screen, with the current place marked, in words the users use. Done when every main screen is at most two presses from the first one. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf); [Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj))
- **7.2 Titles:** Each screen has its own title in the browser tab and one main heading that fits it. Done when no two screens share a title. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **7.3 Back:** The browser's Back button returns to the last screen as it was, with filters and position kept. Done when checked from a list to an item and back. ([GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages))
- **7.4 Addresses:** Items, tabs and filters that people would share have their own web address. Done when a copied address opens the same view. (no source, a judgement call)
- **7.5 Search:** Forgive case, accents and small typing mistakes. Show how many were found. Done when the word stays in the search box on the results. (no source, a judgement call)
- **7.6 Tables and long lists:** Sort from the column heading with the direction shown. Pages or "Show more" for long lists. Actions for many rows appear once rows are picked. Done when tried with 0, 1 and 1,000 rows. ([Carbon, data tables](https://carbondesignsystem.com/components/data-table/usage/))
- **7.7 Tables on a phone:** The main facts show without sideways scrolling of the whole page. Done when checked at 360 px. ([Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj); no source, a judgement call)
- **7.8 Help:** Contact or help sits in the same place on every screen that has it. Done when its place is the same in every layout. ([W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/))

## 8. Look and reading

Good looks here come from a few fixed sizes and colours, used the same way everywhere. Start: always.

- **8.1 Sizes:** One short scale for space, text, corners and shadows, kept in one place. Done when no new one-off values in the changed screens. ([Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m))
- **8.2 What stands out:** One thing per screen is strongest. Use weight and colour as well as size, and make labels quieter than the facts. Done when the main fact can be named after a five-second look. ([Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m))
- **8.3 Grouping:** Things that belong together are closer to each other than to the rest. Done when a heading is nearer to its own text than to the text above. ([Laws of UX](https://lawsofux.com/index.md); [Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m))
- **8.4 Colour:** One main colour for actions. Red, green and yellow keep their meaning. Colour is never the only sign. Done when the screens still make sense in grey. ([Refactoring UI, a review](https://dev.to/updivision/book-review-refactoring-ui-by-adam-wathan-steve-schoger-2f7m); [W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **8.5 Text:** Body text 16 px or more, line height about 1.5, lines of 45 to 75 letters. Done when checked on the longest page. ([Practical Typography](https://practicaltypography.com/summary-of-key-rules.html))
- **8.6 Contrast:** Text at least 4.5:1, large text and the edges of fields and buttons at least 3:1, in every theme. Done when measured numbers are in the pull request. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); [WCAG 2.2, non-text contrast](https://w3.org/WAI/WCAG22/Understanding/non-text-contrast))
- **8.7 Words:** Short sentences, everyday words, the same word for the same thing. The point comes first. Done when what is left still says what to do. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf))
- **8.8 Real content:** Try very long names, missing pictures, large numbers and no data. Done when nothing overlaps or is cut off without a way to read it. (no source, a judgement call)

## 9. Keyboard, screen reader and zoom

This is also what makes an app work well in sunlight, with one hand, or on an old phone. Start: always.

- **9.1 Keyboard:** Everything works with Tab, Enter, Space and Escape, in the order it is read. Done when the main path is done without a mouse. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); [Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj))
- **9.2 Where you are:** The focused thing is always clearly marked and never hidden under a fixed bar. Done when no outline is removed without a replacement. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); [W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/))
- **9.3 Dialogs:** Focus moves in, stays in, and returns to the button that opened it. Escape closes. Done when tested by keyboard. ([Nielsen Norman Group, confirmation dialogs](https://www.nngroup.com/articles/confirmation-dialog/); no source, a judgement call)
- **9.4 Structure:** Real headings in order, real buttons, links and lists, a skip link, and the page language set. Done when an automatic accessibility check shows no serious errors. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **9.5 Pictures and icons:** Pictures with meaning have a short description, decoration has an empty one. Buttons with only an icon have a name. Done when a screen reader names every control. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **9.6 Size to press:** 44 x 44 px for main controls on phones. Nothing under 24 x 24 px unless it has space around it. Done when measured at 360 px. ([WCAG 2.2, target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html); no source, a judgement call)
- **9.7 Dragging:** Whatever is done by dragging can also be done by pressing. Done when sorting and sliders work with single presses. ([W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/))
- **9.8 Zoom:** At 200% zoom and at 320 px wide nothing is lost and the page doesn't scroll sideways. Zoom isn't blocked. Done when checked on the main path. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/))
- **9.9 Movement and sound:** Movement respects the "reduce motion" setting. Anything that moves by itself can be paused. Sound never starts by itself. Videos have captions. Done when checked with the setting on. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); no source, a judgement call)

## 10. Phones and speed

The limits here are the ones Google publishes for a good visit. Start: always.

- **10.1 Phone layout:** Design from 360 px up. Main action within reach, and nothing covered by the keyboard. Done when the pull request has pictures of each main screen at 360 px. ([Lonti on DEV](https://dev.to/lonti-davidb/5-common-uiux-mistakes-in-business-apps-and-how-to-avoid-them-3ggj); no source, a judgement call)
- **10.2 Speed limits:** Main content in 2.5 seconds or less (LCP), answers to a press in 200 ms or less (INP), layout shift 0.1 or less (CLS). Done when before and after numbers, on a phone profile, are in the pull request. ([web.dev, page speed limits](https://web.dev/articles/defining-core-web-vitals-thresholds))
- **10.3 Pictures:** Width and height set, right size for the screen, modern format. The first loads at once, the rest when near. Done when no picture is sent at more than twice its shown size. (no source, a judgement call)
- **10.4 Fonts and scripts:** Text shows while fonts load. Remove scripts no screen uses. Done when the total size before and after is in the pull request. (no source, a judgement call)
- **10.5 Uploads:** Several at once, with progress and the limits said beforehand. Shrink large photos in the browser. Done when a normal phone photo uploads. (no source, a judgement call)

## 11. Prices, checkout and subscriptions

Surprise costs and hard cancelling lose trust that no design wins back. Subscription rules differ by country, so a lawyer's view is the owner's to get. Start: only if the app takes money.

- **11.1 Prices:** Show the full price, currency, tax and how often it is charged before the pay step. Done when the last screen shows no cost for the first time. ([US Federal Trade Commission, subscriptions](https://www.ftc.gov/node/77803); no source, a judgement call)
- **11.2 Plans:** Say who each is for and what differs. Don't hide the cheapest. Done when a plan can be picked without reading the help pages. (no source, a judgement call)
- **11.3 Checkout, account:** Allow buying without an account where the product permits. Offer the account afterwards. Done when a guest can finish. ([Baymard, checkout](https://baymard.com/blog/current-state-of-checkout-UX); [Baymard, checkout fields](https://baymard.com/research-articles/checkout-flow-average-form-fields))
- **11.4 Checkout, fields:** Cut what isn't needed. Baymard finds 8 fields enough for most shops. One name field. Billing address is the same as delivery unless changed. Done when the number of fields before and after is in the pull request. ([Baymard, checkout fields](https://baymard.com/research-articles/checkout-flow-average-form-fields))
- **11.5 Checkout, payment failed:** Say what happened, keep everything but the card details, and offer another way. Done when tested with the payment provider's test cards. (no source, a judgement call)
- **11.6 Subscriptions:** Cost, renewal and how to cancel stand beside the button. No box is ticked in advance. Done when agreeing to renewal is a clear choice of its own. ([US Federal Trade Commission, subscriptions](https://www.ftc.gov/node/77803))
- **11.7 Cancelling:** At least as easy as signing up, in the app, with the end date shown. Done when it takes no more steps than joining. ([US Federal Trade Commission, subscriptions](https://www.ftc.gov/node/77803))
- **11.8 After paying:** Show what was bought, the amount, what happens next, and send a receipt. Done when closing the page loses nothing. ([GOV.UK, confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages))
- **11.9 Live prices and payments:** Change no price, plan or live payment setting. Test only in the provider's test mode. Done when the pull request says how it was tested. (no source, a judgement call)

## 12. Trust, privacy and messages

Asking at the right moment gets more yeses than asking early. Start: always.

- **12.1 Permissions:** Ask for notifications, location, camera or contacts only when the user does something that needs it, with the reason. Refusing leaves the rest working. Done when nothing is asked on arrival. ([web.dev, asking permission](https://web.dev/articles/push-notifications-permissions-ux))
- **12.2 Notifications and emails:** Each kind can be turned off, from a place that is easy to find. Done when turning one off works at once. ([web.dev, asking permission](https://web.dev/articles/push-notifications-permissions-ux))
- **12.3 Personal facts:** Say beside the field why you ask and who will see it. Done when phone, birthday and address fields each have a reason, or are gone. ([Baymard, checkout](https://baymard.com/blog/current-state-of-checkout-UX); [GOV.UK, question pages](https://design-system.service.gov.uk/patterns/question-pages))
- **12.4 Fair choices:** No false countdowns, no guilt in the refuse button, no hidden refusal. Done when yes and no are equally easy to find. ([US Federal Trade Commission, subscriptions](https://www.ftc.gov/node/77803); no source, a judgement call)
- **12.5 Proof:** Numbers, reviews and logos are real, or gone. Done when the owner has confirmed each one. (no source, a judgement call)
- **12.6 AI content:** Only if there is any: say so where it is shown, and let people correct or report it. Done when no AI text passes for a person's. ([Nielsen Norman Group, disclosing AI](https://www.nngroup.com/articles/disclose-ai-paced/))
- **12.7 Contact:** A real way to reach a person, terms and privacy, all reachable without signing in. Done when the links work signed out. (no source, a judgement call)

## 13. Arabic and other languages

Skip this whole task for an app in one left-to-right language. Items 13.4 to 13.9 are only for Arabic, Urdu, Persian and Hebrew. Start: only if the app has more than one language, or one written right to left.

- **13.1 Language menu:** On every page, sign-in included, with each language in its own name. Changing it keeps the page. Done when someone who can't read the current language can change it. (no source, a judgement call)
- **13.2 Texts:** No fixed text in the code. Plurals, dates, numbers and money go through the language tools of the framework. Done when a search finds no fixed text on the changed screens. (no source, a judgement call)
- **13.3 Long words:** Allow for longer text: no fixed widths on buttons and tabs. Done when the longest language fits at 360 px. (no source, a judgement call)
- **13.4 Direction:** dir="rtl" on the page, and start/end in place of left/right in the styles. Done when a search finds no left or right without a reason. ([Ahmed Ghazy on DEV](https://dev.to/aghazy94/mistakes-in-arabic-rtl-web-apps-and-how-to-avoid-them-47ef); [W3C, Arabic layout](https://www.w3.org/TR/alreq/))
- **13.5 Icons:** Arrows, back and send flip. Clocks, search, play and logos don't. Done when the list is in the pull request. ([Material Design, right to left](https://m1.material.io/usability/bidirectionality.html); [Mikdam Qandil, a designer in Amman](https://mikdam.com/rtl-design-mistakes/))
- **13.6 Mixed text:** Names, phones, emails, addresses and numbers inside a sentence go in `<bdi>`. Email, password and phone fields run left to right. Done when "+" and brackets stay in place. ([Ahmed Ghazy on DEV](https://dev.to/aghazy94/mistakes-in-arabic-rtl-web-apps-and-how-to-avoid-them-47ef); [Hirfia Templates on DEV](https://dev.to/hirfia/rtl-is-not-translation-mistakes-we-keep-seeing-in-arabic-templates-2ji4))
- **13.7 Arabic reading:** A font made for Arabic, body 17 px or more, line height about 1.7 to 1.8, no letter spacing, no italics. Done when set once per language, not screen by screen. ([W3C, Arabic layout](https://www.w3.org/TR/alreq/); [Mikdam Qandil, a designer in Amman](https://mikdam.com/rtl-design-mistakes/))
- **13.8 Digits:** Accept both ٠-٩ and 0-9. Show one kind everywhere, chosen by the owner. Done when "٠١٢٣" and "0123" save the same. ([W3C, Arabic layout](https://www.w3.org/TR/alreq/); no source, a judgement call)
- **13.9 Arabic wording:** Written, not translated word for word. List the texts of the main path for a native reader. Done when the owner has confirmed them before the merge. ([Hirfia Templates on DEV](https://dev.to/hirfia/rtl-is-not-translation-mistakes-we-keep-seeing-in-arabic-templates-2ji4))

## 14. Last check

Watching three real people try the main path will teach more than any item here. Start: always, after the others.

- **14.1 Main path, fresh account:** Walk it at 360 px and 1280 px, in every theme and the main languages. Done when the pull request lists each place where you had to stop and think. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf))
- **14.2 Keyboard, screen reader, zoom:** Repeat it with the keyboard only, with a screen reader, and at 200% zoom. Done when the pull request says which of these you could not run. ([W3C, easy checks](https://www.w3.org/WAI/test-evaluate/easy-checks/); [W3C, new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/))
- **14.3 Speed:** Measure the main screens again. Done when before and after stand side by side. ([web.dev, page speed limits](https://web.dev/articles/defining-core-web-vitals-thresholds))
- **14.4 Counting:** If the project already counts visits or steps, count each step of the main path with it. Add no new tracking without the owner's word. Done when the owner can see at which step people stop. (no source, a judgement call)
- **14.5 Real people:** Write a one-page script for three people to try the main path, with no hints. Done when the owner has it. Don't contact anyone. ([Don't Make Me Think](https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf))
- **14.6 What is left:** Update docs/ux-audit.md: done, skipped with the reason, and still open, worst first. Done when nothing is dropped silently. (no source, a judgement call)

## Where the sources disagree

[Baymard](https://baymard.com/blog/inline-form-validation) wants each field checked as the person leaves it. [Form Design Patterns](https://www.smashingmagazine.com/2018/10/form-design-patterns-excerpt-a-registration-form/) wants checks only when the form is sent. The checklist checks on send, unless the project already checks field by field.

## Limits

- Written for websites and web apps. A phone app from an app store also needs Apple's and Google's own design guides.
- Items marked "no source, a judgement call" rest on no study or guideline.
- Books were read only in part: a chapter, a sample, a summary or the book's own site.
- The subscription items follow a 2021 statement by the US Federal Trade Commission. Rules differ by country, and this is not legal advice.
