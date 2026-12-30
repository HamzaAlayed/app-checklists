# Code health and maintenance checklist

Use for a repository that people or coding agents have to keep changing. Check that the code can be set up, understood, checked by machines and kept on supported versions.

## How to work

1. Start with task 1. Produce only the audit. Give the owner up to three priority findings, then the full table. Wait for their choice of tasks before making changes.
2. Read the project's rules in `CLAUDE.md`, `AGENTS.md` and its docs first. Note any conflict with this list and follow the project's rules. Each task's START line tells you when it applies.
3. Record each later item by number, location, status, evidence or reason, and next step. Use one status per item. A confirmed failure takes priority over missing evidence. Include the date, revision and environment so someone can repeat the checks.
4. For each approved implementation task, open one pull request. Repeat the relevant DONE WHEN checks and update the audit. Tick only Verified items. Keep owner-only and untested work visible in the audit. Don't merge or deploy without the owner's approval.
5. Use an isolated test copy, synthetic data and simulated external services. Keep secrets and personal data out of reports. Ask before adding a package, service, tracking or cost.
6. Run formatters, linters and analysers in check mode during the audit. Never reformat the whole tree, update packages in bulk, delete code or rewrite history. Where a tool is missing, record the gap for the owner instead of installing one. Put scratch fixtures on a throwaway branch and remove them afterwards.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 7: Map the code

START: always, before changing code.

GOAL: know what the code contains, which parts change most and what to check first.

- [ ] 1.1 **Inventory.** Prepare a code health audit listing each language, framework and entry point with a rough size. Mark generated code and third-party code copied into the repository separately from hand-written code. DONE WHEN every top-level folder is classed as hand-written, generated, copied-in or data, and the line counts by class add up to the repository total.
- [ ] 1.2 **Change history.** From version control, list the files changed most often over a stated period, such as the past year, and the files most often touched by bug-fix commits. Record a shallow or imported history as a gap. DONE WHEN the audit shows both ranked lists with the command, period and counts, and a second run on the same revision reproduces them.
- [ ] 1.3 **Existing checks.** Record which formatters, linters, type checkers, analysers and update tools are configured, and where each one runs: editor, commit hook, CI or nowhere. DONE WHEN each tool has a row naming its version, configuration file, command, covered paths and the exit status of one run on this revision.
- [ ] 1.4 **Priorities.** Classify every later item and rank unsupported frameworks and critical code with no owner first. DONE WHEN each number has evidence or a reason and the owner receives a prioritised list.

## Task 2 of 7: Set-up and documentation

START: always.

GOAL: let a new person or agent run the app and learn how it works without asking the author.

- [ ] 2.1 **Fresh start.** Follow the README, and nothing else, in a clean container or machine until the app serves a page with sample data. Note every step you had to guess. DONE WHEN the written steps alone take a clean checkout to a working page that shows seeded sample records, and the audit lists each missing or wrong step.
- [ ] 2.2 **Settings reference.** Compare the settings the code reads with the committed example file or settings reference. Give every required setting a name, a purpose and a safe example value. DONE WHEN a two-way comparison finds no setting that the code reads but the reference omits, and no listed setting that nothing reads.
- [ ] 2.3 **Architecture notes.** Look for a short map of the components, data stores, background jobs and outside services, and compare it with the code. DONE WHEN everything named in the map exists in the code or configuration, and every data store, queue and outside service the code connects to appears in the map.
- [ ] 2.4 **Decision records.** List the significant technical choices, such as the framework, the data store and the hosting model. Check that each has a dated note in version control giving the context, the decision and its consequences. Ask the owner where no reason is written. Don't invent one. DONE WHEN each listed choice links to a note with those three parts, and each missing reason is recorded as a question for the owner.
- [ ] 2.5 **Routine tasks.** List the jobs a maintainer repeats, such as adding a migration, running a worker, adding a translation or adding a scheduled job. Check that each has written steps. DONE WHEN someone who did not write the steps completes each listed job in the test copy by following them alone.
- [ ] 2.6 **Stale documents.** Take a stated sample of the commands, file paths and links in the README and developer documents, and try each one. DONE WHEN every sampled command runs and every sampled path and link resolves on this revision, or the stale text is corrected or removed.

## Task 3 of 7: Automated checks

