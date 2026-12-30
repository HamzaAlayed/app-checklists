# UI/UX checklist for any project: 14 tasks for Claude Code

A general checklist for websites and web apps. It knows nothing about this project, so look first and skip what doesn't fit.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, and say why in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. If an item is already done, tick it and say where. If the code shows that an item would make things worse, leave it and say why.
6. Use what is installed. Ask before adding a package, a font, a service or any tracking.
7. Don't change prices, password rules, legal texts, stored data or what is public. Put those as questions to the owner.
8. "DONE WHEN" is the test. Write an automatic test where the project has tests. Otherwise show pictures of the changed screens at 360 px and 1280 px, in each theme and in each main language.
9. If you can't check something, say so. Don't tick it.

## Task 1 of 14: Know the project

START: always, and before any code.
GOAL: a short audit the owner can read, so work goes only where it helps.

- [ ] 1.1 **Audit file.** Write docs/ux-audit.md: what the app does, who uses it, on which devices and in which languages, and every screen with its address or route. DONE WHEN each screen in the code is in the list or named as left out.
- [ ] 1.2 **Main path.** Name the one path that matters most, from first visit to the result the user came for. Count its screens, fields and presses. DONE WHEN the owner can read it in ten lines.
- [ ] 1.3 **What exists.** List the shared parts already there: buttons, fields, messages, colours, sizes, text files. Use these first and build no second version. DONE WHEN each later pull request reuses or extends a part from this list.
- [ ] 1.4 **Every item below.** Mark it Applies, Already done, or Doesn't apply, with the screen and a reason of a few words. DONE WHEN no item is without a mark.
- [ ] 1.5 **Order.** Put the items that apply in order: first what blocks the main path, then what slows it, then looks. DONE WHEN the owner has read the audit and said which tasks to start.

## Task 2 of 14: The main path

START: always.
GOAL: a new user always sees the next step and reaches the result without help.

- [ ] 2.1 **First screen.** Say in one sentence what the user gets, with one main button that names the first step. DONE WHEN a person who has never seen the app can say what it does and what to press.
- [ ] 2.2 **Every screen.** One main button per screen. The others look quieter. DONE WHEN no screen has two buttons in the main style.
- [ ] 2.3 **After each step.** Say what was done and show the next step as a button. DONE WHEN no success message ends without a way on.
- [ ] 2.4 **Setup with several parts.** Show one list of the parts, each with Done or To do worked out from the data. Say what is needed and what is optional. DONE WHEN tests cover an empty, a half-done and a finished account.
- [ ] 2.5 **Last step (publish, send, finish).** Don't grey it out without a reason. Pressed too early, it names what is missing and links to it. DONE WHEN a test presses it with something missing.
- [ ] 2.6 **Unfinished work.** A user who closes the tab finds the work again on the first screen after sign-in. DONE WHEN it works after signing out and in.
- [ ] 2.7 **Facts typed before.** Never ask twice for the same thing on one path. Fill it in, or offer it. DONE WHEN no field repeats one from an earlier step, apart from security checks.

## Task 3 of 14: Sign-up and sign-in

START: only if people have accounts.
GOAL: a new user gets in on a phone, first time, without meeting a hidden rule.

- [ ] 3.1 **Sign-up.** Ask only for what the account needs now. Let people see what the app does before asking, where that is possible. DONE WHEN each field has a reason in the pull request.
- [ ] 3.2 **Password.** One password field with a button that shows it. Rules are visible before typing and built from the real rules in the code. DONE WHEN no refusal names a rule that wasn't on the screen.
- [ ] 3.3 **Password rules.** Don't change them. If they demand a mix of symbols or regular changes, tell the owner that NIST advises length and a check against leaked passwords instead. DONE WHEN it is a line for the owner, not a change.
- [ ] 3.4 **Fields.** Set type, inputmode and autocomplete (email, new-password, current-password, one-time-code). Pasting and password managers work. DONE WHEN a password manager fills both forms.
- [ ] 3.5 **Codes by message or email.** Say where the code was sent and how long it lasts. Pasting works, also with spaces. Sending again shows its wait, and there is always another way. DONE WHEN tests cover a pasted, a wrong and an expired code.
- [ ] 3.6 **Wrong password.** Keep the email typed, link to reset, and don't say whether the account exists. DONE WHEN both cases give the same message.
- [ ] 3.7 **Confirm your email.** Show the address, a way to correct it, and a way to send again. DONE WHEN a mistyped address can be fixed without a new account.
- [ ] 3.8 **Wording.** One name for one thing: the same words for sign-up and sign-in in titles, links and buttons. DONE WHEN a search of the texts finds one wording per language.

