# User content and moderation checklist

Use this when people can post, upload, message, review or build a public profile. Follow one harmless test post from entry to every place it appears, then through a report, a decision and its removal.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic accounts and simulated external services. Keep secrets, personal data, real posts and real reports out of the audit. Ask before adding a package, service, tracking or cost. Leave questions of law to the owner and their adviser.
6. Use only harmless placeholder content in every test, such as the text `TEST-POST-01` or a plain generated picture. Never obtain, create, upload, view or store illegal or abusive material, and never copy real users' content into a test. Never contact real users, the police or a reporting body: send test escalations to a test receiver. If you meet content that may be illegal, stop, leave it unopened and uncopied, and tell the owner at once.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 7: Map content and risks

START: when people can post, upload, message, review or build a public profile.

GOAL: know where content appears, who sees it and what could go wrong.

- [ ] 1.1 **Surfaces.** In a private audit file, list every place user content is entered and every place it is shown. Include names, avatars, file names, search results, notifications and mail sent on a user's behalf. DONE WHEN a unique placeholder entered at each input has been traced to every place it appears, and each row names who can see it.
- [ ] 1.2 **Harms and duties.** For each surface, note the likely harms, such as harassment, scams, impersonation and content unsuitable for children. List the markets served and the size of the service, and write the platform laws that may apply as questions for the owner's adviser. DONE WHEN every surface has a harm note and each market has a dated list of questions with a named person to answer them.
- [ ] 1.3 **Current handling.** Record who reviews content today, with which tools, during which hours and at what volume. Ask the owner for the number of open reports and the age of the oldest. DONE WHEN the audit names a responsible person for each surface, or records that there is none, and gives the open count and oldest age from owner evidence.
- [ ] 1.4 **Priorities.** Classify every later item and rank child safety, threats to life and unanswered reports first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 7: Posting and visibility

START: for each surface where a person can post or edit.

GOAL: people know who will see what they post and can take it back.

- [ ] 2.1 **Audience.** Show who will be able to see a post beside the control that sends it. When the author narrows the audience later, apply the change everywhere the post appears. DONE WHEN each posting form names the audience before sending, and a test post changed from public to private is gone from lists, search and its direct link for a signed-out visitor and for a test user outside the new audience.
- [ ] 2.2 **Edit and delete.** Let authors edit and delete their own content, and mark edited content as edited. Follow a deletion to the copies other people see: replies, quotes, shares, previews and notifications. DONE WHEN after a test post is deleted a second test user finds none of its text in feeds, quotes, previews or the notification list, an edited post shows an edit marker, and the audit lists any copy that cannot be recalled, such as mail already sent.
- [ ] 2.3 **Impersonation.** Compare each new handle with existing handles and with the names of staff and official accounts, after folding case, spacing and look-alike characters by a rule the owner has approved. Draw official markers, such as a staff or verified badge, from the account's role and never from text the user typed. DONE WHEN a test account cannot take a handle that differs from an existing test handle only by a look-alike character, an unrelated name with accented letters is still accepted, and a test name that contains a tick symbol or the staff label shows no official marker.
- [ ] 2.4 **Contact from strangers.** Let each person choose who can message, mention, tag or invite them. Limit first contact from accounts they have no link with. DONE WHEN a test user who allows contact only from connections receives no message, mention notification or invitation from an unconnected test account, and still receives all three from a connected one.
- [ ] 2.5 **Unsafe links.** Show the real destination of a link in user content, whatever its visible text says. Record the owner's decision on checking posted links against a list of unsafe sites. DONE WHEN a test link whose text names one site and whose target is another shows the target before the visitor leaves, and, where a list is used, a fixture address on the test list is blocked or carries a warning.

## Task 3 of 7: Safety tools for users

START: when users can interact with each other.

GOAL: a person can protect themselves without waiting for staff.

