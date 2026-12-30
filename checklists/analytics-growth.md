# Analytics and growth checklist

Use this to decide what is worth measuring, check whether the numbers support the decision and protect the people behind the data. A small project may need only existing records and user research.

## How to work

1. Start with task 1 and write only the audit. Show up to three priority findings and the full table. Ask the owner which tasks to do and wait for their answer before changing anything else.
2. Follow the project's `CLAUDE.md`, `AGENTS.md` and other rules. Note conflicts. Use each START line to decide when a task applies.
3. Give each item from task 2 onwards one row with its number, location, status, evidence or reason and next step. Include the date, revision, environment and sample size. Mark a known failure Open even when other evidence is missing.
4. Use isolated test systems, made-up data and approved, redacted evidence of live results. Keep sensitive findings out of version control. Ask before adding services or tools.
5. Leave user contact, spending and live experiments to the owner. Ask before adding tracking. Keep personal data and secrets out of reports. Label estimates. Show counts beside rates where safe and suppress identifying groups. Record missing data instead of guessing.
6. Open one pull request per approved implementation task. Repeat the relevant checks and update the audit. Tick only Verified items. Don't merge or deploy without the owner's approval.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 15: Audit first

START: always, before changing code or collection.

GOAL: identify decisions that need evidence and where the evidence comes from.

- [ ] 1.1 **Questions first.** In `docs/analytics-audit.md` or a private equivalent, list the owner's pending decisions and what evidence would change each one. DONE WHEN each proposed measure answers a specific question for a named decision maker.
- [ ] 1.2 **Current collection.** Inventory client and server events, automatic capture, tags, storage, recipients, exports and reports. DONE WHEN each data flow has a purpose, owner, destination and evidence of what actually runs or a recorded gap.
- [ ] 1.3 **Missing evidence.** Compare the decisions with available reports, coverage and known data quality issues. DONE WHEN each question is answerable, partly answered or missing evidence, with the next check ranked by impact.
- [ ] 1.4 **Product stage.** Describe the current audience and whether the main question concerns demand, successful use, repeat use, payment or growth. DONE WHEN the audit justifies the current priority and names work to defer or skip.
- [ ] 1.5 **Priorities.** Assess every item from task 2 onward. Prioritise privacy problems and misleading counts. DONE WHEN every number has a status and supporting evidence or reason, with a ranked list for owner review.

## Task 2 of 15: Measures that matter

START: when someone will use data to make a decision.

GOAL: define success and the harms to watch for.

- [ ] 2.1 **Useful outcome.** Identify the result people came for, such as a delivered order, and whether to count people, accounts or actions. DONE WHEN a reviewer can distinguish a real result from a click, attempt or failed transaction.
- [ ] 2.2 **First success.** Define the starting event, eligible population, first valid result and allowed time between them. DONE WHEN test cases count a timely first success once and exclude repeats, late results and failed attempts.
- [ ] 2.3 **Primary measure.** Set a main measure for the current decision and safeguards such as error rates, complaints or refunds. DONE WHEN the owner has specified the expected direction, acceptable limits and action if a limit is crossed.
- [ ] 2.4 **Shared definitions.** Record each calculation, numerator, denominator, unit, time zone, window, source, exclusions and treatment of missing values. DONE WHEN independent calculations agree on test data and a zero denominator shows an undefined rate.
- [ ] 2.5 **Baseline.** Choose a representative comparison period and record unusual releases, campaigns, holidays or outages. DONE WHEN each target links to a dated baseline or an explicit plan to establish one before comparison.

## Task 3 of 15: Event plan

START: when collecting or changing event data.

GOAL: collect only events needed for a defined purpose.

