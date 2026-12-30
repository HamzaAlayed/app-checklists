# Support and help checklist: reasons and sources

Each number matches the [Support and help checklist](../checklists/support.md). GOV.UK guidance was written for public services and is used here for its method. Its advice on retiring a whole service is applied to removing a single feature. The CISA advisory describes attacks on staff IT help desks and is applied to customer support by analogy. Hours, response targets, notice periods and retention periods are project choices.

## 1. Map support

- **1.1 Channels.** Demand is estimated channel by channel, so a route missing from the list is planned for by nobody. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **1.2 Request sample.** Past requests show how many enquiries arrive, through which channels and how quickly they are dealt with. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **1.3 Tools and access.** Attackers have posed as employees to make IT help-desk staff give out information, reset passwords and move second factors, so the audit needs to know what each support tool exposes. [CISA, Scattered Spider advisory](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
- **1.4 Priorities.** The process for replacing a lost sign-in method is the weak point of many systems, so lockouts and account changes made through support rank first. [NIST SP 800-63B, authenticator recovery](https://pages.nist.gov/800-63-4/sp800-63b.html)

## 2. Self-service help

- **2.1 Top tasks.** Enough information lets people recover from a problem on their own without outside help, and feedback from support shows what to improve. [NIST SP 800-63B, usability](https://pages.nist.gov/800-63-4/sp800-63b.html) · [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **2.2 Upkeep.** Content needs regular checks to stay useful, and a review date set at each update shows which pages are overdue. [GOV.UK, managing existing content](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/manage-existing-govuk-content/)
- **2.3 Finding help.** Help offered in context lets a person find out how to do something without losing track of what they are doing. [WCAG 3.3.5 (AAA), Help](https://www.w3.org/WAI/WCAG22/Understanding/help.html)
- **2.4 Plain words.** Research shows that content is easier to understand with shorter words, short sections and the active voice. [Digital.gov, writing for understanding](https://digital.gov/guides/plain-language/writing)
- **2.5 Article feedback.** Feedback that people can give from any page shows which parts cause them problems and what to improve. [GOV.UK, measuring user satisfaction](https://www.gov.uk/service-manual/measuring-success/measuring-user-satisfaction)

## 3. Contact routes

- **3.1 Locked-out route.** A user must always have a way to recover the account, even if that means contacting support and proving their identity to staff. [OWASP, forgot password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **3.2 Expectations.** Saying when the team will respond helps people choose a channel, and stated hours tell them when a person will be available. [GOV.UK Design System, contact a service team](https://design-system.service.gov.uk/patterns/contact-a-department-or-service-team/) · [WCAG 3.2.6 (A), Consistent Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help)
- **3.3 Context without secrets.** People should be told not to share personal information where others can see it, and to redact sensitive details from what they send to support. [GOV.UK Design System, contact a service team](https://design-system.service.gov.uk/patterns/contact-a-department-or-service-team/) · [GitHub, creating a support ticket](https://docs.github.com/en/support/contacting-github-support/creating-a-support-ticket)
- **3.4 Alternative channels.** Human help should work through the channel a person prefers and must never depend on managing a voice menu. [W3C, Making Content Usable, human help](https://www.w3.org/TR/coga-usable/#provide-human-help-pattern) · [GOV.UK, assisted digital support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/assisted-digital-support-introduction)
- **3.5 Automated replies.** W3C advises that a chatbot gives human contact details when it cannot give a satisfactory answer after three attempts. [WCAG 3.2.6 (A), Consistent Help](https://www.w3.org/WAI/WCAG22/Understanding/consistent-help)
- **3.6 Form abuse.** Bots use web forms that send automatic email to flood a victim's inbox, and a CAPTCHA often stops disabled people from completing the form. [M3AAWG, web form sign-up attacks](https://www.m3aawg.org/rel-WebFormHeader) · [W3C, Inaccessibility of CAPTCHA](https://www.w3.org/TR/turingtest/)

## 4. Handling requests

- **4.1 Triage.** Enquiries arranged into groups are easier to analyse and answer, and each group needs a team that can act on it. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **4.2 Response targets.** A service level is the share of enquiries the team aims to solve on each channel within a given time. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **4.3 Handoff to engineering.** User support should not work in isolation from the rest of the organisation, so a reported fault needs a tracked path to the people who can fix it. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **4.4 Closing the loop.** Project choice. A customer who reports a problem and hears nothing will report it again or assume it was ignored.
- **4.5 Cover.** Helpdesk staff have to be scheduled to meet the service level, so a published route with nobody on it breaks the promise. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)

## 5. Safe account help

- **5.1 Identity before changes.** Attackers have talked help-desk staff into resetting passwords and second factors. Recovery helped by a person is open to social engineering, easily found answers are not enough on their own and every recovery should notify the account holder. [CISA, Scattered Spider advisory](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a) · [NIST SP 800-63B, account recovery](https://pages.nist.gov/800-63-4/sp800-63b.html) · [OWASP, forgot password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **5.2 Secrets in tickets.** Project choice. A support inbox is read by many people and copied into other tools, so a secret left in a ticket spreads far beyond the person it was sent to. [Zendesk, ticket comment redaction](https://developer.zendesk.com/api-reference/ticketing/tickets/ticket_comments/) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **5.3 Ticket retention.** Project choice. Support tools hold copies of personal data, attachments and recordings outside the main database, so schedules and deletion jobs written for the app can miss them.

## 6. Status and change notices

- **6.1 Status page.** A dedicated status page gives customers a clear source of truth during an incident, and its history shows how the service has performed. [Atlassian, incident communication](https://www.atlassian.com/incident-management/incident-communication) · [EnterpriseReady, SLA and support](https://www.enterpriseready.io/features/sla-support/)
- **6.2 Status where people look.** Most visitors check a provider's home page or support page before they look for a status page. [Atlassian, incident communication](https://www.atlassian.com/incident-management/incident-communication)
- **6.3 Planned maintenance.** Notice ahead of time lets customers plan around the window, and the page shown during it should say when the service will be available again. [Atlassian Statuspage, scheduling maintenance](https://support.atlassian.com/statuspage/docs/schedule-maintenance/) · [GOV.UK Design System, service unavailable pages](https://design-system.service.gov.uk/patterns/service-unavailable-pages/)
- **6.4 Change log.** A curated, dated list of notable changes lets users see what changed between releases. [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- **6.5 Removals.** Retiring something is a significant change for users, eased by telling them what is changing and why, what they must do and what happens to their data. [GOV.UK, retiring your service](https://www.gov.uk/service-manual/agile-delivery/retiring-your-service)

## 7. Learn from support

- **7.1 Top causes.** Each enquiry can be treated as a fault that shows something is wrong, and the issues that affect the most users come first. [GOV.UK, user support](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **7.2 Repeat contacts.** Project choice. A request closed quickly but not solved comes back, so reply speed alone hides unsolved problems.
- **7.3 Satisfaction.** Tracking satisfaction shows which parts of a service cause people problems, and that includes the help they get from staff. [GOV.UK, measuring user satisfaction](https://www.gov.uk/service-manual/measuring-success/measuring-user-satisfaction)
- **7.4 Close the audit.** Project choice. A result without its date and environment cannot be repeated or compared at the next review.