- [ ] 3.1 **Block.** Apply a block in every feature where two people can meet: messages, replies, mentions, invitations, follows, search, shared groups and notifications. Say in the help text what a blocked person can still see. DONE WHEN with one test user blocking another, every surface from task 1 behaves in both directions as the help text says, and unblocking restores only what the text promises.
- [ ] 3.2 **Mute and hide.** Let a person mute an account, a thread or a word and hide a single item, without telling the other person. DONE WHEN the muted test account's content no longer reaches the first user's feed or notifications, and the muted account receives no notice and sees no change in its own view.
- [ ] 3.3 **Report in place.** Put a report control on the item itself for every content type in the task 1 inventory, including profiles, names, pictures and private messages. Keep a copy of the item as it was when reported. DONE WHEN a report made from each content type arrives carrying that item's type and identifier, and after the author edits or deletes the test item the reviewer still sees the reported version.
- [ ] 3.4 **Reporter protection.** Keep the reporter's identity out of everything the reported person can see, unless the owner's adviser says the law requires it. DONE WHEN after a test report leads to action, the reported test account's notice, appeal page and data export contain no name, identifier or contact detail of the reporter.
- [ ] 3.5 **Misuse of reports.** Make sure the number of reports alone never removes content or suspends an account. Group many reports of one item into one case and limit how fast one account can report. DONE WHEN several test accounts reporting one harmless test post leave it visible until a reviewer decides, the queue shows one case with a count, and a test account over the report limit is slowed.

## Task 4 of 7: Prevention

START: when content is public or reaches other users.

GOAL: stop bulk abuse before people see it.

- [ ] 4.1 **New-account limits.** Give new or unverified accounts lower limits than established ones for posts, links, first messages and invitations. Record the owner's decision on what makes an account established. DONE WHEN a fresh test account is refused or held at the lower limit while an established test account doing the same is not, and the refusal tells the person what to do next.
- [ ] 4.2 **Automated screening.** List each filter, blocklist and classifier that can hide, hold or remove content. Ask the owner for each one's measured error rates, and check that a person can review what it stopped. Test only with a placeholder term. DONE WHEN a harmless placeholder term added to a test filter is stopped, the author is told and can ask for a human review that releases it, and each real filter has dated error figures from the owner or stays Unverified.
- [ ] 4.3 **Held for review.** Record the owner's decision on which surfaces publish at once and which hold content until a reviewer approves it. Keep held content hidden from everyone but its author and reviewers. DONE WHEN a held test post is absent from lists, search, feeds, notifications, its direct link and the API for a second test user, the author sees that it is pending, and approval publishes it once.
- [ ] 4.4 **Returning accounts.** Record the owner's decision on how a banned person's new account is recognised, which signals are used and what the privacy review allows. DONE WHEN a new test account that uses the verified email address of a banned test account is refused or sent to review, and the audit states the known limits of the method.

## Task 5 of 7: Review and enforcement

START: when someone reviews reports or flags.

GOAL: decisions are timely, consistent and recorded.

- [ ] 5.1 **Decision guide.** Keep an internal guide with worked examples for each published rule, including borderline cases and the action that follows. DONE WHEN two reviewers working alone have each decided the same set of harmless written scenarios, and every disagreement has led to a dated change in the guide.
- [ ] 5.2 **Action ladder.** Provide actions short of removal, such as a warning, hiding one item and a time-limited restriction, before suspension. Record the rule behind each action. DONE WHEN a time-limited posting restriction on a test account stops only posting, ends by itself at the set time, and each step taken leaves a record naming the rule.
- [ ] 5.3 **Reviewer access.** Show a reviewer only what the case needs: the reported item and its nearby context, not the rest of a private conversation or account. Keep reviewers off cases about themselves, and require a second reviewer for a permanent ban. DONE WHEN a test reviewer cannot open an unreported private message of the reported test user, cannot decide a report against their own account, and a permanent ban stays pending until a second test reviewer confirms it.
- [ ] 5.4 **Reviewer exposure.** Show reported pictures and video blurred, silent and paused until the reviewer chooses to reveal them. Record the owner's decision on time limits, rotation and support for reviewers. DONE WHEN a reported placeholder picture opens blurred in the review queue, a reported placeholder video stays paused and silent, and the owner's decision on exposure limits is dated.
- [ ] 5.5 **Quality sampling.** Send a regular sample of closed decisions to a different reviewer and track how many are overturned, by rule. DONE WHEN a test run samples closed test cases, a second reviewer's different decision is recorded as an overturn, and the overturn rate is shown for each rule.