START: for each language in the code.

GOAL: let machines catch style, type and markup mistakes before a person reviews.

- [ ] 3.1 **Formatter.** Check that each language has one formatter with one committed configuration and a pinned version, and that editors and commit hooks use the same one. DONE WHEN the formatter's check mode exits zero on a clean checkout, and exits non-zero and names the file when a badly formatted scratch file is added.
- [ ] 3.2 **Lint rules.** Check that the rule set is committed. Rules that catch real defects, such as unused variables, unreachable code and unsafe comparisons, should fail the run instead of only warning. DONE WHEN a scratch file with one such defect makes the lint command exit non-zero, and the audit lists each defect rule still set to warn or off with a reason.
- [ ] 3.3 **Static analysis.** Check that a type checker or static analyser covers all hand-written code, and record its strictness level. DONE WHEN the configuration shows the level and the included paths, a comparison with the inventory finds no hand-written folder left out without a reason, and a scratch file with a type error fails the run.
- [ ] 3.4 **Suppressions.** List every ignore comment, baseline entry, excluded path and disabled rule. Give each a reason, and turn on the tool's report of suppressions that no longer match anything. DONE WHEN the audit shows the count by tool and rule, every suppression has a written reason and an owner, and a scratch suppression that matches nothing is reported.
- [ ] 3.5 **Warnings.** Run the build, the tests and an app start with compiler, runtime and deprecation warnings switched on, and count them by kind. DONE WHEN the audit records the command and the counts, and a deprecation warning triggered on purpose in a scratch test appears in the output instead of being hidden.
- [ ] 3.6 **Markup and styles.** Where a checker exists for the template and stylesheet languages in use, run it on a rendered sample of each page template and on the source stylesheets. DONE WHEN each sample and stylesheet passes or every remaining error has a recorded reason, and a scratch page with an unclosed element and a duplicate ID fails.

## Task 4 of 7: Structure and readability

START: when the code has more than a handful of files.

GOAL: keep a change local and easy to follow.

- [ ] 4.1 **Boundaries.** Write down which modules or layers may depend on which, then map the real imports. DONE WHEN a dependency map generated from the code shows no cycle between modules, and every import against the stated direction is listed with the owner's decision.
- [ ] 4.2 **Large units.** List the longest files and functions and the most complex functions. Compare them with the change history from task 1. DONE WHEN the audit names each unit that is both among the largest or most complex and among the most often changed, with its size, complexity score, change count, whether tests cover it and a proposed next step.
- [ ] 4.3 **Duplication.** Search for business rules written more than once, such as a price calculation, a permission check, a date rule or a validation pattern repeated between server and browser. DONE WHEN each rule in the audit has one named source, every other copy calls it or is listed with a reason, and changing the rule once on a scratch branch changes every sampled place that shows or enforces it.
- [ ] 4.4 **Unused code.** Find routes nothing calls, files nothing imports, unused exports and settings, and blocks of commented-out code. Skip feature flags and unused styles, which other lists cover. Propose removals to the owner. Don't delete during the audit. DONE WHEN each candidate has evidence of no caller in code, configuration, templates, scheduled jobs and available request logs, and the owner's decision is recorded before removal.
- [ ] 4.5 **Error handling.** Search for empty catch blocks, ignored return values and errors that are caught but neither handled, recorded nor raised again. Check that the project states one convention for raising, recording and reporting errors. DONE WHEN each search result is fixed or listed with a reason, and a fault injected into a sampled operation in the test copy reaches both the error log and the caller.
- [ ] 4.6 **Names and conventions.** Compare the code with the project's written conventions and glossary. Look for one concept under several names and one name used for several concepts. Record missing conventions as a gap. DONE WHEN the audit lists each concept that has more than one name with the chosen term, and each departure from the written conventions in a stated sample of recently changed files.

## Task 5 of 7: Dependencies and platform

START: when the app uses packages, a framework or a language runtime.

GOAL: stay on supported versions with a small, known set of dependencies.

