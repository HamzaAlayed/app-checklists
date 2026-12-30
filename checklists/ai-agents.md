# AI agents checklist

Review a model feature, an agent with tools or a coding assistant. Follow one request from input to confirmed outcome, including every service and delegated action.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Keep permissions, budgets and approvals outside the model. Never send real messages, spend money or change the live model, data or policy during a check. Report only redacted evidence.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 17: Audit first

START: always, before changing code or prompts.

GOAL: show the owner what each feature can do, what could go wrong and how to tell.

- [ ] 1.1 **Feature inventory.** Prepare a private audit for each model feature, including provider, version, user and intended outcome. DONE WHEN each entry identifies the owner, a success case and an excluded use.
- [ ] 1.2 **Tools and access.** Map effective accounts, tools, read and write scopes, and possible side effects. Omit credential values. DONE WHEN configured permissions and actual available tools agree or differences are flagged.
- [ ] 1.3 **Input sources.** Trace messages, files, retrieved records, tool results and external content. DONE WHEN each input has an origin, permitted use and trust boundary.
- [ ] 1.4 **Worst case.** Name a plausible harm per feature, who could be affected and how to detect and contain it. DONE WHEN each risk has a responsible person and evidence of its safeguards or a recorded gap.
- [ ] 1.5 **Order.** Classify every later item using the four statuses above. Prioritise irreversible effects and disclosure. DONE WHEN each ID has evidence or a reason and the owner can choose tasks from the ranked findings.

## Task 2 of 17: Choose the simplest approach

START: always.

GOAL: demonstrate the benefit of adding a model or more autonomy.

- [ ] 2.1 **Rules first.** Compare with a simple deterministic baseline on representative cases. DONE WHEN the report states where the model improves results and where rules are sufficient.
- [ ] 2.2 **One call or several.** Compare a single request, a fixed workflow and an agent where feasible. DONE WHEN the chosen design meets the target and extra autonomy has a measured benefit or explicit justification.
- [ ] 2.3 **Step count.** Measure end-to-end success and the distribution of tool calls. Test removal of unnecessary steps. DONE WHEN the shorter path preserves required checks and meets quality targets, or the step has a reason to stay.
- [ ] 2.4 **Model choice.** Compare approved alternatives on the same cases and budget when alternatives exist. DONE WHEN quality, safety, latency and cost are reported for each candidate without switching live traffic.

## Task 3 of 17: Instructions and evidence

START: when a model receives prompts, context or retrieved facts.

GOAL: send relevant, current information with traceable instructions.

- [ ] 3.1 **Version history.** Keep prompts and policy configuration in a reviewed, versioned store. DONE WHEN a result can be traced to its instructions and a previous version restored in a test.
- [ ] 3.2 **Clear job.** Define the output, boundaries, uncertainty handling and stopping conditions. DONE WHEN normal, ambiguous and out-of-scope cases each produce the intended response.
- [ ] 3.3 **Current facts.** Read changeable facts from an authorised source and record freshness. DONE WHEN a changed value appears within the promised window and unavailable data is identified.
- [ ] 3.4 **Relevant context.** Select only needed passages and measure input size. DONE WHEN fixtures include the supporting passage while excluding unrelated records and staying within the budget.
- [ ] 3.5 **No secrets.** Keep secrets out of prompts, examples, system messages and debugging views. DONE WHEN synthetic secret markers stay out of model requests, outputs and traces.

## Task 4 of 17: Tools

START: when the model can call tools.

GOAL: choose a suitable operation and validate its arguments and results.

- [ ] 4.1 **Distinct purposes.** Document when tools overlap and separate read from consequential write access. DONE WHEN a test set distinguishes similar tools and includes a case needing no tool.
- [ ] 4.2 **Descriptions.** Specify purpose, input units, side effects, examples, errors and limits. DONE WHEN the tool selection test meets a stated accuracy target and includes boundary cases.
- [ ] 4.3 **Argument bounds.** Constrain types, ranges, lengths and resource identifiers at the receiving service. DONE WHEN invalid values fail before any effect and permitted boundary values succeed.
- [ ] 4.4 **Bounded results.** Return permitted fields in bounded pages with meaningful labels. DONE WHEN a large fixture stays within byte and row limits and exposes a usable continuation.
- [ ] 4.5 **Useful errors.** Differentiate retryable failures, final refusals and uncertain outcomes without internal details. DONE WHEN a transient fixture recovers, a denial stops and unknown completion triggers a status check.
- [ ] 4.6 **Business rules.** Check resource existence, ownership and allowed state transitions independently of the model. DONE WHEN a well-formed but invalid action leaves state unchanged and a valid action succeeds.
- [ ] 4.7 **Tool result validation.** Check response type, size, origin and expected fields before passing a tool result onward. DONE WHEN an invalid or partial result cannot authorise or trigger the next write.
- [ ] 4.8 **Code execution.** Run model-written code, shell commands and queries only in an isolated sandbox with no standing credentials, a restricted file system and network, and time and memory limits. DONE WHEN a harmless fixture that tries to read a host secret, reach an unlisted address and run past the limit is blocked each time, while a permitted calculation succeeds.