## Task 6 of 7: Legal duties and escalation

START: when the service hosts other people's content in a market with platform rules.

GOAL: mandatory reports and notices happen on time, by the right person.

- [ ] 6.1 **Child sexual abuse material.** Record the owner's decision, taken with their adviser, on which reporting duties apply and who the named contact is. Check that a written procedure covers who may handle a suspected item, how access to it is restricted, what is preserved and how it is reported to the required body. Never obtain, create, upload, view or store such material for this check: use only a harmless placeholder file. DONE WHEN a tabletop run with a harmless placeholder file follows the written procedure to the named contact, the contact can state the reporting and preservation steps from the procedure alone, and the owner's decision is dated.
- [ ] 6.2 **Known-image matching.** Record the owner's decision on checking uploaded pictures and video against a list of known illegal images from a recognised body, and on who receives a match. Test with a placeholder only. DONE WHEN the decision is dated, and, where matching is used, a harmless placeholder picture whose fingerprint was added to a test list is blocked before any person sees it and the match reaches the test receiver for the 6.1 contact.
- [ ] 6.3 **Threats to life.** Record the owner's decision on who the urgent contact is and when a threat is reported to the emergency services or the police. Keep a route from any reviewer to that person, reachable outside office hours. DONE WHEN the decision is dated, a tabletop report labelled `TEST-URGENT` reaches the named contact's test receiver within the target time outside office hours, and the contact can state the next step from the written procedure.
- [ ] 6.4 **Authority requests.** Record the owner's decision on who answers requests from police, courts or regulators and how a sender is verified. Route every such request to that person before anything is disclosed or removed, and log the request and the answer. DONE WHEN the decision is dated, a mock request sent to the general support address reaches the named person's queue without a reply from support, a mock request from a sender who cannot be verified gets no data, and both appear in the log with their outcome.
- [ ] 6.5 **Preservation.** Record the owner's decision, taken with their adviser, on which preservation duties and periods apply. Where content must be kept, keep a copy under restricted access for the recorded period when it is removed from view. DONE WHEN the decision is dated, a test item under a preservation flag survives its author's deletion and the routine purge, cannot be opened by an ordinary staff test account or through its public link, and is purged after the flag's test expiry.
- [ ] 6.6 **Transparency records.** Record the owner's decision on whether the service must publish or submit moderation figures. Keep counts of notices, authority orders, actions by type, automated decisions and appeals so that any period can be reported. DONE WHEN a test period containing one synthetic notice, one action and one appeal yields an export with matching counts by category, and the decision on reporting duties is dated.

## Task 7 of 7: Measure and review

START: after moderation has run for a period.

GOAL: know whether harm is falling.

- [ ] 7.1 **Measures.** Track the time from report to first action by category, the age of the oldest open report, reports per active user and appeal outcomes. Alert a named person when the oldest report passes its target. DONE WHEN a dated report shows each measure for a stated period, and a test report left open past its target raises an alert at a test receiver.
- [ ] 7.2 **Rule changes.** Date every version of the rules and keep earlier versions readable. Record the owner's decision on how a new rule treats content posted before it, and store the rule version with each decision. DONE WHEN a test post made before a staged rule change is handled as that decision says, its decision record names the rule version used, and the previous version of the rules is still reachable with its dates.
- [ ] 7.3 **Close the audit.** Update the audit with observed results, owners and deferred risks. DONE WHEN every later number retains evidence or a reason and the revision tested is explicit.
