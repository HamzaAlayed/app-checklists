# Accessibility checklist

Review complete web journeys against WCAG 2.2 Level A and AA. Each technical check names a success criterion. Consult its exact scope and exceptions before judging a result. This checklist alone cannot certify conformance.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Combine automated checks with keyboard, screen reader, zoom, touch, voice and media review where applicable. Record the browser, devices, assistive technology, settings and affected page state. Never expose anyone to potentially harmful flashes.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 8: Plan the evaluation

START: always, before implementation.

GOAL: define coverage and record barriers a person can reproduce.

- [ ] 1.1 **Scope.** Write an accessibility audit with the target, build, routes, languages, themes, complete flows and third-party content. DONE WHEN each critical path includes starting, error, recovery and success states and known gaps.
- [ ] 1.2 **Test matrix.** Choose supported combinations of browser, device, input method and assistive technology. DONE WHEN the report says which combinations ran and which still need manual checks.
- [ ] 1.3 **Findings.** Classify every later item with its number, observed barrier, user impact and evidence. Rank blockers first. DONE WHEN every item has a status and any exception names its criterion and justification.

## Task 2 of 8: Text alternatives and media

START: where pages contain non-text information, media or audio.

GOAL: provide equivalent information across sensory channels.

- [ ] 2.1 **1.1.1 Non-text content.** Inspect images, icons, charts, controls and challenges with images hidden and assistive technology on. DONE WHEN meaning and function survive in text, decoration is ignored and special cases meet the criterion.
- [ ] 2.2 **1.2.1 Recorded audio or silent video.** Check standalone recordings for an equivalent alternative. DONE WHEN audio-only content has an equivalent text alternative and video-only content has an equivalent text or audio alternative, subject to the stated exception.
- [ ] 2.3 **1.2.2 Recorded captions.** Play prerecorded synchronised media without sound. DONE WHEN captions convey speech, speakers and relevant sounds in time unless the labelled media-alternative exception applies.
- [ ] 2.4 **1.2.3 Recorded visual information.** Compare the soundtrack with the full synchronised recording. DONE WHEN essential visuals are described in audio or an equivalent media alternative is available where required.
- [ ] 2.5 **1.2.4 Live captions.** Check live audio in synchronised media. DONE WHEN a live sample has timely captions conveying meaningful audio.
- [ ] 2.6 **1.2.5 Audio description.** Listen to the recorded synchronised media without watching. DONE WHEN the main audio or an available description track conveys important visual-only information.
- [ ] 2.7 **1.4.2 Automatic sound.** Check audio that starts automatically for more than three seconds. DONE WHEN users can stop or pause it or control its volume independently of system volume.

## Task 3 of 8: Structure, language and semantics

START: always.

GOAL: preserve meaning when presentation or reading mode changes.

- [ ] 3.1 **1.3.1 Relationships.** Inspect headings, regions, lists, groups, labels, required fields and table headers in the accessibility tree. DONE WHEN each meaningful visual relationship is available programmatically or in text.
- [ ] 3.2 **1.3.2 Sequence.** Read without the visual layout and compare the order with the intended meaning. DONE WHEN every sequence needed to understand the content remains correct.
- [ ] 3.3 **1.3.3 Sensory cues.** Review instructions that refer to location, shape, size, sound or colour. DONE WHEN a person can identify the target without relying on a sensory cue alone.
- [ ] 3.4 **1.3.4 Orientation.** Use both portrait and landscape. DONE WHEN content remains available in both unless a specific orientation is essential.
- [ ] 3.5 **1.3.5 Input purpose.** Inspect supported personal information fields about the user, including autofill tokens. DONE WHEN each purpose listed by WCAG is machine-identifiable where the technology supports it.
- [ ] 3.6 **3.1.1 Page language.** Inspect the document language on each locale and after language switching. DONE WHEN the programmatically exposed default language matches the page.
- [ ] 3.7 **3.1.2 Language changes.** Check passages and phrases in another language. DONE WHEN language changes are identified programmatically except for the specified names, terms and similar exceptions.
- [ ] 3.8 **4.1.2 Controls.** Operate custom widgets, expanders, toggles and dialogs while inspecting semantics. DONE WHEN name, role, value and changing states are exposed and supported adjustments are operable through assistive technology.
- [ ] 3.9 **4.1.3 Status messages.** Trigger search counts, validation feedback, waiting and completion without moving focus. DONE WHEN assistive technology can announce each relevant status without forcing focus to it.

## Task 4 of 8: Colour, size and layout

START: always, in every supported theme and meaningful state.

GOAL: keep content usable with magnification, different colours and user spacing.