- [ ] 3.1 **Short list.** Map required events to the journey and the decisions in the audit. Reuse existing records where sufficient. DONE WHEN each planned event serves a named question and has an approved purpose.
- [ ] 3.2 **Event definitions.** Maintain a versioned list of triggers, producers, required and optional fields, destinations and responsible owners. DONE WHEN representative captured events match the list and unexpected events are flagged.
- [ ] 3.3 **Stable names.** Adopt consistent event names and put permitted variable values in fields. Keep identifiers out of event names. DONE WHEN the same action across sample users has one consistent event name within provider rules.
- [ ] 3.4 **Field validation.** Specify field type, unit, required state, allowed values and size limits. Check automatic properties too. DONE WHEN tests catch a missing field, wrong unit, unexpected property and invalid value before unsafe data leaves the app.
- [ ] 3.5 **Schema changes.** Version incompatible meanings and list affected reports and supported client versions. DONE WHEN old and new fixtures remain distinguishable, and reports show a documented migration or break in the series.

## Task 4 of 15: Event delivery

START: when the product sends events to a reporting system.

GOAL: observe actions accurately without disrupting the product.

- [ ] 4.1 **Saved outcomes.** Use committed records or confirmed provider outcomes for registrations, payments, cancellations and refunds. DONE WHEN success, failure and rollback tests produce exactly the expected outcome counts.
- [ ] 4.2 **Client interactions.** Define when a view or action counts, including route changes, reloads and back navigation. DONE WHEN a scripted journey emits the expected sequence and the audit states what blockers can hide.
- [ ] 4.3 **Account boundaries.** Use approved identifiers. Link anonymous history only when permitted and needed. Reset identity on logout or account change. DONE WHEN two test accounts sharing one device stay distinct and unapproved history remains separate.
- [ ] 4.4 **Failure isolation.** Block or delay the analytics endpoint and test a full product journey. DONE WHEN the journey stays within performance limits without blocking on analytics or retrying indefinitely.
- [ ] 4.5 **Duplicate outcomes.** Use a stable event or transaction key where repeats represent the same outcome. DONE WHEN a retry, webhook replay or second producer cannot double-count the outcome, while a new purchase still counts.
- [ ] 4.6 **Late and offline events.** When buffering or retrying, preserve occurrence time and bound retries. Recheck permission before sending. DONE WHEN offline, out-of-order and revoked-permission tests preserve legitimate counts without replaying disallowed events.

## Task 5 of 15: Data quality

START: when reports or experiments rely on collected data.

GOAL: make omissions, delays and counting errors visible.

- [ ] 5.1 **Internal and automated traffic.** Identify staff, synthetic checks, test visits and known bots. Test any filters before enabling them. DONE WHEN a labelled test is excluded from business totals and a legitimate comparison visit remains, with residual uncertainty recorded.
- [ ] 5.2 **Reconciliation.** Compare counts and amounts with the source records for the same eligible group, period, currency and status. Include discounts, taxes and refunds where relevant. DONE WHEN the comparison shows both totals and no unexplained difference exceeds the agreed tolerance.
- [ ] 5.3 **Separate environments.** Route tests to a separate destination or disable collection outside production. DONE WHEN a labelled development action sends nothing or reaches only a test destination.
- [ ] 5.4 **Broken collection.** Monitor important event volumes, missing fields, delivery failures and reporting delay against expected traffic. DONE WHEN a simulated drop or stale feed triggers the intended signal and the responder can locate the affected source.
- [ ] 5.5 **Time boundaries.** Define the reporting time zone and convert timestamps consistently. DONE WHEN examples around midnight and daylight-saving transitions where relevant land in the intended reporting day.
- [ ] 5.6 **Report limitations.** Check freshness, sampling, modelling, privacy thresholds and grouped values before comparing reports. DONE WHEN the report labels partial or estimated values and distinguishes suppressed or pending data from a true zero.
- [ ] 5.7 **End-to-end checks.** Trace a known journey from trigger through ingestion, transformations and the final report. DONE WHEN a test with a success, failure and duplicate yields the expected count and, where relevant, amount.

## Task 6 of 15: Privacy and choice