## Task 4 of 14: Forms

START: only if the app has forms.
GOAL: every field is easy to understand, fill in and correct.

- [ ] 4.1 **Labels.** Every field has a label that stays visible. No label or needed hint sits only inside the empty field. DONE WHEN a click on each label moves to its field.
- [ ] 4.2 **Needed and optional.** Mark both, in words. DONE WHEN no star stands without an explanation.
- [ ] 4.3 **Errors, content.** Say what is wrong and how to fix it, next to the field, in the user's words. Keep everything they typed. DONE WHEN no message reads only "invalid".
- [ ] 4.4 **Errors, code.** Tie each message to its field with aria-invalid and aria-describedby. After sending, move to the first wrong field. DONE WHEN it works with the keyboard alone.
- [ ] 4.5 **When to check.** Check on send, then clear each message once its field is right. If the project already checks field by field, wait until the user leaves the field. DONE WHEN no error shows while someone is still typing a first answer.
- [ ] 4.6 **What is accepted.** Accept spaces, dashes and a missing https://. Clean them up in the code. DONE WHEN tests cover the common ways to type a phone, a web address and a price.
- [ ] 4.7 **Right kind of field.** Few choices are shown openly, long lists can be searched, dates can be typed. DONE WHEN no menu hides fewer than four choices, and no list of over fifteen lacks a search.
- [ ] 4.8 **Long forms.** Group under headings, or one subject per page, with Back that keeps the answers. Before something final, show the answers with a Change link each. DONE WHEN Change returns to the summary, not to the start.
- [ ] 4.9 **Unsaved changes.** Warn before leaving. Save shows that it is working, then that it is saved. DONE WHEN closing the tab and pressing a link both warn.

## Task 5 of 14: Buttons and answers from the app

START: always.
GOAL: people know what a press will do, that it worked, and how to undo it.

- [ ] 5.1 **Buttons.** Name the outcome: "Save address", not "OK" or "Submit". DONE WHEN no button reads Submit, OK or Click here where something clearer fits.
- [ ] 5.2 **Looks.** Links look like links, and buttons like buttons. A real link opens in a new tab with the usual keys. DONE WHEN no plain box or text acts as a button in the code.
- [ ] 5.3 **After a press.** Something changes at once. A press that sends stops a second press until it has an answer. DONE WHEN two quick presses create one record.
- [ ] 5.4 **Messages.** Success and error messages have a word or icon as well as a colour, are read out by screen readers, and stay long enough to read. DONE WHEN errors never vanish by themselves.
- [ ] 5.5 **Removing things.** Offer undo. Where it can't be undone, ask first, say what will be lost, and name both outcomes on the buttons. DONE WHEN one press never destroys anything for good.
- [ ] 5.6 **Everyday actions.** Don't ask "Are you sure?" about things that are easy to undo. DONE WHEN each question left has a reason in the pull request.
- [ ] 5.7 **Actions that show only on hover.** Give them a place that works by touch and by keyboard too. DONE WHEN every action can be reached on a phone.

## Task 6 of 14: Empty, waiting and broken

START: always.
GOAL: no screen is ever blank, stuck or a dead end.

