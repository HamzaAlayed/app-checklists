# Launch checklist: reasons and sources

Each number matches the [launch checklist](../checklists/launch.md). The owner sets launch gates and decides acceptable risk. Provider rules apply to those services, and legal examples depend on the market. Check current terms and get qualified advice where needed.

## 1. Audit first

- **1.1 Launch scope.** A defined audience and release boundary make capacity and dependency assumptions testable. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/)
- **1.2 Priorities.** Ranking by harm is a project choice. A short priority list helps the owner act on the full audit. [Google SRE on reliable launches](https://sre.google/sre-book/reliable-product-launches/)
- **1.3 Go or no go.** A staged launch needs explicit criteria for proceeding or stopping. [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)
- **1.4 Service limits.** A launch can exhaust another service even when the app has spare capacity. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/)
- **1.5 Launch window.** Staff availability matters more than a blanket holiday rule. The team chooses the window based on its coverage and expected traffic. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/) · [Google SRE on call](https://sre.google/workbook/on-call/)

## 2. First visit

- **2.1 Fresh start.** An existing session can hide a broken registration step. Choose device coverage for this audience. [Playwright isolation](https://playwright.dev/docs/browser-contexts) · [Playwright device emulation](https://playwright.dev/docs/emulation)
- **2.2 Independent users.** Task observation reveals confusing steps. Sample size depends on the research question. [GOV.UK usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) · [GOV.UK research consent](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research)
- **2.3 Languages.** Encoding and direction affect input and layout as well as translated labels. [W3C internationalization tips](https://www.w3.org/International/quicktips/)
- **2.4 First impression.** A comprehension question tests the entry page. The team defines success for this audience. [GOV.UK usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- **2.5 Recovery steps.** A visible error is useful only when the user can recover. Repeated writes need separate checks. [GOV.UK Design System error messages](https://design-system.service.gov.uk/components/error-message/) · [AWS on idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)
- **2.6 Test content.** Removing seed data is a project safeguard. A US FTC rule, 16 CFR Part 465, treats fake reviews and testimonials as a violation. [US FTC advertising guidance](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business) · [US FTC reviews and testimonials rule](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)
- **2.7 Accessible journey.** These checks catch common barriers. They cannot establish full accessibility conformance. [W3C accessibility checks](https://www.w3.org/WAI/test-evaluate/preliminary/) · [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing)

## 3. Domains and addresses

- **3.1 Domain renewal.** Payment and contact changes can interrupt renewal. Account protection is a separate safeguard. [ICANN on domain renewal](https://www.icann.org/resources/pages/domain-name-renewal-expiration-faqs-2018-12-07-en) · [OWASP authentication guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- **3.2 Public addresses.** An HTTPS alias needs a valid certificate before it can redirect. Include active aliases even if they serve only a redirect. [Google Search on redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) · [Let’s Encrypt integration guide](https://letsencrypt.org/docs/integration-guide/)
- **3.3 Private environments.** Search directives cannot protect confidential material from direct visitors. [Google Search on restricting access](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)
- **3.4 DNS changes.** Cached answers can continue pointing to the previous service. Preserve unrelated records during a move. [Route 53 DNS migration](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/migrate-dns-domain-in-use.html)
- **3.5 Certificate authority records.** An authority must refuse to issue when an existing CAA record set does not authorise it, so a leftover record can block the first certificate or a renewal on a new host. [RFC 8659](https://www.rfc-editor.org/rfc/rfc8659.html) · [Let’s Encrypt on CAA](https://letsencrypt.org/docs/caa/)
- **3.6 DNS resilience.** Name servers in dispersed places on different networks are unlikely to be disabled by a single failure. A cache lifetime trades speed of change against caching and reliability, and no single value is correct. [RFC 2182](https://www.rfc-editor.org/rfc/rfc2182.html) · [Route 53 DNS best practices](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/best-practices-dns.html)

## 4. Email delivery

- **4.1 Sender authentication.** For personal Gmail, Google requires SPF or DKIM for all senders. Bulk senders need both and DMARC, with direct mail aligned through either method. Check Google's primary-domain volume rules. [Gmail sender guidelines](https://support.google.com/mail/answer/81126?hl=en) · [Gmail sender FAQ](https://support.google.com/mail/answer/14229414?hl=en)
- **4.2 Inbox checks.** Sample messages can expose filtering and rendering faults. They cannot guarantee future inbox placement. [Gmail sender guidelines](https://support.google.com/mail/answer/81126?hl=en)
- **4.3 Production access.** A test account may restrict both destinations and volume. SES is one example. [Amazon SES production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)
- **4.4 Replies.** Users need a working contact route even when the sender mailbox cannot accept replies. [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **4.5 Unsubscribe.** Applicable Gmail bulk marketing and subscription mail needs both routes. RFC 8058 requires an HTTPS endpoint and DKIM coverage of both list headers. [Gmail sender guidelines](https://support.google.com/mail/answer/81126?hl=en) · [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058.html)
- **4.6 Delivery failures.** Providers differ in how they report and suppress recipients. Check actual settings for each stream. [Amazon SES suppression lists](https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html)

## 5. Backups

- **5.1 Backup coverage.** The tolerated loss interval determines frequency. Back up or reproducibly rebuild all required state. [AWS on backup scope](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp01.html) · [AWS on protecting backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html)
- **5.2 Restore rehearsal.** A successful job can still produce an unusable backup. Time the whole recovery. [AWS on restore drills](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)
- **5.3 Missed backups.** A failure-only notification misses a scheduler that never starts. [AWS on automated backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp03.html) · [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/)
- **5.4 Recovery owner.** A documented restore depends on someone being able to perform it during an outage. [AWS on runbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops05-bp01.html) · [AWS on emergency access](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/ag.sad.5-implement-break-glass-procedures.html)

## 6. Monitoring at launch

- **6.1 Error reports.** Useful context and data minimisation both matter when collecting errors. [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **6.2 External checks.** A working home page can mask a broken service behind it. [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- **6.3 Background work.** Completion age measures whether work is reaching users on time. [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/) · [AWS on queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)
- **6.4 Remaining capacity.** Saturation may predict failures before the error rate changes. [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- **6.5 Alert routing.** Unnecessary interruptions make important alerts easier to miss. [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/) · [Google SRE on call](https://sre.google/workbook/on-call/)

## 7. Traffic and costs

- **7.1 Demand estimate.** Visitor counts alone hide calls per visit and simultaneous work. Choose a surge based on campaign reach. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/)
- **7.2 Load rehearsal.** A safe rehearsal checks likely peaks and recovery without deliberately exhausting shared systems. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/) · [AWS on scalability testing](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp03.html)
- **7.3 Usage limits.** Limits can apply to a user, tenant, operation or total spend. Pick boundaries appropriate to the risk. [OWASP on resource limits](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- **7.4 Overload response.** Retries can amplify overload. A timeout leaves uncertainty about whether a write succeeded. [AWS on safe retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [AWS on idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html)
- **7.5 Optional work.** Graceful degradation protects critical work when capacity is scarce. [Google SRE on overload](https://sre.google/sre-book/handling-overload/)
- **7.6 Spending controls.** A budget notification alone cannot enforce a ceiling. Check each service's actual controls. [Google Cloud budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets) · [OWASP on resource limits](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## 8. Deployment and reversal

- **8.1 Release procedure.** Repeatable steps avoid relying on the original developer's memory. [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/)
- **8.2 Fallback.** A first launch may have no previous version. The owner selects a viable fallback. [Microsoft on safe rollback](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments)
- **8.3 Data compatibility.** A code rollback can fail after an incompatible schema change. [AWS on compatible schema changes](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/dl.ads.5-ensure-backwards-compatibility-for-data-store-and-schema-changes.html) · [DORA on database changes](https://dora.dev/capabilities/database-change-management/)
- **8.4 Rollout stages.** Limited exposure helps reveal problems before they affect everyone. Low traffic can make comparisons uncertain. [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)
- **8.5 Production secrets.** A clean search cannot prove a key was never exposed. Publishable identifiers and credentials have different roles. [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **8.6 Production settings.** Environment-specific settings can differ from a tested build. OAuth redirects and payment callbacks warrant explicit checks. [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/) · [OAuth 2.0 security practices](https://www.rfc-editor.org/rfc/rfc9700.html) · [Stripe go-live checklist](https://docs.stripe.com/get-started/checklist/go-live)

## 9. Trust and safety

- **9.1 Privacy information.** Timing and disclosures depend on applicable law and data source. EDPB guidance illustrates GDPR transparency duties. [EDPB individual rights](https://www.edpb.europa.eu/sme/be-compliant/respect-individuals-rights_en)
- **9.2 Terms and policies.** Payment providers may impose disclosure rules alongside local law. Obtain qualified review for the applicable markets. [Stripe website checklist](https://docs.stripe.com/get-started/checklist/website)
- **9.3 Tracking choices.** Which technologies need consent depends on jurisdiction and purpose. France's regulator illustrates how to test choices. [CNIL tracker recommendation (French)](https://www.cnil.fr/sites/default/files/atoms/files/recommandation-cookies-et-autres-traceurs.pdf)
- **9.4 Business contact.** Required details depend on provider and market. Publish only approved business contacts. [Stripe website checklist](https://docs.stripe.com/get-started/checklist/website)
- **9.5 Security review.** A scoped verification standard helps choose controls. Owner risk acceptance does not turn a failing test into a pass. [OWASP ASVS](https://asvs.owasp.org/) · [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## 10. Payments

- **10.1 Provider readiness.** Charging and receiving payouts can have distinct eligibility checks. Stripe exposes separate account fields. [Stripe account fields](https://docs.stripe.com/api/accounts/object)
- **10.2 Test purchase and refund.** Stripe prohibits testing with real payment details in live mode. Simulated refunds and failures exercise the integration safely. [Stripe test environments](https://docs.stripe.com/testing) · [Stripe on refunds](https://docs.stripe.com/refunds)
- **10.3 Prices and promises.** Clear pricing includes currency and material conditions. Use actual regional offers for the comparison. [Stripe website checklist](https://docs.stripe.com/get-started/checklist/website) · [US FTC advertising guidance](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
- **10.4 Payment notifications.** Sandbox and live destinations can differ. Delivery order and uniqueness cannot be assumed. [Stripe go-live checklist](https://docs.stripe.com/get-started/checklist/go-live) · [Stripe webhook guidance](https://docs.stripe.com/webhooks)

## 11. Discovery and measurement

- **11.1 Search visibility.** Meeting technical requirements makes a page eligible. Search engines decide whether to index it. [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical) · [Google Search on canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Google Search on restricting access](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)
- **11.2 Link previews.** Open Graph defines metadata fields. Image cropping and presentation depend on the receiving app. [Open Graph protocol](https://ogp.me/)
- **11.3 Site icons.** Browsers choose among available icons. Home-screen installation applies only where supported. [HTML icon links](https://html.spec.whatwg.org/multipage/links.html#rel-icon) · [W3C web application manifest](https://www.w3.org/TR/appmanifest/)
- **11.4 Launch events.** A debug view can validate event delivery. Analytics tools and event names are project choices. [Google Analytics DebugView](https://support.google.com/analytics/answer/7201382?hl=en)

## 12. Support readiness

- **12.1 Help route.** A user who cannot sign in may still need help accessing the service. [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **12.2 Common questions.** Use actual user questions and product risks to decide which answers to prepare. [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **12.3 Incident messages.** Prepared language reduces delays when responders have incomplete information. [Atlassian incident message templates](https://www.atlassian.com/incident-management/incident-communication/templates)
- **12.4 Launch coverage.** Staffing follows promised response times and expected demand. [Google SRE on call](https://sre.google/workbook/on-call/) · [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)

## 13. Announcements

- **13.1 Pilot feedback.** A small audience can identify unmet needs before support demand grows. [GOV.UK beta phase](https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works)
- **13.2 Channels.** Channel choice is a project decision. Community rules vary and can change. [Y Combinator on launching](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)
- **13.3 Announcement drafts.** A clear invitation should set expectations that the released product can meet. [Y Combinator on launching](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) · [US FTC advertising guidance](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
- **13.4 Claims and endorsements.** US FTC guidance illustrates substantiation duties. Other markets and platforms may impose additional conditions. Hacker News, for example, forbids asking for upvotes. [US FTC advertising guidance](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business) · [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html)
- **13.5 Mailing audience.** An opt-in launch list is a project safeguard. Sender requirements and applicable marketing rules still need review. [Gmail sender guidelines](https://support.google.com/mail/answer/81126?hl=en) · [Amazon SES suppression lists](https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html)

## 14. Launch day

- **14.1 Final decision.** A deliberate hold is a valid decision. Fresh evidence matters as configuration changes. [Google SRE launch checklist](https://sre.google/sre-book/launch-checklist/)
- **14.2 Change control.** Concurrent changes complicate diagnosis. A release freeze is a project choice. [Google SRE on release engineering](https://sre.google/sre-book/release-engineering/) · [DORA on small batches](https://dora.dev/capabilities/working-in-small-batches/)
- **14.3 Support response.** A defined target makes missed requests visible without assuming continuous staffing. [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support)
- **14.4 Launch log.** A shared record lets responders reconstruct what changed while investigating failures. [Google SRE on incident command](https://sre.google/sre-book/managing-incidents/) · [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **14.5 Live verification.** A healthy build in staging cannot verify production routing or configuration. [DORA on deployment automation](https://dora.dev/capabilities/deployment-automation/) · [Google SRE on canary releases](https://sre.google/workbook/canarying-releases/)

## 15. First week

- **15.1 Reported problems.** A recorded outcome prevents reports from disappearing between support and engineering. [GOV.UK user support guidance](https://www.gov.uk/service-manual/helping-people-to-use-your-service/set-up-and-manage-user-support) · [DORA on test automation](https://dora.dev/capabilities/test-automation/)
- **15.2 Journey results.** A return rate needs time to observe returning users. A completion rate depends on a clear start and end. [GOV.UK on completion rates](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate)
- **15.3 Channel results.** Incomplete attribution can distort comparisons. Treat observed associations cautiously. [GOV.UK on service data](https://www.gov.uk/service-manual/measuring-success/using-data-to-improve-your-service-an-introduction)
- **15.4 Temporary changes.** Access granted for emergencies should expire. Some operational controls are worth retaining. [AWS on emergency access](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/ag.sad.5-implement-break-glass-procedures.html) · [Microsoft on feature flags](https://learn.microsoft.com/en-us/devops/operate/progressive-experimentation-feature-flags)
- **15.5 Next launch.** A launch review can improve the next rollout even when no date has been set. [Google SRE on postmortems](https://sre.google/sre-book/postmortem-culture/) · [Google SRE on reliable launches](https://sre.google/sre-book/reliable-product-launches/)