START: when measuring use or considering a new data flow.

GOAL: apply the owner's reviewed privacy rules to every collection path.

- [ ] 6.1 **Consent and refusal.** Check each purpose and region. Test fresh, accepted, declined and partial choices on client and server. DONE WHEN refusal is as easy as acceptance and storage, access or transmission requiring consent waits for a valid yes.
- [ ] 6.2 **Sensitive fields.** Check URLs, titles, referrers, searches, automatic properties, free text and error messages for personal details and secrets. DONE WHEN synthetic marker values never appear in unauthorised outgoing payloads, logs or exports.
- [ ] 6.3 **Minimisation and retention.** Justify each field and set retention periods for tools, raw stores, replays and copies. DONE WHEN a settings review and expiry test show unnecessary fields are absent and old records follow the approved schedule.
- [ ] 6.4 **Privacy information.** Compare the actual flows with the notice, including purposes, recipients, retention and available choices. DONE WHEN the owner has reviewed discrepancies and the approved notice accurately covers the live flows.
- [ ] 6.5 **Session recording.** If approved, exclude sensitive screens and mask inputs, private text and dynamic content before transmission. DONE WHEN a synthetic session and its outbound traffic reveal none of the test secrets, including after a route change.
- [ ] 6.6 **Withdrawal and opt-outs.** Test revocation, saved preferences and required opt-out signals, including Global Privacy Control where applicable. DONE WHEN subsequent requests, queued events and downstream sharing respect the changed choice after reload and sign-in.
- [ ] 6.7 **Access and deletion.** Trace a test identifier across providers, exports and internal stores through the approved rights process. DONE WHEN authorised staff can retrieve the correct records and demonstrate deletion or documented exceptions without restoring them on reimport.
- [ ] 6.8 **Report permissions.** Review role assignments, shared links and export rights, especially for replays and individual histories. DONE WHEN a restricted account cannot view or export unauthorised records and no obsolete access remains active.
- [ ] 6.9 **Mobile tracking.** Where relevant, compare app tracking permissions and store disclosures with what the app and its third-party libraries actually send. DONE WHEN denied-permission tests prevent tracking covered by that permission and the current store declarations match the observed flows.
- [ ] 6.10 **Consent signals to tags.** Where Google tags or a similar consent interface are used, record the owner's choice between blocking tags until a choice is made and loading them in a limited state. Set a default for each consent type before any tag runs and update it from the user's choice. DONE WHEN fresh, declined and accepted test visits show the expected consent state on outgoing requests, and a declined visit sends only what the owner approved.

## Task 7 of 15: First-use journey

START: when people move through steps to reach an outcome.

GOAL: find barriers and distinguish drop-off from gaps in measurement.

- [ ] 7.1 **Step counts.** Define entry, step order, optional paths, repeated attempts, counting unit and conversion window. DONE WHEN known journeys reproduce the expected counts at each step and any verified loss is identified.
- [ ] 7.2 **Breakdowns.** Compare relevant device, language or source groups over equivalent periods where safe. DONE WHEN the report shows comparable denominators, marks sparse groups and identifies possible differences in tracking coverage.
- [ ] 7.3 **Observed barriers.** Where research is appropriate, use approved sessions with representative participants to observe the difficult step. DONE WHEN notes record the task, consent arrangements, observed behaviour and limitations without exposing participants.
- [ ] 7.4 **Simplification.** Test whether removing, reordering or clarifying a step helps without weakening required safeguards. DONE WHEN the comparison covers completion, errors and required decisions, including the ability to decline.
- [ ] 7.5 **Time to success.** Measure elapsed time from eligible entry to first success within the agreed window. DONE WHEN the report shows the median among completers when available, the completion count, eligible population and handling of unfinished cases.

## Task 8 of 15: Repeat use

START: when repeat use is meaningful and enough time has elapsed.

GOAL: measure whether eligible people return for another useful result.