- [ ] 5.1 **Support dates.** List each framework and major library with the version in use. On the vendor's own page, look up whether that version still gets bug and security fixes and when that ends. Never state a support date from memory. Record the owner's decision on how far ahead to plan upgrades. DONE WHEN each row cites the vendor page and the day it was read, and every version that is past support, or leaves it within the owner's planning period, has a dated upgrade plan with an owner.
- [ ] 5.2 **Update backlog.** Run the package manager's outdated report, and list the open dependency update requests with their age. DONE WHEN the audit shows the version in use and the latest version of each direct dependency, the count and oldest age of open update requests, and the owner's decision for each dependency that is a major version or more behind.
- [ ] 5.3 **Unused and duplicate packages.** Compare the declared packages with what the code, build and configuration use. Look for several packages that do one job, such as two date libraries or two HTTP clients. DONE WHEN each declared package has a named use or is proposed for removal, each overlap has the owner's decision, and the app builds and its tests pass on a scratch branch with the proposed removals applied.
- [ ] 5.4 **Licences.** Produce a licence report for every direct and transitive dependency, including code copied into the repository. Record the owner's decision on which licences are allowed. Check that the notices those licences require ship with the app. DONE WHEN every dependency has a licence identifier or is flagged as unknown, each licence outside the allowed list is listed for the owner's decision, and the built app contains the notice for a sampled dependency whose licence requires one.
- [ ] 5.5 **Deprecated calls.** Find uses of functions, options and packages that their vendor has marked deprecated. Use the analyser, the warnings from task 3 and the package registry. DONE WHEN each use is listed with its replacement and, where the vendor states one, the version that removes it, and the same search reports a scratch call to a deprecated function.
- [ ] 5.6 **Forks and patches.** List the dependencies that are copied in, forked or patched locally. DONE WHEN each has an owner, the upstream version it came from, the reason it differs and written update steps, and a rehearsal on a scratch branch applies each local patch cleanly to a fresh copy of that upstream version.

## Task 6 of 7: Ownership and knowledge

START: always.

GOAL: give every part of the code someone responsible, with none resting on one person's memory.

- [ ] 6.1 **Code owners.** Check that each area of the code maps to a named person or team. Compare the ownership file with the current team. DONE WHEN the ownership file has no syntax error, every top-level area and critical path matches a rule, and no rule names a person or team that has left or lacks write access.
- [ ] 6.2 **Single points of knowledge.** From version control, count the distinct authors of each area over a stated period. Record the owner's decision on a second reviewer or written notes for each critical area with one author. DONE WHEN the audit lists the author count for each area, and each critical area with one author has a dated decision that names a second reviewer or links notes someone else has followed to make a change there in the test copy.
- [ ] 6.3 **Debt register.** Collect TODO, FIXME and HACK comments and known shortcuts into one list. DONE WHEN the count in the list matches a fresh search of the code, each entry has an owner and a decision to fix, schedule or accept, and each comment kept in the code names an issue or a person.
- [ ] 6.4 **Generated code.** Check that generated files are marked as generated, come from a documented command and are never edited by hand. DONE WHEN running the documented command on a clean checkout leaves no difference in version control, and each generated file carries a marker or matches a pattern that review tools recognise.
- [ ] 6.5 **Scripts.** List every script in the repository, including build, data and one-off scripts. Run each in the isolated test copy, using dry-run or help mode where it changes data. DONE WHEN each script runs against the current code and has a line saying what it does and when to use it, or is proposed to the owner for removal.

## Task 7 of 7: Keep it healthy

START: after the first audit.

GOAL: stop the measures from sliding back.

- [ ] 7.1 **Trend.** Choose a few numbers to track, such as analyser errors, suppressions, warnings, major versions behind and versions past support. Record them with the date and revision. DONE WHEN the same commands produce the numbers at two revisions, and the report shows the change between them, a named reviewer and the next review date.
- [ ] 7.2 **Ratchet.** Where existing problems are held in a baseline or suppression file, make the check fail when their number grows. DONE WHEN a scratch change that adds one new violation or one new suppression fails the check, and a change that fixes one passes and shrinks the stored baseline.
- [ ] 7.3 **Upkeep time.** Record the owner's decision on regular time for updates, deprecations and clean-up, and on who does the work. DONE WHEN a dated decision names the cadence, the people and the tracker, and the first upkeep entry in that tracker has an owner and a date.
- [ ] 7.4 **Close the audit.** Record results, owners and deferred items. DONE WHEN all applicable checks have evidence, the revision checked is stated, and unresolved items stay open or unverified before approval.
