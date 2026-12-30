# User content and moderation checklist: reasons and sources

Each number matches the [User content and moderation checklist](../checklists/user-content.md). The legal examples come from the United Kingdom, the European Union and the United States and are illustrations only. Which duties apply depends on the market, the kind of service and its size, so refer those questions to the owner's adviser. The Digital Trust & Safety Partnership framework and the Santa Clara Principles are voluntary. Limits, review methods and test fixtures are project choices. Neither this list nor a completed test establishes legal compliance.

## 1. Map content and risks

- **1.1 Surfaces.** UK online safety duties attach to any service that lets users post content or interact with each other, so every such feature belongs in the map. [GOV.UK, Online Safety Act explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer)
- **1.2 Harms and duties.** Duties vary by market and size. A service based outside the United Kingdom can still be in scope of UK law, and EU rules exempt small and micro-enterprises from some duties. [GOV.UK, Online Safety Act explainer](https://www.gov.uk/government/publications/online-safety-act-explainer/online-safety-act-explainer) · [European Commission, DSA questions and answers](https://digital-strategy.ec.europa.eu/en/faqs/digital-services-act-questions-and-answers)
- **1.3 Current handling.** Enforcement depends on named roles or teams being accountable for policy and operations. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **1.4 Priorities.** Project choice. Harm that cannot be undone comes first, whatever it costs to fix.

## 2. Posting and visibility

- **2.1 Audience.** Project choice. A person can only choose what to share when they can see who will read it.
- **2.2 Edit and delete.** Project choice. A deleted post that survives in a quote or a notification is still published.
- **2.3 Impersonation.** Different characters can look the same on screen, and Unicode publishes data for detecting strings that are visually confusable. [Unicode, UTS 39 security mechanisms](https://www.unicode.org/reports/tr39/)
- **2.4 Contact from strangers.** Controls over who can reach a person let them prevent contact instead of reporting it afterwards. UK law requires Category 1 services to let adults filter out non-verified users. [DTSP, best practices framework](https://dtspartnership.org/best-practices/) · [UK Online Safety Act 2023, section 15](https://www.legislation.gov.uk/ukpga/2023/50/section/15)
- **2.5 Unsafe links.** A link in a post can lead to a phishing or malware site, and maintained lists of such sites exist to check against. [Google, Safe Browsing](https://developers.google.com/safe-browsing)

## 3. Safety tools for users

- **3.1 Block.** Blocking is a standard way to let people control their own experience, and a block that misses one feature leaves a route open. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **3.2 Mute and hide.** Project choice. A mute that announces itself can provoke the person it was meant to quiet. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **3.3 Report in place.** A report route for posts but not for profiles or messages leaves those harms unreported, and an edit can erase what was reported. UK law requires regulated user-to-user services to let people report content easily. [DTSP, best practices framework](https://dtspartnership.org/best-practices/) · [UK Online Safety Act 2023, section 20](https://www.legislation.gov.uk/ukpga/2023/50/section/20)
- **3.4 Reporter protection.** Project choice. People stop reporting when they expect the other person to learn who did it.
- **3.5 Misuse of reports.** Reports can come from bots or coordinated groups, so a count of reports is not proof of a breach. [Santa Clara Principles](https://santaclaraprinciples.org/)

## 4. Prevention

- **4.1 New-account limits.** Accounts are created in bulk for later misuse, so limits tied to an account's history slow that down at little cost to regular users. [Google, prevent user-generated spam](https://developers.google.com/search/docs/monitor-debug/prevent-abuse) · [OWASP, automated threats to web applications](https://owasp.org/projects/automated-threats-to-web-applications)
- **4.2 Automated screening.** A filter with unknown error rates removes acceptable posts and misses harmful ones without anyone noticing. EU transparency reports include the accuracy and error rate of automated moderation. [Santa Clara Principles](https://santaclaraprinciples.org/) · [European Commission, how the DSA brings transparency](https://digital-strategy.ec.europa.eu/en/policies/dsa-brings-transparency)
- **4.3 Held for review.** Manual approval stops abusive content from appearing at once, at the cost of reviewer time, so the owner chooses where it is worth it. [Google, prevent user-generated spam](https://developers.google.com/search/docs/monitor-debug/prevent-abuse)
- **4.4 Returning accounts.** A ban on one account does little if the same person can register again at once. [Google, prevent user-generated spam](https://developers.google.com/search/docs/monitor-debug/prevent-abuse)

## 5. Review and enforcement

- **5.1 Decision guide.** Written interpretations and precedents let different reviewers apply a rule the same way. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **5.2 Action ladder.** Removal and suspension are the most severe restrictions, so a proportionate response needs milder steps as well. [Santa Clara Principles](https://santaclaraprinciples.org/)
- **5.3 Reviewer access.** Project choice. Reviewing reports gives access to private messages and power over accounts, so both need limits.
- **5.4 Reviewer exposure.** Tools that reduce exposure, with rotation and support, protect the people who review distressing material. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **5.5 Quality sampling.** Decision quality drifts unless someone checks a sample of it. [Santa Clara Principles](https://santaclaraprinciples.org/)

## 6. Legal duties and escalation

- **6.1 Child sexual abuse material.** In the United States a provider must report an apparent violation to the CyberTipline run by NCMEC as soon as reasonably possible after it has actual knowledge of it. UK law requires providers of regulated user-to-user services to report detected content to the NCA. Ask the adviser which duties and bodies apply. [18 U.S.C. § 2258A (Cornell LII copy)](https://www.law.cornell.edu/uscode/text/18/2258A) · [UK Online Safety Act 2023, section 66](https://www.legislation.gov.uk/ukpga/2023/50/section/66) · [NCMEC, CyberTipline](https://www.missingkids.org/gethelpnow/cybertipline)
- **6.2 Known-image matching.** Matching uploads against a list of known images can stop them before anyone has to see them. The US reporting law does not itself require a provider to scan, so this is the owner's decision with their adviser. [Internet Watch Foundation, image hash list](https://www.iwf.org.uk/our-technology/our-services/image-hash-list/) · [18 U.S.C. § 2258A (Cornell LII copy)](https://www.law.cornell.edu/uscode/text/18/2258A)
- **6.3 Threats to life.** A credible and imminent threat to life is the case where reporting outside the company is expected, and it cannot wait in a queue. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **6.4 Authority requests.** Requests from state bodies to remove content or act on accounts raise special concerns, and in the United States the law sets which legal process is needed before content is disclosed. [Santa Clara Principles](https://santaclaraprinciples.org/) · [18 U.S.C. § 2703 (Cornell LII copy)](https://www.law.cornell.edu/uscode/text/18/2703)
- **6.5 Preservation.** Removing content from view and destroying it are different acts. In the United States a report to the CyberTipline is treated as a request to preserve the reported contents for one year, in a secure place with limited staff access, and a government request can require records to be kept for 90 days. [18 U.S.C. § 2258A (Cornell LII copy)](https://www.law.cornell.edu/uscode/text/18/2258A) · [18 U.S.C. § 2703 (Cornell LII copy)](https://www.law.cornell.edu/uscode/text/18/2703)
- **6.6 Transparency records.** Figures that were never counted cannot be rebuilt when a report falls due. The EU Digital Services Act obliges providers of intermediary services to publish a report on their content moderation at least once a year. Check which exemptions apply. [European Commission, how the DSA brings transparency](https://digital-strategy.ec.europa.eu/en/policies/dsa-brings-transparency)

## 7. Measure and review

- **7.1 Measures.** Moderation needs standards for timely response and a way to assess whether it works. [DTSP, best practices framework](https://dtspartnership.org/best-practices/) · [Santa Clara Principles](https://santaclaraprinciples.org/)
- **7.2 Rule changes.** A decision can only be explained when it is clear how the rules changed and which version applied. [DTSP, best practices framework](https://dtspartnership.org/best-practices/)
- **7.3 Close the audit.** Project choice. A result without its revision and date cannot be repeated.