- [ ] 8.1 **Starting groups.** Group people by first eligible activity. Define the return event and whether to count returns in an interval or at any later time. DONE WHEN a worked example reproduces the returning and eligible counts for each completed interval.
- [ ] 8.2 **Comparable periods.** Compare groups at the same age and use a time unit suited to the product's normal use. DONE WHEN incomplete intervals are clearly marked and the interpretation accounts for seasonality and changing group size.
- [ ] 8.3 **Early behaviour.** Compare similar groups with and without later return using only behaviour observed before the return window. DONE WHEN the analysis states an association, alternative explanations and a testable follow-up if warranted.
- [ ] 8.4 **Small groups.** Check precision and privacy before displaying a breakdown or acting on a change. DONE WHEN small groups are combined or withheld when needed, and decisions record uncertainty and underlying sample sizes where safe.

## Task 9 of 15: User feedback

START: when interviews, feedback or surveys could inform a decision.

GOAL: learn why people act while respecting their choice to participate.

- [ ] 9.1 **Interviews.** Prepare neutral questions about specific past experiences and a plan for voluntary participation and note retention. DONE WHEN the owner has a research question, a written guide of neutral questions about past experiences, recruitment criteria, a consent process and a safe place for notes.
- [ ] 9.2 **Product reliance.** If surveying how much people would miss the product, define eligibility, wording, answer choices and invitation method. DONE WHEN the report includes dates, counts, nonresponse where known and selection limits, with any benchmark clearly labelled as contextual.
- [ ] 9.3 **Themes across responses.** Compare feedback across response groups, including less enthusiastic users and disagreements. DONE WHEN the report records themes, conflicting evidence and whether the responses justify a change.
- [ ] 9.4 **Exit feedback.** Make any cancellation question optional and keep it out of the way of leaving. DONE WHEN a user who gives no reason can finish cancellation without delay and receives the same outcome.
- [ ] 9.5 **Survey method.** Before the owner sends any survey, define the target population and invitation method, and pretest the questions with a few people for neutral wording and shared meaning. Keep wording and method unchanged when comparing results over time. DONE WHEN the pretest and resulting changes are recorded, the report names the population and invitation method, and any comparison over time uses identical questions.

## Task 10 of 15: Acquisition and attribution

START: when evaluating how people reach the product.

GOAL: understand traffic sources without overstating what caused a result.

- [ ] 10.1 **Campaign links.** Define consistent external campaign tags for source, medium and campaign. Keep personal data out of URLs and avoid campaign tags on internal navigation. DONE WHEN sample links contain no personal data, survive redirects, appear under the intended campaign and do not reset attribution on internal hops.
- [ ] 10.2 **Self-reported source.** If useful, offer an optional discovery question with safe categories and an unknown option. DONE WHEN skipping it does not block progress and responses stay separate from observed traffic attribution.
- [ ] 10.3 **Useful outcomes by source.** Compare visits, eligible users, first successes and later return where relevant for the same time window. DONE WHEN each source shows compatible counts, a named attribution rule and rates with the right denominator.
- [ ] 10.4 **Unknown sources.** Keep direct, unassigned and missing values distinguishable. Examine broken tags and redirects before explaining a change. DONE WHEN the report shows their size and records only explanations supported by evidence.
- [ ] 10.5 **Domain changes.** For approved cross-domain measurement, test a visit through checkout or sign-in and back, with and without permission. DONE WHEN the allowed path preserves the intended source and session, while refusal sends no prohibited identifier across domains.

## Task 11 of 15: Controlled experiments

START: when considering an A/B test, including deciding whether one is feasible.

GOAL: estimate an effect without declaring a winner from noise or broken data.