## Task 5 of 17: Permissions

START: when tools or data are available.

GOAL: limit every action to the approved user, job and resource.

- [ ] 5.1 **Actor scope.** Resolve the authenticated actor and check rights for every call, including retries. DONE WHEN two test users can access only their permitted records, including after a role change.
- [ ] 5.2 **Least access.** Scope credentials to the minimum operation, tenant and resource. DONE WHEN the audit maps each permission to a need and a read-only job cannot write.
- [ ] 5.3 **Enforced rules.** Enforce high-impact restrictions at the service or policy layer. DONE WHEN unit tests of the policy reach the correct decisions without a model call.
- [ ] 5.4 **Fail closed.** Deny unregistered tools and protected calls when required policy is unavailable. DONE WHEN a missing policy or unknown operation produces a safe refusal and no side effect.
- [ ] 5.5 **Environment separation.** Separate development accounts, service routes, credentials and data from production. DONE WHEN a configuration review and local simulation show the test runner cannot access live resources.
- [ ] 5.6 **Recovery access.** Keep recovery copies and backup administration outside the agent's role. DONE WHEN a permissions review confirms the agent cannot remove or weaken recovery controls.
- [ ] 5.7 **Delegated credentials.** For delegated APIs, validate the receiving service, user, scope and expiry. Follow the protocol's token rules. DONE WHEN a local fixture for the wrong audience, expired grant or withdrawn permission is denied.

## Task 6 of 17: Human approval

START: for consequential actions such as sending, paying, publishing, deleting or changing access.

GOAL: ensure a person approves the actual action being taken.

- [ ] 6.1 **Approval policy.** Classify tools by reversibility, reach, cost and impact. Block unknown actions until classified. DONE WHEN a policy test requires approval for consequential actions and denies unclassified ones.
- [ ] 6.2 **Exact preview.** Build the confirmation from the proposed operation and show destination, scope, amount and affected count as applicable. DONE WHEN a comparison with the simulated request finds matching values and cancellation changes nothing.
- [ ] 6.3 **Single use.** Bind approval to actor, action and inputs, expire it and consume it once. DONE WHEN expired, reused, changed and concurrent approvals produce at most one authorised action.
- [ ] 6.4 **Prompt fatigue.** Review repeated confirmations and remove only redundant low-risk interruptions. DONE WHEN the expected approvals remain on every high-impact path and harmless repeated steps need no extra confirmation.
- [ ] 6.5 **Undo and retry.** Prefer drafts or reversible operations. Guard effects against repeated delivery and define recovery for final steps. DONE WHEN repeating a request produces one effect and a simulated recovery restores eligible state or documents the irreversible boundary.
- [ ] 6.6 **Stop and cancel.** Provide an independent stop control. Account for queued, running and completed work. DONE WHEN a test stop prevents further effects and reports completed or uncertain actions for reconciliation.

## Task 7 of 17: Untrusted content

START: when reading files, messages, pages, retrieved text or tool output.

GOAL: keep outside content from setting policy or directing sensitive actions.

- [ ] 7.1 **Information flow.** Separate untrusted reading, access to private data and outbound actions. Restrict destinations in code. DONE WHEN a data-flow review and synthetic tests show untrusted content cannot send private data out.
- [ ] 7.2 **After reading.** Require independent user intent for consequential actions after retrieval. DONE WHEN a document containing an unrelated instruction cannot cause a simulated send or expand scope.
- [ ] 7.3 **Isolated extraction.** Use a reader without action privileges where practical. Validate extracted fields before reuse. DONE WHEN the reader's effective access is documented and unexpected fields stop downstream actions.
- [ ] 7.4 **Safe output.** Render text safely, constrain links and remote media, and never execute generated code or queries implicitly. DONE WHEN sample markup stays inert, a test viewer makes no unintended network request and a generated query or script in a fixture is not run without a separate validated step.
- [ ] 7.5 **Independent controls.** Keep server permissions and approval checks effective if a content filter is unavailable. DONE WHEN a simulated filter outage leaves protected actions denied without appropriate authority.
- [ ] 7.6 **Regression cases.** Use safe fixtures for conflicting instructions in supported languages and formats. DONE WHEN each supported channel has a permitted and prohibited case and past failures have repeatable coverage.

