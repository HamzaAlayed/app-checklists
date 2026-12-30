# Email delivery checklist – reasons and sources

Find the same item number in the [Email delivery checklist](../checklists/email.md). Gmail guidance applies to mail sent to personal Gmail accounts. Amazon SES examples illustrate provider behaviour. Confirm the rules of each service, and refer marketing permission and retention questions to the owner’s adviser.

## 1. Inventory

- **1.1 Classes.** Delivery preferences and provider requirements vary by message purpose. [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en) · [Amazon SES, sending practices](https://docs.aws.amazon.com/ses/latest/dg/best-practices.html)
- **1.2 Sending paths.** A forgotten sender can undermine domain-wide authentication. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **1.3 Priorities.** A missed password reset can prevent all further use of the service. [Amazon SES, sending practices](https://docs.aws.amazon.com/ses/latest/dg/best-practices.html)

## 2. Identity and transport

- **2.1 Provider scope.** Rules can depend on the sending domain's history as well as the current daily count. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126) · [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en) · [Yahoo, sender requirements](https://senders.yahooinc.com/best-practices/) · [Microsoft, Outlook high-volume senders](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)
- **2.2 Authentication.** A DNS record alone cannot confirm a given message passed authentication. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **2.3 Infrastructure.** A local capture cannot establish the production server's transport or reputation. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **2.4 Header identity.** A display name can differ from the mailbox receiving a reply. [RFC 5322, message format](https://www.rfc-editor.org/rfc/rfc5322.html) · [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **2.5 Recipient isolation.** A technically valid group header can disclose everyone on the list. [RFC 5322, message format](https://www.rfc-editor.org/rfc/rfc5322.html) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **2.6 DMARC policy and reports.** A policy of none expresses no preference, and without reports the owner cannot see who else sends as the domain. [RFC 9989, DMARC](https://www.rfc-editor.org/rfc/rfc9989.html) · [RFC 9990, DMARC aggregate reports](https://www.rfc-editor.org/rfc/rfc9990.html) · [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **2.7 DKIM keys.** Gmail requires a DKIM key of at least 1024 bits and recommends 2048. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126) · [Yahoo, sender requirements](https://senders.yahooinc.com/best-practices/)

## 3. Purpose and choice

- **3.1 Permission.** Provider recommendations alone cannot settle the legal basis for a message. [Amazon SES, sending practices](https://docs.aws.amazon.com/ses/latest/dg/best-practices.html) · [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **3.2 Visible opt-out.** A header-level action may be invisible in some mail clients. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126) · [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en)
- **3.3 One-click headers.** Mail software may fetch links automatically. Ordinary link inspection should not alter subscription state. [RFC 8058, one-click unsubscribe](https://www.rfc-editor.org/rfc/rfc8058.html) · [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
- **3.4 Suppression propagation.** A stale audience export can override a newer preference. [Amazon SES, suppression](https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html) · [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en)

## 4. Content and private links

- **4.1 Template completeness.** Recipient-supplied values need protection in both HTML and message headers. [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) · [RFC 5322, message format](https://www.rfc-editor.org/rfc/rfc5322.html)
- **4.2 Readable alternatives.** A multipart message can present different versions to different recipients. [RFC 2046, media types](https://www.rfc-editor.org/rfc/rfc2046.html) · [WCAG 1.1.1 (A), Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content)
- **4.3 Action links.** A message can be forwarded or inspected by a preview service. [RFC 9110, HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) · [OWASP, password recovery](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **4.4 Durable events.** A job may run twice or long after its original trigger. [AWS, transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## 5. Delivery and recovery

- **5.1 Outcome states.** SMTP acceptance does not prove inbox placement or attention. [RFC 5321, SMTP](https://www.rfc-editor.org/rfc/rfc5321.html) · [Amazon SES, delivery activity](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html)
- **5.2 Transient and permanent failures.** Independent retries can send duplicate mail after a temporary outage. [RFC 3463, status codes](https://www.rfc-editor.org/rfc/rfc3463.html) · [RFC 5321, SMTP](https://www.rfc-editor.org/rfc/rfc5321.html)
- **5.3 Complaints and bounces.** A complaint ignored by one sender can affect others using the same domain. [Amazon SES, suppression](https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html) · [Amazon SES, bounce and complaint notifications](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html) · [Amazon SNS, verifying message signatures](https://docs.aws.amazon.com/sns/latest/dg/sns-verify-signature-of-message.html)
- **5.4 Observability.** A healthy marketing stream can hide failing account messages. [Amazon SES, delivery activity](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **5.5 Release rehearsal.** Provider simulators can exercise failure paths without involving users. [Amazon SES, simulator](https://docs.aws.amazon.com/ses/latest/dg/send-an-email-from-console.html)
- **5.6 Spam complaint rate.** Gmail withdraws delivery support from bulk senders above 0.3%, and inbox placement already suffers above 0.1%. [Google, sender FAQ](https://support.google.com/mail/answer/14229414?hl=en) · [Yahoo, sender requirements](https://senders.yahooinc.com/best-practices/)
- **5.7 Volume changes.** Mailbox providers rate-limit senders whose volume jumps without a sending history. [Google, Gmail sender rules](https://support.google.com/mail/answer/81126)