- [ ] 11.1 **Sample size.** Choose a method for the metric and assignment unit. Record the baseline or variance, smallest useful absolute or relative effect, significance level, one- or two-sided test, power, split and traffic. DONE WHEN a reproducible calculation gives the required sample per group and duration, or shows why to defer.
- [ ] 11.2 **Test plan.** Before rollout define the hypothesis, eligibility, assignment unit, variants, primary outcome, observation window, safeguards and decision rules. DONE WHEN a dated plan fixes the analysis, comparison set, stopping criteria and responsible owner.
- [ ] 11.3 **Stopping rules.** For a fixed test, wait for the planned sample and observation period. For repeated decisions, use a prespecified sequential method. DONE WHEN the decision log follows the design and distinguishes safety or data-quality stops from evidence of a win.
- [ ] 11.4 **Limited traffic.** If a useful test is infeasible, choose research, a pilot or descriptive comparisons with clear limits. DONE WHEN the decision note explains the alternative and does not claim a causal win from a before-and-after change.
- [ ] 11.5 **Ethical limits.** Review risks to price transparency, access, privacy, safety and user rights. Define a rollback owner. DONE WHEN each variant meets required safeguards and any sensitive change has documented specialist and owner review.
- [ ] 11.6 **Assignment and exposure.** Randomise at the planned unit, keep assignment stable and distinguish assignment from actually seeing a variant. DONE WHEN tests of repeat visits, exclusions and shared accounts show correct assignment and exposure logs in each group.
- [ ] 11.7 **Unexpected group sizes.** Check observed allocation against the planned split with a sample ratio mismatch test. Inspect exclusions and missing events by group. DONE WHEN observed counts, expected ratios and the test result are recorded and no statistically flagged imbalance remains unexplained.
- [ ] 11.8 **Interpretation.** Report group sizes, outcome values, estimated effect, uncertainty interval, safeguards and any adjustment for multiple comparisons. DONE WHEN the conclusion distinguishes practical benefit, harm and inconclusive evidence, with exploratory findings labelled.
- [ ] 11.9 **A/A test.** Before the first experiment, and after changing assignment or metric code, run the planned analysis on two groups that receive the same experience. DONE WHEN the recorded result shows the planned split, totals that match the source records and no significant difference on the primary and safeguard measures, or a recorded explanation for each exception.
- [ ] 11.10 **Duration and novelty.** Plan the run in whole weeks so each weekday is covered equally, and allow longer where returning users need time to adapt to a change. Compare the effect by day and for new users against all users. DONE WHEN the plan covers at least one full week, the report shows the effect by day or week and any fading or growing effect is named before the decision.

## Task 12 of 15: Messages to users

START: when the product sends email, texts, push notifications or reminders.

GOAL: send useful, permitted messages without unnecessary interruptions.

- [ ] 12.1 **Message purpose.** Inventory the trigger, audience, sender, channel and purpose of each message. Separate necessary service updates from promotions. DONE WHEN test templates have a clear purpose, identify the sender and contain no disguised advertising.
- [ ] 12.2 **Permission and unsubscribe.** For marketing, document the permission or exception by channel and region. Provide an easy opt-out and required one-click controls. DONE WHEN test consent records or an approved exception support the send, and unsubscribing prevents further covered messages, including queued ones.
- [ ] 12.3 **Frequency.** Set an owner-approved limit across promotional campaigns. Keep essential account and safety notices separate. DONE WHEN simultaneous triggers cannot exceed the limit or send duplicate reminders, and necessary notices still work.
- [ ] 12.4 **Outcome measures.** Evaluate useful outcomes alongside delivery failures, complaints and unsubscribes. Document any tracking pixels. DONE WHEN the report shows eligible recipients and actual outcomes, with automated opens or clicks labelled as unreliable.
- [ ] 12.5 **Suppression and delivery.** Test channel-specific opt-outs, hard bounces and complaints with synthetic recipients. Check relevant sender authentication rules. DONE WHEN a blocked recipient cannot be reactivated by a routine import or retry, and the sending configuration passes the provider's checks.

## Task 13 of 15: Referrals and sharing

START: when people share content or receive referral rewards.

GOAL: let people decide what to share and disclose material incentives.