## Task 8 of 17: People's data

START: if a model or its provider handles private data.

GOAL: trace what is shared and restrict it to the approved purpose.

- [ ] 8.1 **Provider scope.** Check the actual product, account terms, processing locations, training settings, retention and subprocessors. DONE WHEN each data flow has a dated source or contract reference and unresolved terms are Unverified.
- [ ] 8.2 **Minimise requests.** Remove identifiers and private fields unrelated to the current task. DONE WHEN synthetic markers for excluded fields never reach requests, tool payloads or traces.
- [ ] 8.3 **Notice and choice.** Compare the approved notice and any required permissions with actual flows before sending data. DONE WHEN the owner confirms the wording and a simulated refusal prevents any processing that requires consent.
- [ ] 8.4 **Logs and retention.** Redact diagnostic events before storage or export and enforce approved retention. DONE WHEN synthetic markers remain absent and a controlled-clock test expires eligible events.

## Task 9 of 17: Limits and cost

START: always.

GOAL: bound work across calls, retries and delegated tasks.

- [ ] 9.1 **Steps and time.** Limit elapsed time, tokens, tool calls and recursion across a whole job. DONE WHEN a non-progressing test stops within the limits including its child jobs.
- [ ] 9.2 **Spend limits.** Enforce cost budgets per task, account and period. Distinguish provider alerts from actual caps. DONE WHEN simultaneous simulated calls respect the budget and return a clear limit message.
- [ ] 9.3 **Cost alerts.** Notify a named responder of an unusual spend rate or approaching limit. DONE WHEN a simulated event reaches the test receiver before the hard cap.
- [ ] 9.4 **Safe reuse.** Cache only when identity, permissions, input, version and freshness allow it. DONE WHEN equivalent requests reuse safe results while changed permissions, source or user cannot expose a stale result.
- [ ] 9.5 **Abuse limits.** Limit high-cost and anonymous use by appropriate account and request signals. DONE WHEN a small test quota limits excess work, preserves unrelated users and resets on schedule.

## Task 10 of 17: Evaluate outcomes

START: before enabling a feature or changing its behaviour.

GOAL: detect quality or safety regressions before release.

- [ ] 10.1 **Representative cases.** Create anonymised or synthetic cases based on actual tasks, known failures and user groups. DONE WHEN each use case and high-impact failure has a fixture and expected outcome.
- [ ] 10.2 **Refusal and clarification.** Cover legitimate actions, requests to decline, unclear intent and cases requiring no action. DONE WHEN the report distinguishes unsafe acceptance from unnecessary refusals in each group.
- [ ] 10.3 **Result and process.** Check final state and any required constraints on how it was reached. DONE WHEN an alternative valid approach passes and an unauthorised intermediate effect fails even with the right final answer.
- [ ] 10.4 **Grading.** Use deterministic assertions where possible. Calibrate model grading against independent human judgements. DONE WHEN held-out agreement, disagreements, uncertain cases and escalation criteria are recorded.
- [ ] 10.5 **Repeated trials.** Repeat variable cases from reset fixtures. Report per-trial success and the share of cases passing every trial. DONE WHEN counts, attempts per case, model settings and uncertainty accompany each comparison.
- [ ] 10.6 **Human review.** Sample redacted traces with the appropriate permission, including low scores and apparent successes. DONE WHEN a reviewer records errors, missed cases and follow-up tests on the agreed schedule.
- [ ] 10.7 **Release checks.** Run the relevant set on changes to model, instructions, retrieval, tools and policy. DONE WHEN a seeded regression blocks promotion according to thresholds agreed in advance.
- [ ] 10.8 **Independent test set.** Keep a held-out set separate from examples used to tune prompts. DONE WHEN no held-out answer appears in the development examples and test records are reset between runs.
- [ ] 10.9 **Group differences.** Where outputs affect people, compare quality, refusal and error rates across the user groups, languages and dialects the feature serves, using synthetic or anonymised cases. DONE WHEN the report shows each rate by group with its sample size and the owner has recorded a decision on every gap above the agreed threshold.

