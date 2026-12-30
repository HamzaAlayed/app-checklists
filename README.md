# App checklists

Choose one checklist for the part of your website or web app you want to review. Each file works on its own, whether you run the review yourself or use a coding agent such as Claude Code or Codex.

**23 checklists** · **243 tasks** · **1,462 items**

## Choose a starting point

- **Shipping a change** — Start with Tests and releases. Use Launch for go-live decisions and Reliability for service recovery.
- **Building a customer journey** — Start with UI/UX. Use Accessibility for WCAG criteria and Internationalisation for languages and regions.
- **Handling money or personal data** — Pair Payments with Privacy and legal pages, Security and Data integrity as appropriate.
- **Reviewing a service** — Choose HTTP APIs for client contracts, Performance for delays or Cost and resource use for spend.
- **Maintaining the code** — Start with Code health and maintenance. Use Tests and releases for merge checks and Security for dependency advisories.
- **Sharing accounts or hosting posts** — Use Teams, roles and organisation access for workspaces and User content and moderation where people post.
- **Staying in touch with users** — Use Support and help for requests and Notifications with Email delivery for messages. Add Installable and offline web apps when the app works without a connection.

Items include task 1, which sets up the audit. The audit rows column counts the remaining items, including any that do not apply.

| Checklist | What to review | Tasks | Items | Audit rows | Background |
| --- | --- | ---: | ---: | ---: | --- |
| [UI/UX](checklists/ui-ux.md) | Follow sign-up, purchase and recovery on phones and desktops | 14 | 117 | 112 | [Reasons and sources](sources/ui-ux.md) |
| [Security](checklists/security.md) | Protect accounts, access, files, secrets and infrastructure | 16 | 133 | 128 | [Reasons and sources](sources/security.md) |
| [Performance](checklists/performance.md) | Find delays and measure how a change affects a user journey | 14 | 95 | 88 | [Reasons and sources](sources/performance.md) |
| [SEO and AI answers](checklists/seo.md) | Check which public pages people and search services can find | 15 | 95 | 90 | [Reasons and sources](sources/seo.md) |
| [AI agents](checklists/ai-agents.md) | Constrain agent permissions, actions, spending and delegation | 17 | 96 | 91 | [Reasons and sources](sources/ai-agents.md) |
| [Launch](checklists/launch.md) | Decide whether to release, pause or roll back | 15 | 77 | 72 | [Reasons and sources](sources/launch.md) |
| [Tests and releases](checklists/tests-releases.md) | Test a change and verify the exact build that ships | 17 | 94 | 90 | [Reasons and sources](sources/tests-releases.md) |
| [Analytics and growth](checklists/analytics-growth.md) | Verify event data, retention metrics and experiments | 15 | 88 | 83 | [Reasons and sources](sources/analytics-growth.md) |
| [Payments and subscriptions](checklists/payments.md) | Follow orders, renewals, refunds and settlement | 15 | 91 | 86 | [Reasons and sources](sources/payments.md) |
| [Privacy and legal pages](checklists/privacy-legal.md) | Map personal data, user rights and obligations by market | 16 | 101 | 95 | [Reasons and sources](sources/privacy-legal.md) |
| [Accessibility](checklists/accessibility.md) | Evaluate complete web journeys against WCAG 2.2 A and AA | 8 | 63 | 60 | [Reasons and sources](sources/accessibility.md) |
| [HTTP APIs](checklists/api.md) | Review HTTP contracts, compatibility and safe retries | 7 | 36 | 33 | [Reasons and sources](sources/api.md) |
| [Data integrity and migrations](checklists/data-integrity.md) | Protect data through concurrent writes, imports and migrations | 6 | 32 | 29 | [Reasons and sources](sources/data-integrity.md) |
| [Reliability and incident response](checklists/reliability.md) | Detect outages, recover service and learn from incidents | 12 | 60 | 56 | [Reasons and sources](sources/reliability.md) |
| [Email delivery](checklists/email.md) | Check sender identity, delivery, bounces and unsubscribes | 5 | 25 | 22 | [Reasons and sources](sources/email.md) |
| [Internationalisation and localisation](checklists/internationalisation.md) | Support multiple languages, scripts and regions | 5 | 30 | 27 | [Reasons and sources](sources/internationalisation.md) |
| [Cost and resource use](checklists/cost-resources.md) | Track spending and limit waste across services | 5 | 24 | 21 | [Reasons and sources](sources/cost-resources.md) |
| [User content and moderation](checklists/user-content.md) | Check posting, safety tools, moderation and reporting duties | 7 | 32 | 28 | [Reasons and sources](sources/user-content.md) |
| [Installable and offline web apps](checklists/pwa-offline.md) | Check install, service worker updates, cached data and offline use | 6 | 33 | 29 | [Reasons and sources](sources/pwa-offline.md) |
| [Notifications by SMS, push and in-app](checklists/notifications.md) | Check texts, push and in-app notices from trigger to delivery | 6 | 29 | 26 | [Reasons and sources](sources/notifications.md) |
| [Code health and maintenance](checklists/code-health.md) | Check set-up, automated checks, structure and supported versions | 7 | 37 | 33 | [Reasons and sources](sources/code-health.md) |
| [Support and help](checklists/support.md) | Check help content, contact routes, safe account help and change notices | 7 | 32 | 28 | [Reasons and sources](sources/support.md) |
| [Teams, roles and organisation access](checklists/team-access.md) | Check invitations, roles, organisation sign-in, activity logs and staff access | 8 | 42 | 38 | [Reasons and sources](sources/team-access.md) |