- [ ] 13.1 **Optional sharing.** Offer sharing at a useful moment with a clear way to cancel. DONE WHEN declining sends no invitation, changes no preferences and lets the user continue.
- [ ] 13.2 **Safe links.** Check the link, preview and landing page as a signed-out visitor and an unintended recipient. DONE WHEN public details are accurate, no private data appears in the preview and restricted information still requires permission.
- [ ] 13.3 **User control.** Avoid automatic contact uploads or unrequested invitations. Review referral marketing rules before generating messages. DONE WHEN no contact data leaves the device before the user picks recipients, cancelling the share sends no data to a recipient and any invitation mechanism has documented approval for that channel.
- [ ] 13.4 **Reward rules.** Define qualifying actions, exclusions, redemption limits, refund handling and cost per valid referral. DONE WHEN tests cover self-referral, duplicate claims, reversal and the cap, and the owner has reviewed the expected cost.
- [ ] 13.5 **Incentive disclosure.** Show material rewards and conditions before a user shares an endorsement. DONE WHEN the generated message clearly discloses the incentive where required and the destination explains eligibility.

## Task 14 of 15: Paid acquisition

START: when evaluating or running paid campaigns.

GOAL: estimate value and control costs without assuming attributed results were caused by ads.

- [ ] 14.1 **Readiness.** Define the audience, desired outcome, tracking limits and evidence needed to justify spend. DONE WHEN the owner has a documented objective and a reason to test, scale, pause or avoid the campaign.
- [ ] 14.2 **Cost and contribution.** Compare acquisition cost per new customer with contribution per new customer. For both calculations use the same group and period. DONE WHEN the report states the currency, horizon, refunds, costs and denominator, separating observed values from forecasts and handling zero customers.
- [ ] 14.3 **Budget controls.** Review the authorised total, dates, platform spending rules, alerts and stop procedure without launching anything. DONE WHEN the owner can show how the campaign stays within the agreed exposure, including any daily overdelivery.
- [ ] 14.4 **Ad data.** Inspect pixels, audience exports, server uploads and custom targeting against provider rules and approved privacy choices. DONE WHEN synthetic sensitive data stays out of disallowed fields and refusal or opt-out prevents covered sharing across every path.
- [ ] 14.5 **Conversion adjustments.** Check the conversion event, order reference, value and currency after retries, refunds and cancellations. DONE WHEN one test order counts once and changes are reflected in the report or a documented reconciliation.
- [ ] 14.6 **Incremental results.** Separate outcomes credited by an attribution model from extra outcomes caused by a campaign. DONE WHEN causal estimates include a comparison design and uncertainty, while other results are labelled as attributed or descriptive.
- [ ] 14.7 **Ad accuracy.** Match each ad to the landing page and review material price, renewal, eligibility and availability conditions. DONE WHEN sample claims have evidence and a visitor sees the promised offer and its important terms before committing.

## Task 15 of 15: Regular review

START: when reports inform continuing decisions.

GOAL: turn trustworthy evidence into a decision and retire unnecessary collection carefully.

- [ ] 15.1 **Summary.** Show the primary measure, safeguards and relevant journey, retention and feedback findings together. DONE WHEN the authorised reader can find the period, definitions, freshness and known limitations without asking an analyst.
- [ ] 15.2 **Decision log.** At an agreed interval record changes, plausible explanations, evidence gaps and next actions. DONE WHEN the latest entry separates observation from interpretation and assigns an owner and review date.
- [ ] 15.3 **Follow-up.** Before a change record the expected outcome and review date. Compare observed outcomes and safeguards afterwards. DONE WHEN the owner records a decision to keep, adjust, reverse or gather more evidence and explains why.
- [ ] 15.4 **Retirement.** Review unused events, reports, stored data and integrations for dependencies and required retention. DONE WHEN the owner records a decision for each candidate, retired events stop at their source and dependent reports still work.