- [ ] 4.1 **1.4.1 Colour.** Inspect links, selections, errors and charts without hue information. DONE WHEN each meaning has an additional discernible cue.
- [ ] 4.2 **1.4.3 Text contrast.** Measure text and images of text against their actual backgrounds. DONE WHEN ordinary text reaches 4.5:1 and large text reaches 3:1 (18 pt or 14 pt bold and up), with any exceptions documented.
- [ ] 4.3 **1.4.4 Resize text.** Increase text size through 200% without assistive technology. DONE WHEN applicable text and controls remain readable and operable without losing content.
- [ ] 4.4 **1.4.5 Images of text.** Check banners, instructions and image-based controls. DONE WHEN real text is used where supported unless the image is essential or customisable as specified.
- [ ] 4.5 **1.4.10 Reflow.** Test vertical scrolling content at 320 CSS px width and horizontal scrolling content at 256 CSS px height. DONE WHEN no content or function is lost and only parts needing two dimensions require both scroll axes.
- [ ] 4.6 **1.4.11 Non-text contrast.** Measure essential visual cues for controls, states and graphical objects against adjacent colours. DONE WHEN required cues reach 3:1 or a specific exception is documented.
- [ ] 4.7 **1.4.12 Text spacing.** Apply all supported spacing overrides together. Use line height 1.5 times the font size, paragraph spacing 2 times, letter spacing 0.12 times and word spacing 0.16 times. DONE WHEN applicable content and controls remain complete and usable without clipping.
- [ ] 4.8 **1.4.13 Hover and focus.** Reveal extra content by keyboard and pointer. DONE WHEN the user can dismiss it where required, move over it when pointer-triggered and keep it visible until a permitted closing condition.

## Task 5 of 8: Keyboard, timing and navigation

START: always. Analyse flashing material safely before viewing.

GOAL: enable predictable access to every step without a mouse.

- [ ] 5.1 **2.1.1 Keyboard.** Complete each operation using a keyboard interface. DONE WHEN all applicable actions work without requiring precisely timed keystrokes and any path-dependent exception is justified.
- [ ] 5.2 **2.1.2 No trap.** Enter and leave each component in both directions, including embedded content. DONE WHEN a keyboard route out exists and unusual exit keys are explained.
- [ ] 5.3 **2.1.4 Character shortcuts.** Try typing while single-character shortcuts are enabled. DONE WHEN unmodified printable shortcuts can be disabled or remapped, or work only while their component has focus.
- [ ] 5.4 **2.2.1 Time limits.** Check each author-controlled timer. DONE WHEN before encountering the limit, users can turn it off or adjust it over a range reaching at least ten times the default. Alternatively, warn them with at least 20 seconds to extend it by a simple action and allow at least ten extensions. Document any applicable exception.
- [ ] 5.5 **2.2.2 Moving content.** Inspect automatically starting movement that lasts over five seconds alongside other content, and automatic updates alongside other content. DONE WHEN users can pause, stop or hide applicable content, or set update frequency for updates, unless essential.
- [ ] 5.6 **2.3.1 Flash limits.** Use safe analysis of animations and media, including combined effects. DONE WHEN evidence shows at most three flashes in any second or compliance with both applicable flash thresholds. Leave uncertain results Unverified.
- [ ] 5.7 **2.4.1 Bypass.** Try to skip repeated navigation, toolbars and headers. DONE WHEN a working mechanism moves past repeated blocks to the relevant content.
- [ ] 5.8 **2.4.2 Page title.** Check the tab after direct loads and in-app route changes. DONE WHEN the current page or view has a descriptive title.
- [ ] 5.9 **2.4.3 Focus order.** Tab forward and back after opening, inserting and removing content. DONE WHEN the sequence preserves meaning and operation and focus resumes at a logical point.
- [ ] 5.10 **2.4.4 Link purpose.** Read each link with its programmatically related context. DONE WHEN its purpose can be determined except when inherently ambiguous to everyone.
- [ ] 5.11 **2.4.5 Ways to find pages.** Locate pages through navigation, a directory, search or other mechanisms. DONE WHEN each page in a set has more than one way to reach it unless it is a step or result of a process.
- [ ] 5.12 **2.4.6 Headings and labels.** Read field labels and the heading list. DONE WHEN each describes the associated purpose or topic.
- [ ] 5.13 **2.4.7 Visible focus.** Move keyboard focus through every type of interactive element. DONE WHEN a visible indicator identifies the focused element throughout keyboard operation.
- [ ] 5.14 **2.4.11 Unobscured focus.** Repeat with sticky headers, drawers and banners at different viewport sizes. DONE WHEN no focused component is entirely hidden by author-created content. Record partial obstruction as an improvement opportunity.

## Task 6 of 8: Pointer, speech and motion

START: when actions accept touch, pointer, speech or motion input.

GOAL: provide alternatives to precise gestures and accidental activation.

