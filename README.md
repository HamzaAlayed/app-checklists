# App checklists

Checklists for websites and web apps, written so that a coding agent such as Claude Code can work through them.

| Checklist | What it covers | Size |
| --- | --- | --- |
| [UI/UX](checklists/ui-ux.md) | The main path, sign-in, forms, empty and error screens, menus, reading, accessibility, speed, checkout, privacy, Arabic and other languages | 105 items in 14 tasks |
| [Security](checklists/security.md) | Who may do what, accounts, sessions, uploads, webhooks, payments, limits, headers, secrets, server and backups, packages, AI tools, logs, the owner's own accounts | 102 items in 16 tasks |
| [Performance](checklists/performance.md) | Measuring, the first view, pictures, fonts, scripts, presses, caches, the database, jobs, other services, signed-in screens, growth, the server, budgets and alerts | 81 items in 14 tasks |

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
- `sources/` holds the reason and the source of each item, with the same numbers. See [UI/UX](sources/ui-ux.md), [security](sources/security.md) and [performance](sources/performance.md).

## Licence

[MIT](LICENSE). Use it, change it and share it, and keep the copyright notice.