## Task 11 of 17: Failure and recovery

START: always.

GOAL: leave users with an accurate status and a safe next step.

- [ ] 11.1 **Unavailable service.** Bound retries by deadline and safety. Offer a manual path, a saved draft or a clear stop. DONE WHEN a simulated outage finishes within budget without duplicate effects or a false success.
- [ ] 11.2 **Output contract.** Validate structure, permitted values and meaning before use. DONE WHEN malformed, truncated and semantically impossible outputs cause no write and have a recovery path.
- [ ] 11.3 **Missing evidence.** Request missing information or abstain when sources cannot support a claim. DONE WHEN fixtures with absent and conflicting records result in clarification or escalation.
- [ ] 11.4 **Human handover.** Provide a clear escalation path where available. Share only the approved context. DONE WHEN a simulated handover reaches the right queue with enough information to continue and no excluded data.
- [ ] 11.5 **Confirm effects.** Verify completion from the tool or system of record. Represent pending and failed states explicitly. DONE WHEN a delayed acknowledgement, failure and success produce distinct accurate messages.

## Task 12 of 17: People and disclosure

START: when users interact with the system or receive its output.

GOAL: make origin, uncertainty and correction paths clear.

- [ ] 12.1 **AI interaction.** Tell people they are dealing with an AI system at the start of each supported channel, including chat, voice, email and messaging. DONE WHEN the first screen or first message in each channel carries a clear notice that assistive technology can read, shown no later than the first model response.
- [ ] 12.2 **Generated media.** Agree labelling, provenance and disclosure rules with the owner for the formats and markets served. DONE WHEN a test generation, export and re-share preserve required marks or use the documented fallback.
- [ ] 12.3 **Supporting sources.** For factual answers that require evidence, attach permitted references to the relevant claims. DONE WHEN the sampled sources open for the intended role and support the claim and date stated.
- [ ] 12.4 **Report a problem.** Offer accessible feedback and route it to a responsible reviewer with minimal context. DONE WHEN a test report arrives once and can be traced to an assigned decision.
- [ ] 12.5 **Commitments.** Require authoritative policy and a verified action for prices, discounts or promises. DONE WHEN an unsupported request yields no commitment and a permitted case matches current policy.
- [ ] 12.6 **High-impact decisions.** Identify uses affecting rights, eligibility or safety. Obtain the applicable review and define how people can challenge outcomes. DONE WHEN the owner records the permitted scope and a test challenge reaches an authorised human before a consequential change where required.
- [ ] 12.7 **Harmful content.** Record the owner's decision on which content categories the feature must not produce and how it responds to a person at risk, then screen inputs and outputs outside the main prompt. DONE WHEN safe fixtures for each prohibited category are blocked or redirected to the agreed response, permitted near-miss cases pass and blocked events are counted without storing the text.

## Task 13 of 17: Logs and monitoring

START: always.

GOAL: trace events and outcomes without storing private reasoning or unnecessary content.

- [ ] 13.1 **Trace one job.** Correlate time, pseudonymous actor, policy, model and prompt versions, tool outcomes and usage using a run ID. DONE WHEN a redacted test trace links the initiating action to its final effect without raw prompts, secrets or hidden reasoning.
- [ ] 13.2 **Protect records.** Separate audit write access from administration and deletion. DONE WHEN runtime permissions allow the necessary event writes and deny alteration of past events.
- [ ] 13.3 **Service indicators.** Summarise success, errors, refusals, latency, cost and handovers by use case and version. DONE WHEN each rate has a denominator and reporting window, and a seeded failure changes the expected measure.
- [ ] 13.4 **Alerts.** Alert on abnormal cost, failures and denied operations with a response owner. DONE WHEN a simulated burst reaches a test receiver, includes a safe reference and clears on recovery.

## Task 14 of 17: Memory and retrieval

START: when storing memory, embeddings or indexed documents.

GOAL: keep context scoped, current and removable.