- [ ] 6.1 **Every list and panel.** It has four states: waiting, empty, error, filled. DONE WHEN the pull request shows a picture of each.
- [ ] 6.2 **Empty at first.** Say what will be here and give the button that adds the first one. DONE WHEN a brand-new account shows no blank panel.
- [ ] 6.3 **Empty after a search or filter.** Say that nothing matched, keep what was typed, and offer to clear the filter. DONE WHEN it reads differently from empty at first.
- [ ] 6.4 **Waiting.** Show a sign of work after about one second. Over ten seconds, show how far it is, and let people leave and come back. DONE WHEN checked with a slowed connection.
- [ ] 6.5 **While content loads.** Hold its place in the right size. DONE WHEN nothing jumps when it arrives.
- [ ] 6.6 **Something failed.** Plain words, what to do now, and "Try again". One broken part doesn't take down the page. DONE WHEN checked with the server call blocked. No technical text shows.
- [ ] 6.7 **Connection lost.** Say so and keep what was typed. DONE WHEN sending a form offline loses nothing.
- [ ] 6.8 **Not found and no access.** Say what happened in the user's language, with links to the main places. DONE WHEN both keep the menu and offer a next step.

## Task 7 of 14: Finding your way

START: always.
GOAL: people know where they are and find what they want.

- [ ] 7.1 **Menu.** The same menu in the same place on every screen, with the current place marked, in words the users use. DONE WHEN every main screen is at most two presses from the first one.
- [ ] 7.2 **Titles.** Each screen has its own title in the browser tab and one main heading that fits it. DONE WHEN no two screens share a title.
- [ ] 7.3 **Back.** The browser's Back button returns to the last screen as it was, with filters and position kept. DONE WHEN checked from a list to an item and back.
- [ ] 7.4 **Addresses.** Items, tabs and filters that people would share have their own web address. DONE WHEN a copied address opens the same view.
- [ ] 7.5 **Search.** Forgive case, accents and small typing mistakes. Show how many were found. DONE WHEN the word stays in the search box on the results.
- [ ] 7.6 **Tables and long lists.** Sort from the column heading with the direction shown. Pages or "Show more" for long lists. Actions for many rows appear once rows are picked. DONE WHEN tried with 0, 1 and 1,000 rows.
- [ ] 7.7 **Tables on a phone.** The main facts show without sideways scrolling of the whole page. DONE WHEN checked at 360 px.
- [ ] 7.8 **Help.** Contact or help sits in the same place on every screen that has it. DONE WHEN its place is the same in every layout.

## Task 8 of 14: Look and reading

START: always.
GOAL: a calm screen where the eye lands on the right thing first.

- [ ] 8.1 **Sizes.** One short scale for space, text, corners and shadows, kept in one place. DONE WHEN no new one-off values in the changed screens.
- [ ] 8.2 **What stands out.** One thing per screen is strongest. Use weight and colour as well as size, and make labels quieter than the facts. DONE WHEN the main fact can be named after a five-second look.
- [ ] 8.3 **Grouping.** Things that belong together are closer to each other than to the rest. DONE WHEN a heading is nearer to its own text than to the text above.
- [ ] 8.4 **Colour.** One main colour for actions. Red, green and yellow keep their meaning. Colour is never the only sign. DONE WHEN the screens still make sense in grey.
- [ ] 8.5 **Text.** Body text 16 px or more, line height about 1.5, lines of 45 to 75 letters. DONE WHEN checked on the longest page.
- [ ] 8.6 **Contrast.** Text at least 4.5:1, large text and the edges of fields and buttons at least 3:1, in every theme. DONE WHEN measured numbers are in the pull request.
- [ ] 8.7 **Words.** Short sentences, everyday words, the same word for the same thing. The point comes first. DONE WHEN what is left still says what to do.
- [ ] 8.8 **Real content.** Try very long names, missing pictures, large numbers and no data. DONE WHEN nothing overlaps or is cut off without a way to read it.

## Task 9 of 14: Keyboard, screen reader and zoom

START: always.
GOAL: people who don't use a mouse, or who see less, can finish the main path.

