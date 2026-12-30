# Accessibility checklist – reasons and sources

Find the same item number in the [Accessibility checklist](../checklists/accessibility.md). Tasks 2–7 map the 55 current Level A and AA criteria to the W3C Understanding documents. WCAG 2.2 removed 4.1.1. Tasks 1 and 8 cover evaluation practice. The standard governs any formal conformance assessment.

## 1. Plan the evaluation

- **1.1 Scope.** A single template can miss a blocking step in a checkout or sign-in flow. [W3C, evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) · [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- **1.2 Test matrix.** Behaviour can change across platforms even with identical markup. [W3C, evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) · [W3C, involving users](https://www.w3.org/WAI/test-evaluate/involving-users/)
- **1.3 Findings.** A finding without its criterion, location and evidence cannot be reproduced or retested. [W3C, evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/)

## 2. Text alternatives and media

- **2.1 1.1.1 Non-text content.** A file name rarely tells someone what the picture communicates. [WCAG 1.1.1 (A), Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content)
- **2.2 1.2.1 Recorded audio or silent video.** A user may have access to only one sensory channel. [WCAG 1.2.1 (A), Audio-only and Video-only (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-only-and-video-only-prerecorded)
- **2.3 1.2.2 Recorded captions.** Automatic captions can drop a critical word or sound. [WCAG 1.2.2 (A), Captions (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded)
- **2.4 1.2.3 Recorded visual information.** A text alternative alone can meet this A check while leaving the AA audio requirement open. [WCAG 1.2.3 (A), Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-or-media-alternative-prerecorded)
- **2.5 1.2.4 Live captions.** A transcript published afterwards cannot support live participation. [WCAG 1.2.4 (AA), Captions (Live)](https://www.w3.org/WAI/WCAG22/Understanding/captions-live)
- **2.6 1.2.5 Audio description.** A caption file serves a different need from an audio description. [WCAG 1.2.5 (AA), Audio Description (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-prerecorded)
- **2.7 1.4.2 Automatic sound.** Uncontrolled sound can obscure spoken assistance. [WCAG 1.4.2 (A), Audio Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control)

## 3. Structure, language and semantics

- **3.1 1.3.1 Relationships.** Visual proximity alone may lose meaning when content is read serially. [WCAG 1.3.1 (A), Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships)
- **3.2 1.3.2 Sequence.** Responsive layout can separate a prompt from its answer. [WCAG 1.3.2 (A), Meaningful Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence)
- **3.3 1.3.3 Sensory cues.** A direction such as “on the right” can change across layouts. [WCAG 1.3.3 (A), Sensory Characteristics](https://www.w3.org/WAI/WCAG22/Understanding/sensory-characteristics)
- **3.4 1.3.4 Orientation.** A mounted device may be impossible to turn. [WCAG 1.3.4 (AA), Orientation](https://www.w3.org/WAI/WCAG22/Understanding/orientation)
- **3.5 1.3.5 Input purpose.** People may rely on familiar icons or saved details to fill fields. [WCAG 1.3.5 (AA), Identify Input Purpose](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose)
- **3.6 3.1.1 Page language.** Screen readers choose pronunciation from this signal. [WCAG 3.1.1 (A), Language of Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page)
- **3.7 3.1.2 Language changes.** A whole quotation may need a different voice from its surrounding paragraph. [WCAG 3.1.2 (AA), Language of Parts](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts)
- **3.8 4.1.2 Controls.** An announced button can still omit its pressed state. [WCAG 4.1.2 (A), Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value)
- **3.9 4.1.3 Status messages.** An update outside the focused field can otherwise pass unnoticed. [WCAG 4.1.3 (AA), Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages)

## 4. Colour, size and layout

- **4.1 1.4.1 Colour.** Similar colours can appear identical to some users. [WCAG 1.4.1 (A), Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color)
- **4.2 1.4.3 Text contrast.** A measured value just under a threshold cannot be rounded into a pass. [WCAG 1.4.3 (AA), Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)
- **4.3 1.4.4 Resize text.** A larger font can expose clipping inside fixed-height controls. [WCAG 1.4.4 (AA), Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text)
- **4.4 1.4.5 Images of text.** Baked-in text resists user font and contrast changes. [WCAG 1.4.5 (AA), Images of Text](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text)
- **4.5 1.4.10 Reflow.** A wide map may need a local scrolling region while nearby text should wrap. [WCAG 1.4.10 (AA), Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- **4.6 1.4.11 Non-text contrast.** A readable caption cannot fix an invisible control boundary when that boundary is necessary. [WCAG 1.4.11 (AA), Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)
- **4.7 1.4.12 Text spacing.** The check concerns support for overrides. Scripts that do not use a spacing property have an exception. [WCAG 1.4.12 (AA), Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing)
- **4.8 1.4.13 Hover and focus.** A tooltip can cover the very text a magnified user needs. [WCAG 1.4.13 (AA), Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus)

## 5. Keyboard, timing and navigation

- **5.1 2.1.1 Keyboard.** Reaching a widget does not establish that its inner operations work. [WCAG 2.1.1 (A), Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard)
- **5.2 2.1.2 No trap.** A modal should contain focus while open and still provide an exit. [WCAG 2.1.2 (A), No Keyboard Trap](https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap) · [W3C, modal dialogs](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- **5.3 2.1.4 Character shortcuts.** Speech input can unintentionally activate a global letter shortcut. [WCAG 2.1.4 (A), Character Key Shortcuts](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts)
- **5.4 2.2.1 Time limits.** A warning without enough time to act can still lock someone out. [WCAG 2.2.1 (A), Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable)
- **5.5 2.2.2 Moving content.** The five-second condition for movement does not excuse ongoing automatic updates. [WCAG 2.2.2 (A), Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide)
- **5.6 2.3.1 Flash limits.** Visual inspection can be hazardous and cannot reliably measure area and luminance. [WCAG 2.3.1 (A), Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold)
- **5.7 2.4.1 Bypass.** Revisiting every navigation item can make a short task very long. [WCAG 2.4.1 (A), Bypass Blocks](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks)
- **5.8 2.4.2 Page title.** A generic title makes the right tab hard to find. [WCAG 2.4.2 (A), Page Titled](https://www.w3.org/WAI/WCAG22/Understanding/page-titled)
- **5.9 2.4.3 Focus order.** Deleting a row can also delete the currently focused control. [WCAG 2.4.3 (A), Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order)
- **5.10 2.4.4 Link purpose.** Nearby visual text may be unavailable as context to a screen reader. [WCAG 2.4.4 (A), Link Purpose (In Context)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context)
- **5.11 2.4.5 Ways to find pages.** Different users navigate by different strategies. [WCAG 2.4.5 (AA), Multiple Ways](https://www.w3.org/WAI/WCAG22/Understanding/multiple-ways.html)
- **5.12 2.4.6 Headings and labels.** Valid markup cannot make a vague heading meaningful. [WCAG 2.4.6 (AA), Headings and Labels](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels)
- **5.13 2.4.7 Visible focus.** Changing text colour on hover alone leaves keyboard position unclear. [WCAG 2.4.7 (AA), Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible)
- **5.14 2.4.11 Unobscured focus.** Full visibility is preferable. The minimum criterion addresses complete obstruction. [WCAG 2.4.11 (AA), Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum)

## 6. Pointer, speech and motion

- **6.1 2.5.1 Gestures.** Pinching may be impossible when using a single switch or stylus. [WCAG 2.5.1 (A), Pointer Gestures](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures)
- **6.2 2.5.2 Cancellation.** A user may recognise a mistake only after pressing. [WCAG 2.5.2 (A), Pointer Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation)
- **6.3 2.5.3 Visible names.** Voice users commonly speak the words they can see. [WCAG 2.5.3 (A), Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name)
- **6.4 2.5.4 Motion.** An involuntary movement could otherwise trigger an action. [WCAG 2.5.4 (A), Motion Actuation](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html)
- **6.5 2.5.7 Dragging.** A keyboard-only alternative leaves out some touch users. [WCAG 2.5.7 (AA), Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)
- **6.6 2.5.8 Target size.** Inline links, equivalent controls and some other cases have explicit exceptions. [WCAG 2.5.8 (AA), Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)

## 7. Predictability, forms and sign-in

- **7.1 3.2.1 On focus.** An automatic page change can interrupt exploration. [WCAG 3.2.1 (A), On Focus](https://www.w3.org/WAI/WCAG22/Understanding/on-focus.html)
- **7.2 3.2.2 On input.** A selection may be an intermediate answer while keyboarding through options. [WCAG 3.2.2 (A), On Input](https://www.w3.org/WAI/WCAG22/Understanding/on-input)
- **7.3 3.2.3 Navigation.** Predictable order lets users reuse a familiar route. [WCAG 3.2.3 (AA), Consistent Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation)
- **7.4 3.2.4 Identification.** Unexpected renaming makes a familiar action look unfamiliar. [WCAG 3.2.4 (AA), Consistent Identification](https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification)
- **7.5 3.2.6 Consistent help.** A user who needs help may be least able to search for a relocated link. [WCAG 3.2.6 (A), Consistent Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help)
- **7.6 3.3.1 Errors.** A coloured border alone cannot explain the problem. [WCAG 3.3.1 (A), Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification)
- **7.7 3.3.2 Instructions.** Format rules shown only after rejection cause preventable failures. [WCAG 3.3.2 (A), Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions)
- **7.8 3.3.3 Corrections.** A refusal may need a safe recovery path without revealing account details. [WCAG 3.3.3 (AA), Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion)
- **7.9 3.3.4 Consequential submissions.** A recoverable draft and an irreversible transfer need different safeguards. [WCAG 3.3.4 (AA), Error Prevention (Legal, Financial, Data)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data)
- **7.10 3.3.7 Repeated entry.** Repetition places avoidable demands on memory and dexterity. [WCAG 3.3.7 (A), Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry)
- **7.11 3.3.8 Authentication.** An accessible password field cannot compensate for a code step that requires transcription. [WCAG 3.3.8 (AA), Accessible Authentication (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum)

## 8. Retest and report

- **8.1 Regression.** A component fix can change focus or labels in other views. [W3C, evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/)
- **8.2 User evidence.** User feedback can reveal barriers missed by a standards review. [W3C, involving users](https://www.w3.org/WAI/test-evaluate/involving-users/)
- **8.3 Scope of claims.** Formal conformance considers complete pages and processes, accessibility support and non-interference. [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [W3C, evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/)
- **8.4 Accessibility statement.** A person who meets a barrier needs to know what is supported and how to report it, and some laws require a statement. [W3C, accessibility statements](https://www.w3.org/WAI/planning/statements/)
- **8.5 Documents in scope.** A PDF fetched from its own URL is a web page under WCAG, so a result for a journey also covers the documents it hands out. [W3C, WCAG 2.2 definition of web page](https://www.w3.org/TR/WCAG22/#dfn-web-page-s) · [W3C, PDF techniques](https://www.w3.org/WAI/WCAG22/Techniques/#pdf)