- [ ] 6.1 **2.5.1 Gestures.** Try each multi-pointer or path-based operation with a single pointer and no path gesture. DONE WHEN a simpler alternative exists unless the gesture is essential.
- [ ] 6.2 **2.5.2 Cancellation.** Press a control, move away and release it. DONE WHEN activation follows a permitted pattern such as release with cancellation, undo or reversal. Document any essential down-event.
- [ ] 6.3 **2.5.3 Visible names.** Compare visible text on controls with accessible names. DONE WHEN the accessible name contains the visible label, including text shown as an image.
- [ ] 6.4 **2.5.4 Motion.** Check device and user motion controls. DONE WHEN a conventional control exists and motion triggering can be disabled unless an applicable exception is recorded.
- [ ] 6.5 **2.5.7 Dragging.** Complete drag operations with single clicks or taps. DONE WHEN a non-drag pointer alternative works unless the action is essential or covered by the user-agent exception.
- [ ] 6.6 **2.5.8 Target size.** Measure interactive hit areas in CSS pixels. DONE WHEN each reaches 24 × 24 or qualifies for an exception. For spacing, a 24 px diameter circle centred on each undersized target's bounding box misses other targets and their undersized-target circles.

## Task 7 of 8: Predictability, forms and sign-in

START: where screens change, collect information or authenticate.

GOAL: allow people to anticipate changes, correct mistakes and finish.

- [ ] 7.1 **3.2.1 On focus.** Move focus across controls without activating them. DONE WHEN focus alone never causes a change of context.
- [ ] 7.2 **3.2.2 On input.** Change each field and option. DONE WHEN changing a value causes no automatic change of context unless the user was told in advance.
- [ ] 7.3 **3.2.3 Navigation.** Compare repeated navigation across a set of pages. DONE WHEN its relative order remains consistent unless changed by the user.
- [ ] 7.4 **3.2.4 Identification.** Compare controls with the same function across pages. DONE WHEN their labels, icons and text alternatives identify them consistently.
- [ ] 7.5 **3.2.6 Consistent help.** Compare repeated contact, self-help and automated support options. DONE WHEN the mechanisms remain in the same relative order unless the user changes it.
- [ ] 7.6 **3.3.1 Errors.** Submit a form with several invalid answers. DONE WHEN each detected problem is described in text and identifies the affected field.
- [ ] 7.7 **3.3.2 Instructions.** Inspect questions before input, including required fields and formats. DONE WHEN the necessary labels or instructions are available when answering.
- [ ] 7.8 **3.3.3 Corrections.** Trigger an error with a known remedy. DONE WHEN the message explains how to correct it unless that would undermine security or purpose.
- [ ] 7.9 **3.3.4 Consequential submissions.** Test legal commitments, payments, edits or deletions of stored user-controlled data and test responses. DONE WHEN each covered submission is reversible, checked with correction available, or reviewed and confirmed before completion.
- [ ] 7.10 **3.3.7 Repeated entry.** Trace answers across the same process. DONE WHEN earlier answers are populated or selectable unless re-entry is essential, protects security or the old value became invalid.
- [ ] 7.11 **3.3.8 Authentication.** Walk sign-in, recovery and second-factor steps with paste and password managers enabled. DONE WHEN each cognitive test has an allowed alternative, assistance mechanism or recognised exception.

## Task 8 of 8: Retest and report

START: after fixes and before describing the result.

GOAL: distinguish observed improvements from an assessment of conformance.

- [ ] 8.1 **Regression.** Repeat the affected journeys and previously failing cases with the recorded tools. DONE WHEN the report includes before and after observations and any remaining barriers.
- [ ] 8.2 **User evidence.** Include findings from authorised usability sessions with disabled participants where available. Otherwise prepare a test plan without contacting anyone. DONE WHEN the report separates observed user findings from planned sessions and technical checks.
- [ ] 8.3 **Scope of claims.** Report outcomes for each applicable A and AA criterion and unresolved states. DONE WHEN the summary states scope, date, support assumptions, exceptions and uncovered processes. Avoid a conformance claim based on samples alone.
- [ ] 8.4 **Accessibility statement.** Draft or update an accessibility statement from the audit. State the standard and level applied, the known limitations, the date and method of the evaluation and a contact route for reporting barriers. Record the owner's decision on publishing it and on any wording the law requires. DONE WHEN the draft agrees with the open findings in the audit and a test report sent through the contact route reaches the intended test inbox.
- [ ] 8.5 **Documents in scope.** List the PDFs and other downloadable or generated documents on the audited journeys, such as receipts, invoices and exports. Check each for a title, a language, tagged headings and reading order, text alternatives and labelled form fields, or find an equivalent accessible page. DONE WHEN each listed document passes these checks with a screen reader or links to an equivalent page that does.