- [ ] 9.1 **Keyboard.** Everything works with Tab, Enter, Space and Escape, in the order it is read. DONE WHEN the main path is done without a mouse.
- [ ] 9.2 **Where you are.** The focused thing is always clearly marked and never hidden under a fixed bar. DONE WHEN no outline is removed without a replacement.
- [ ] 9.3 **Dialogs.** Focus moves in, stays in, and returns to the button that opened it. Escape closes. DONE WHEN tested by keyboard.
- [ ] 9.4 **Structure.** Real headings in order, real buttons, links and lists, a skip link, and the page language set. DONE WHEN an automatic accessibility check shows no serious errors.
- [ ] 9.5 **Pictures and icons.** Pictures with meaning have a short description, decoration has an empty one. Buttons with only an icon have a name. DONE WHEN a screen reader names every control.
- [ ] 9.6 **Size to press.** 44 x 44 px for main controls on phones. Nothing under 24 x 24 px unless it has space around it. DONE WHEN measured at 360 px.
- [ ] 9.7 **Dragging.** Whatever is done by dragging can also be done by pressing. DONE WHEN sorting and sliders work with single presses.
- [ ] 9.8 **Zoom.** At 200% zoom and at 320 px wide nothing is lost and the page doesn't scroll sideways. Zoom isn't blocked. DONE WHEN checked on the main path.
- [ ] 9.9 **Movement and sound.** Movement respects the "reduce motion" setting. Anything that moves by itself can be paused. Sound never starts by itself. Videos have captions. DONE WHEN checked with the setting on.

## Task 10 of 14: Phones and speed

START: always.
GOAL: the app feels quick on an ordinary phone and connection.

- [ ] 10.1 **Phone layout.** Design from 360 px up. Main action within reach, and nothing covered by the keyboard. DONE WHEN the pull request has pictures of each main screen at 360 px.
- [ ] 10.2 **Speed limits.** Main content in 2.5 seconds or less (LCP), answers to a press in 200 ms or less (INP), layout shift 0.1 or less (CLS). DONE WHEN before and after numbers, on a phone profile, are in the pull request.
- [ ] 10.3 **Pictures.** Width and height set, right size for the screen, modern format. The first loads at once, the rest when near. DONE WHEN no picture is sent at more than twice its shown size.
- [ ] 10.4 **Fonts and scripts.** Text shows while fonts load. Remove scripts no screen uses. DONE WHEN the total size before and after is in the pull request.
- [ ] 10.5 **Uploads.** Several at once, with progress and the limits said beforehand. Shrink large photos in the browser. DONE WHEN a normal phone photo uploads.

## Task 11 of 14: Prices, checkout and subscriptions

START: only if the app takes money.
GOAL: people know what they pay, for what, and how to stop.

- [ ] 11.1 **Prices.** Show the full price, currency, tax and how often it is charged before the pay step. DONE WHEN the last screen shows no cost for the first time.
- [ ] 11.2 **Plans.** Say who each is for and what differs. Don't hide the cheapest. DONE WHEN a plan can be picked without reading the help pages.
- [ ] 11.3 **Checkout, account.** Allow buying without an account where the product permits. Offer the account afterwards. DONE WHEN a guest can finish.
- [ ] 11.4 **Checkout, fields.** Cut what isn't needed. Baymard finds 8 fields enough for most shops. One name field. Billing address is the same as delivery unless changed. DONE WHEN the number of fields before and after is in the pull request.
- [ ] 11.5 **Checkout, payment failed.** Say what happened, keep everything but the card details, and offer another way. DONE WHEN tested with the payment provider's test cards.
- [ ] 11.6 **Subscriptions.** Cost, renewal and how to cancel stand beside the button. No box is ticked in advance. DONE WHEN agreeing to renewal is a clear choice of its own.
- [ ] 11.7 **Cancelling.** At least as easy as signing up, in the app, with the end date shown. DONE WHEN it takes no more steps than joining.
- [ ] 11.8 **After paying.** Show what was bought, the amount, what happens next, and send a receipt. DONE WHEN closing the page loses nothing.
- [ ] 11.9 **Live prices and payments.** Change no price, plan or live payment setting. Test only in the provider's test mode. DONE WHEN the pull request says how it was tested.

