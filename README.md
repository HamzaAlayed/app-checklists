# App checklists

Checklists for websites and web apps, written so that a coding agent such as Claude Code can work through them.

| Checklist | What it covers | Size |
| --- | --- | --- |
| [UI/UX](checklists/ui-ux.md) | The main path, sign-in, forms, empty and error screens, menus, reading, accessibility, speed, checkout, privacy, Arabic and other languages | 105 items in 14 tasks |
| [Security](checklists/security.md) | Who may do what, accounts, sessions, uploads, webhooks, payments, limits, headers, secrets, server and backups, packages, AI tools, logs, the owner's own accounts | 102 items in 16 tasks |
| [Performance](checklists/performance.md) | Measuring, the first view, pictures, fonts, scripts, presses, caches, the database, jobs, other services, signed-in screens, growth, the server, budgets and alerts | 81 items in 14 tasks |
| [SEO and AI answers](checklists/seo.md) | Being found, addresses, titles, content worth naming, pages made from data, languages, structured data, AI crawlers, shared links, local business | 71 items in 15 tasks |
| [AI agents](checklists/ai-agents.md) | Whether you need one, instructions, tools, rights, a person's yes, text from strangers, private data, cost limits, tests, logs, coding agents | 84 items in 17 tasks |
| [Launch](checklists/launch.md) | The main path as a stranger, domain, mail, backups, watching, load, going back, trust pages, first users, the day and the week after | 69 items in 15 tasks |
| [Tests and releases](checklists/tests-releases.md) | What to test first, tests that fail for no reason, browser tests, code from AI, database changes, releases, the way back | 75 items in 17 tasks |
| [Analytics and growth](checklists/analytics-growth.md) | The few numbers that matter, events, privacy, the way to the first result, coming back, asking people, tests with two versions, ads | 67 items in 15 tasks |
| [Payments and subscriptions](checklists/payments.md) | Prices, checkout, messages from the payment company, access, failed payments, trials, cancelling, refunds, receipts, misuse | 74 items in 15 tasks |
| [Privacy and legal pages](checklists/privacy-legal.md) | A map of the data, privacy and terms pages, cookies, requests, deleting, other companies, AI, leaks. Not legal advice | 77 items in 16 tasks |

More will be added.

## How to use one

1. Copy the checklist file into your project, or paste its text into Claude Code.
2. Ask: "Follow this checklist. Start with task 1."
3. Task 1 changes no code. It writes a short audit that marks each item as applies, already done, or doesn't apply.
4. Read the audit and say which tasks to do. Each task becomes one pull request, and nothing is merged without your word.

No project needs every item. Skip what doesn't fit.

## How a checklist is built

- Each item names the place, the change, and a "DONE WHEN" test that shows whether it is finished.
- `checklists/` holds the files to hand to the agent.
- `sources/` holds the reason and the source of each item, with the same numbers. See [UI/UX](sources/ui-ux.md), [security](sources/security.md), [performance](sources/performance.md), [SEO and AI answers](sources/seo.md), [AI agents](sources/ai-agents.md), [launch](sources/launch.md), [tests and releases](sources/tests-releases.md), [analytics and growth](sources/analytics-growth.md), [payments](sources/payments.md) and [privacy and legal pages](sources/privacy-legal.md).

## Licence

[MIT](LICENSE). Use it, change it and share it, and keep the copyright notice.