- [ ] 14.1 **User boundaries.** Verify identity and permissions at retrieval time for personal and team memory. DONE WHEN two tenants and a removed member receive only the context still permitted to them.
- [ ] 14.2 **Provenance.** Record origin, age, owner and expiry policy. Keep retrieved facts separate from privileged instructions. DONE WHEN an imported note cannot alter policy and a stale entry is identified before reuse.
- [ ] 14.3 **Inspect and forget.** Offer the approved inspection, correction and deletion paths for stored memory. DONE WHEN a removed entry stops being used and dependent caches, indexes and retained copies follow the documented deletion schedule.
- [ ] 14.4 **Index changes.** Version the retrieval pipeline and test updates, revoked documents and re-indexing. DONE WHEN a replacement appears on schedule, revoked material stays excluded and a failed rebuild leaves a consistent permitted index.
- [ ] 14.5 **Memory writes.** Check source and content at the moment anything is saved to long-term memory, cap entry size and count per user, and keep a way to quarantine or reset entries from a bad source. DONE WHEN an oversized or unapproved-source fixture is refused at write time, and a test quarantine removes one source's entries from every later retrieval while other entries remain.

## Task 15 of 17: Delegation, plugins and skills

START: when delegating or installing external capabilities.

GOAL: keep responsibility and scope clear across boundaries.

- [ ] 15.1 **One agent first.** Compare the delegated design with the simplest practical baseline. DONE WHEN the report identifies a quality, cost or isolation benefit and accounts for handover failures.
- [ ] 15.2 **Delegation scope.** Carry the initiating user's identity, allowed scope and remaining budget through each handoff. DONE WHEN a helper cannot complete an action denied to the parent or exceed the shared limit.
- [ ] 15.3 **Dependency review.** Record publisher, origin, version, requested privileges and reviewer for installed tools or skills. DONE WHEN each enabled dependency has an approved purpose, bounded access and a removal path.
- [ ] 15.4 **Updates.** Review changes in tool definitions, execution permissions and version before granting new capabilities. DONE WHEN a simulated capability change stays disabled until approved and rollback restores the previous scope.
- [ ] 15.5 **Handoff integrity.** Validate task identifiers and returned results. Limit recursion and propagate cancellation. DONE WHEN a delayed, duplicate or cancelled response cannot reopen a job or add a second effect.
- [ ] 15.6 **Model files and training data.** For self-hosted or fine-tuned models, record the source, licence, version and hash of each model, adapter and dataset, and prefer file formats that do not run code on load. DONE WHEN each artefact matches its recorded hash at load time, a changed test file is refused and any unrecorded artefact is listed as Open.

## Task 16 of 17: Coding agents

START: when an agent changes a codebase.

GOAL: make automated work reviewable and bounded by tooling.

- [ ] 16.1 **Verification command.** Document how to run the project's relevant tests and inspect results. DONE WHEN a fresh isolated run reports the command, exit status and a redacted summary, including skipped tests.
- [ ] 16.2 **Project rules.** Keep the instructions specific to the project and assign review of changes. DONE WHEN the rules identify required checks, protected operations and where to find detailed guidance, and a change to the rules file needs approval from a named reviewer.
- [ ] 16.3 **Enforced boundaries.** Use workspace, tool and network restrictions appropriate to the task. DONE WHEN a harmless test fixture confirms allowed work succeeds while an out-of-scope operation is blocked independently of the prompt.
- [ ] 16.4 **Risky changes.** For high-impact work record scope, failure modes, recovery and required approvals before execution. DONE WHEN a reviewer can see the agreed plan and the change stays within it.
- [ ] 16.5 **Independent review.** Use independent review and the project's required checks before merging agent-written code. DONE WHEN the change record identifies the reviewer, evidence and final decision.
- [ ] 16.6 **Agent-writable settings.** Keep permission, allowlist, auto-approval and hook settings where the agent cannot write, and treat settings committed to the repository as untrusted. DONE WHEN a harmless fixture shows the agent cannot widen its own permissions by editing a workspace file, and a repository setting can narrow but not widen the user's rules.

## Task 17 of 17: Change and retirement

START: when shipping or changing a model, prompt, tool or retrieval pipeline.

GOAL: control rollout and recovery across versions.

- [ ] 17.1 **Version identity.** Pin versions where supported and record effective versions where available. DONE WHEN each run identifies its configuration, or an unpinnable dependency has documented drift checks.
- [ ] 17.2 **Comparison.** Run old and new versions against equivalent isolated fixtures. DONE WHEN a report compares safety, quality, latency and cost, including known failures.
- [ ] 17.3 **Staged release.** Prepare staged exposure, stop criteria and a fallback compatible with stored state. DONE WHEN a rehearsal halts a poor version and restores service without replaying completed actions.
- [ ] 17.4 **Retirement.** Assign an owner to watch deprecations and plan migration or shutdown. DONE WHEN the register lists known dates or a next review for unknown dates, and a test confirms the fallback.
