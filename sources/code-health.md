# Code health and maintenance checklist – reasons and sources

Find the same item number in the [Code health and maintenance checklist](../checklists/code-health.md). OpenSSF criteria were written for open source projects, the Google chapters describe one large company and CWE entries describe weaknesses, so read them as reasons, not rules. Tool pages for ESLint, PHPStan, TypeScript, Python and Go are examples. Confirm how the project's own tools behave. Support dates change, so none is copied here. Read the vendor's page on the day of the audit.

## 1. Map the code

- **1.1 Inventory.** Third-party code copied into a project tends to go out of date quickly, so find it before checking anything else. [GOV.UK Service Manual, managing software dependencies](https://www.gov.uk/service-manual/technology/managing-software-dependencies) · [GitHub, marking generated files](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)
- **1.2 Change history.** A Microsoft Research case study found that relative measures of code churn were highly predictive of defect density. [Microsoft Research, code churn and defect density](https://www.microsoft.com/en-us/research/publication/use-of-relative-code-churn-measures-to-predict-system-defect-density/)
- **1.3 Existing checks.** Project choice. Later items build on the tools that already run, so record them before proposing new ones. [OpenSSF Scorecard, checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)
- **1.4 Priorities.** Ranking is a project decision. Unmaintained components come first because they make significant bugs and vulnerabilities difficult or impossible to fix. [CWE-1104, unmaintained third-party components](https://cwe.mitre.org/data/definitions/1104.html)

## 2. Set-up and documentation

- **2.1 Fresh start.** Declaring every dependency simplifies set-up for developers new to the app. OpenSSF's silver criteria ask open source projects for a quick way to install everything needed to make changes. [Twelve-Factor App, dependencies](https://12factor.net/dependencies) · [OpenSSF Best Practices, silver criteria](https://www.bestpractices.dev/en/criteria/1)
- **2.2 Settings reference.** Placeholder values in a committed example file show other developers which settings the app needs to run. [Laravel, configuration](https://laravel.com/docs/configuration) · [Twelve-Factor App, config](https://12factor.net/config)
- **2.3 Architecture notes.** OpenSSF's silver criteria ask open source projects to document their architecture, also called the high-level design. [OpenSSF Best Practices, silver criteria](https://www.bestpractices.dev/en/criteria/1)
- **2.4 Decision records.** As a project ages, the reasoning behind its decisions becomes hard to keep track of unless it is written down. [The GDS Way, documenting architecture decisions](https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html)
- **2.5 Routine tasks.** A how-to guide helps the reader get a job done correctly and safely. [Diátaxis, how-to guides](https://diataxis.fr/how-to-guides/)
- **2.6 Stale documents.** Documents without owners become stale and difficult to maintain. [Software Engineering at Google, documentation](https://abseil.io/resources/swe-book/html/ch10.html) · [OpenSSF Best Practices, silver criteria](https://www.bestpractices.dev/en/criteria/1)

## 3. Automated checks

- **3.1 Formatter.** Pointing out formatting errors is not a good use of a human reviewer's time, and an automatic formatter ends debates over style. [Software Engineering at Google, static analysis](https://abseil.io/resources/swe-book/html/ch20.html) · [Prettier, why Prettier](https://prettier.io/docs/why-prettier)
- **3.2 Lint rules.** In ESLint a rule set to warn does not affect the exit code, and a rule set to error makes the exit code 1. Check the same point in the project's own linter. [ESLint, configure rules](https://eslint.org/docs/latest/use/configure/rules) · [OpenSSF Best Practices, passing criteria](https://www.bestpractices.dev/en/criteria/0)
- **3.3 Static analysis.** Analysers have strictness settings. A stricter setting gives stronger guarantees of correctness, and a project can start low and raise it. [TypeScript, strict](https://www.typescriptlang.org/tsconfig/strict.html) · [PHPStan, rule levels](https://phpstan.org/user-guide/rule-levels)
- **3.4 Suppressions.** PHPStan reports ignored errors that no longer occur so that the pattern can be removed. ESLint lets a disable comment carry a description of why it is needed. [PHPStan, ignoring errors](https://phpstan.org/user-guide/ignoring-errors) · [ESLint, configure rules](https://eslint.org/docs/latest/use/configure/rules)
- **3.5 Warnings.** Python ignores deprecation warnings by default unless code in the main script triggers them, so they stay unseen until switched on. [Python, warnings](https://docs.python.org/3/library/warnings.html) · [OpenSSF Best Practices, passing criteria](https://www.bestpractices.dev/en/criteria/0)
- **3.6 Markup and styles.** The HTML standard encourages authors to use conformance checkers to catch common mistakes. [WHATWG, HTML introduction](https://html.spec.whatwg.org/multipage/introduction.html) · [Nu Html Checker](https://validator.github.io/validator/) · [Stylelint](https://stylelint.io/)

## 4. Structure and readability

- **4.1 Boundaries.** Circular dependencies between modules make the product harder to maintain because it is not modular enough. [CWE-1047, modules with circular dependencies](https://cwe.mitre.org/data/definitions/1047.html)
- **4.2 Large units.** Code is too complex when readers cannot understand it quickly, or when developers are likely to introduce bugs as they change it. [Google, what to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) · [CWE-1121, excessive cyclomatic complexity](https://cwe.mitre.org/data/definitions/1121.html)
- **4.3 Duplication.** With two copies of the same code, a fix made in one copy can be forgotten in the other. [CWE-1041, use of redundant code](https://cwe.mitre.org/data/definitions/1041.html)
- **4.4 Unused code.** Code that can never run points to problems in the source that need fixing. The Google book treats code as a liability, not an asset. [CWE-561, dead code](https://cwe.mitre.org/data/definitions/561.html) · [Software Engineering at Google, deprecation](https://abseil.io/resources/swe-book/html/ch15.html)
- **4.5 Error handling.** An ignored error can leave the system in an unexpected state, and an empty exception block can stop the product running reliably. [CWE-390, error detected without action](https://cwe.mitre.org/data/definitions/390.html) · [CWE-1069, empty exception block](https://cwe.mitre.org/data/definitions/1069.html)
- **4.6 Names and conventions.** Consistency lets an engineer start work fairly quickly in an unfamiliar part of the code. [Software Engineering at Google, style guides and rules](https://abseil.io/resources/swe-book/html/ch08.html) · [CWE-1099, inconsistent naming conventions](https://cwe.mitre.org/data/definitions/1099.html)

## 5. Dependencies and platform

- **5.1 Support dates.** When a release series is no longer supported, dealing with its bugs and security issues becomes your own responsibility. These vendor pages are examples of where to read the current dates. [Ruby on Rails, maintenance policy](https://rubyonrails.org/maintenance) · [Laravel, support policy](https://laravel.com/docs/releases) · [Symfony, releases](https://symfony.com/releases) · [Django, supported versions](https://www.djangoproject.com/download/)
- **5.2 Update backlog.** The GDS Way says to update dependencies frequently rather than in big batches. Out-of-date dependencies leave a project vulnerable to known flaws. [The GDS Way, third-party dependencies](https://gds-way.digital.cabinet-office.gov.uk/standards/tracking-dependencies.html) · [OpenSSF Scorecard, checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md) · [GitHub, Dependabot version updates](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-version-updates)
- **5.3 Unused and duplicate packages.** Fewer dependencies leave fewer things to monitor. [The GDS Way, third-party dependencies](https://gds-way.digital.cabinet-office.gov.uk/standards/tracking-dependencies.html)
- **5.4 Licences.** Not every open source licence allows copying code into a project, and some require your code to carry the same licence. Others, such as Apache 2.0, require a copy of the licence to go to recipients. Which licences to accept is a decision for the owner and their adviser. [GOV.UK Service Manual, managing software dependencies](https://www.gov.uk/service-manual/technology/managing-software-dependencies) · [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) · [SPDX, licence list](https://spdx.org/licenses/) · [Open Source Initiative, licences](https://opensource.org/licenses)
- **5.5 Deprecated calls.** Use of deprecated or obsolete functions suggests the code has not been actively reviewed or maintained. [CWE-477, use of obsolete function](https://cwe.mitre.org/data/definitions/477.html) · [OpenSSF Best Practices, silver criteria](https://www.bestpractices.dev/en/criteria/1) · [Node.js, deprecated APIs](https://nodejs.org/api/deprecations.html)
- **5.6 Forks and patches.** A forked copy takes time and effort to keep in step with upstream, so it can quickly go out of date. [GOV.UK Service Manual, managing software dependencies](https://www.gov.uk/service-manual/technology/managing-software-dependencies)

## 6. Ownership and knowledge

- **6.1 Code owners.** GitHub skips any CODEOWNERS line with invalid syntax, and each owner must have write permission to the repository. [GitHub, about code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- **6.2 Single points of knowledge.** OpenSSF's silver criteria say an open source project should have a bus factor of two or more. [OpenSSF Best Practices, silver criteria](https://www.bestpractices.dev/en/criteria/1)
- **6.3 Debt register.** Google's C++ style guide asks each TODO to name the bug, person or issue with the best context about the problem. [Google, C++ style guide](https://google.github.io/styleguide/cppguide.html)
- **6.4 Generated code.** Go uses a standard comment line to tell people and tools that a file is generated. GitHub can hide marked generated files in diffs by default. [Go, the go command](https://pkg.go.dev/cmd/go) · [GitHub, marking generated files](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)
- **6.5 Scripts.** Twelve-factor says admin code must ship with the application code to avoid synchronisation issues. [Twelve-Factor App, admin processes](https://12factor.net/admin-processes)

## 7. Keep it healthy

- **7.1 Trend.** Project choice. One audit shows a state, not a direction. A few dated numbers show which way the code is moving.
- **7.2 Ratchet.** A baseline hides existing errors so that only violations in new and changed code are reported. [PHPStan, the baseline](https://phpstan.org/user-guide/baseline) · [ESLint, bulk suppressions](https://eslint.org/docs/latest/use/suppressions) · [Software Engineering at Google, static analysis](https://abseil.io/resources/swe-book/html/ch20.html)
- **7.3 Upkeep time.** Project choice. How much time to set aside is the owner's decision. Small, frequent updates are easier to test than large batches. [The GDS Way, third-party dependencies](https://gds-way.digital.cabinet-office.gov.uk/standards/tracking-dependencies.html)
- **7.4 Close the audit.** Project choice. A dated record with its revision lets the next audit start from evidence instead of memory.