## Start with an audit

Copy one file from `checklists/` into the project or paste it into your agent. For example, use this prompt.

> Follow task 1 only. Respect the project's rules. Give me up to three priority findings, then a table with one row for every later item. Include the build, date and environment, explain skipped checks and tell me what you couldn't verify. Stop before making changes.

Use an isolated environment and synthetic data. Redact private details. Keep sensitive findings outside version control and share them privately with the owner. When you need production evidence or a specialist's decision, identify the missing evidence and who can provide it.

## Read the results

Use one status per row. **Open** means a failure was observed, even if other tests remain. **Verified** needs evidence for the entire **DONE WHEN** criterion. Use **Unverified** when evidence is incomplete and **Doesn't apply** when you can explain why the condition is absent. Tick only verified checks.

Here are four example rows from a UI/UX audit.

| Item | Where | Status | Evidence or reason | Next step |
| --- | --- | --- | --- | --- |
| 4.4 | Sign-up form | Open | Focus stays on Save and the first error is silent. | Link errors to their fields and retest by keyboard and screen reader. |
| 5.3 | Save address | Verified | Progress appeared immediately. Two quick presses saved one address. Retry after a simulated failure worked once. | Keep the test. |
| 9.8 | Checkout | Unverified | Text works at 200%. Reflow at 320 CSS px is untested. | Run the narrow layout check. |
| 11.7 | Subscriptions | Doesn't apply | The shop sells one-off purchases only. | Revisit if it adds recurring payments. |

## Choose the work

Choose the task that addresses the most consequential gap. For the sign-up error above, you could use this prompt.

> Work on UI/UX task 4 only. Show me the failing case, the change and the result of repeating the check. Leave the other tasks alone.

Use one pull request per approved implementation task. Update the audit after retesting. Get the owner's approval before merging or deploying.

## Check the guidance

Find the same number in the matching `sources/` file for the rationale and references. Check the standard, provider, version and jurisdiction that apply to your project. Some notes identify a project choice, such as how to prioritise findings. The checklists cannot establish legal compliance, security or accessibility conformance on their own.

When editing the collection, keep existing numbers stable and update the paired note and counts. [GitHub Actions](.github/workflows/validate.yml) runs `python3 scripts/validate.py` on every push and pull request. Run the same command locally from the repository root.

The [validator](scripts/validate.py) checks structure, numbering, completion criteria, matching notes, local links and the index above. It runs offline. Review the meaning of each change and its external references separately.

## Licence

[MIT](LICENSE). Use it, change it and share it, and keep the copyright notice.