## Task 12 of 14: Trust, privacy and messages

START: always.
GOAL: nobody is surprised by what the app does, shows or sends.

- [ ] 12.1 **Permissions.** Ask for notifications, location, camera or contacts only when the user does something that needs it, with the reason. Refusing leaves the rest working. DONE WHEN nothing is asked on arrival.
- [ ] 12.2 **Notifications and emails.** Each kind can be turned off, from a place that is easy to find. DONE WHEN turning one off works at once.
- [ ] 12.3 **Personal facts.** Say beside the field why you ask and who will see it. DONE WHEN phone, birthday and address fields each have a reason, or are gone.
- [ ] 12.4 **Fair choices.** No false countdowns, no guilt in the refuse button, no hidden refusal. DONE WHEN yes and no are equally easy to find.
- [ ] 12.5 **Proof.** Numbers, reviews and logos are real, or gone. DONE WHEN the owner has confirmed each one.
- [ ] 12.6 **AI content.** Only if there is any: say so where it is shown, and let people correct or report it. DONE WHEN no AI text passes for a person's.
- [ ] 12.7 **Contact.** A real way to reach a person, terms and privacy, all reachable without signing in. DONE WHEN the links work signed out.

## Task 13 of 14: Arabic and other languages

START: only if the app has more than one language, or one written right to left.
GOAL: each language reads as if the app was made in it.

- [ ] 13.1 **Language menu.** On every page, sign-in included, with each language in its own name. Changing it keeps the page. DONE WHEN someone who can't read the current language can change it.
- [ ] 13.2 **Texts.** No fixed text in the code. Plurals, dates, numbers and money go through the language tools of the framework. DONE WHEN a search finds no fixed text on the changed screens.
- [ ] 13.3 **Long words.** Allow for longer text: no fixed widths on buttons and tabs. DONE WHEN the longest language fits at 360 px.
- [ ] 13.4 **Direction.** dir="rtl" on the page, and start/end in place of left/right in the styles. DONE WHEN a search finds no left or right without a reason.
- [ ] 13.5 **Icons.** Arrows, back and send flip. Clocks, search, play and logos don't. DONE WHEN the list is in the pull request.
- [ ] 13.6 **Mixed text.** Names, phones, emails, addresses and numbers inside a sentence go in <bdi>. Email, password and phone fields run left to right. DONE WHEN "+" and brackets stay in place.
- [ ] 13.7 **Arabic reading.** A font made for Arabic, body 17 px or more, line height about 1.7 to 1.8, no letter spacing, no italics. DONE WHEN set once per language, not screen by screen.
- [ ] 13.8 **Digits.** Accept both ٠-٩ and 0-9. Show one kind everywhere, chosen by the owner. DONE WHEN "٠١٢٣" and "0123" save the same.
- [ ] 13.9 **Arabic wording.** Written, not translated word for word. List the texts of the main path for a native reader. DONE WHEN the owner has confirmed them before the merge.

## Task 14 of 14: Last check

START: always, after the others.
GOAL: the main path works for a new user, and what is left is written down.

- [ ] 14.1 **Main path, fresh account.** Walk it at 360 px and 1280 px, in every theme and the main languages. DONE WHEN the pull request lists each place where you had to stop and think.
- [ ] 14.2 **Keyboard, screen reader, zoom.** Repeat it with the keyboard only, with a screen reader, and at 200% zoom. DONE WHEN the pull request says which of these you could not run.
- [ ] 14.3 **Speed.** Measure the main screens again. DONE WHEN before and after stand side by side.
- [ ] 14.4 **Counting.** If the project already counts visits or steps, count each step of the main path with it. Add no new tracking without the owner's word. DONE WHEN the owner can see at which step people stop.
- [ ] 14.5 **Real people.** Write a one-page script for three people to try the main path, with no hints. DONE WHEN the owner has it. Don't contact anyone.
- [ ] 14.6 **What is left.** Update docs/ux-audit.md: done, skipped with the reason, and still open, worst first. DONE WHEN nothing is dropped silently.
