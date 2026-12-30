# SEO and AI answers checklist

Audit public pages meant to appear in search. Distinguish pages a crawler can open, pages a provider indexed and pages it actually showed. No check guarantees a ranking or citation.

## How to work

1. Start with task 1 and write only the audit. Show up to three priority findings and the full table. Ask the owner which tasks to do and wait for their answer before changing anything else.
2. Follow the project's `CLAUDE.md`, `AGENTS.md` and other rules. Note conflicts. Use each START line to decide when a task applies.
3. Give each item from task 2 onwards one row with its number, location, status, evidence or reason and next step. Include the date, revision, environment and sample size. Mark a known failure Open even when other evidence is missing.
4. Use isolated test systems, made-up data and approved, redacted evidence of live results. Keep sensitive findings out of version control. Ask before adding services or tools.
5. Keep crawls within approved limits. Keep private URLs, personal data and secrets out of reports and external tools. Never publish, remove, hide or submit URLs, change live crawler rules, enter accounts or send prompts without the owner's approval. Never invent content or endorsements.
6. Open one pull request per approved implementation task. Repeat the relevant checks and update the audit. Tick only Verified items. Don't merge or deploy without the owner's approval.

| Status | When to use it |
| --- | --- |
| Open | You found a gap. Record what happened and what should happen. |
| Verified | The full DONE WHEN check passed. Cite the test, observation or file that proves it. |
| Unverified | Evidence is missing or partial. Say what is missing and who can check it. |
| Doesn't apply | The feature or condition is absent. Give the reason, even for a skipped task. |

## Task 1 of 15: Audit first

START: always, before changing anything.

GOAL: agree which pages should be discoverable and record current evidence.

- [ ] 1.1 **Audit file.** In `docs/seo-audit.md` or a private equivalent, list hosts, page types, languages, audiences and expected visibility. DONE WHEN every route group is classified as intended for search, public but excluded, restricted or undecided, with counts or estimates labelled.
- [ ] 1.2 **Index coverage.** Compare intended URLs with dated indexing reports and inspect examples of exclusions. Use `site:` for spot checks only. DONE WHEN the audit separates indexed, excluded and unknown examples by engine, with gaps in access recorded.
- [ ] 1.3 **Search language.** Collect real queries from approved reports, support themes or user research. Label assumptions. DONE WHEN each priority question has a language, evidence and a matching page or content gap.
- [ ] 1.4 **AI visibility.** If relevant, record available AI reports or an owner-approved sample of public prompts. DONE WHEN each observation names the service, date, language, query or report scope and links shown, with sampling limits.
- [ ] 1.5 **Priorities.** Rate every item from task 2 onward. Put exposure of private content and sitewide access failures first. DONE WHEN every number has a status and evidence or a reason, and the owner has a ranked list to choose from.

## Task 2 of 15: Crawling and indexing

START: when a site has public pages or needs to stay out of search.

GOAL: allow discovery of intended pages and enforce access rules elsewhere.

- [ ] 2.1 **robots.txt.** Check the effective rules at each relevant host, scheme and port for target crawlers, including the paths to scripts, styles and media. DONE WHEN a rules test permits intended pages and required resources, respects intended exclusions and detects failed file requests.
- [ ] 2.2 **Accidental exclusions.** Inspect original and rendered robots tags and `X-Robots-Tag` headers, including engine-specific rules and file downloads. DONE WHEN no page intended for search has an effective `noindex` or conflicting directive.
- [ ] 2.3 **Deliberate exclusions.** Protect restricted pages and private staging sites with access controls. Allow crawlers to read `noindex` on public pages meant to stay out of search. DONE WHEN signed-out tests expose no private data and a crawler can see each intended exclusion directive.
- [ ] 2.4 **HTTP responses.** Test fresh requests for public pages, missing URLs, moves and planned downtime, including `robots.txt` while maintenance mode is on. DONE WHEN valid pages return 200, missing ones 404 or 410, redirects match the duration of the move, short maintenance outages return 503 and `robots.txt` keeps its normal response throughout.
- [ ] 2.5 **Mobile content.** Compare mobile and desktop content, links, metadata, directives and structured data. DONE WHEN the mobile rendering exposes equivalent key information without a tap or typing to load it.
- [ ] 2.6 **Crawler access.** Review approved fetch tests or verified request logs for challenges, throttling and unexpected blocks. DONE WHEN verified requests for intended pages and assets succeed without a challenge screen.
- [ ] 2.7 **Indexed versus live.** For key pages compare the engine's stored URL and chosen canonical with a fresh fetch and expected target. DONE WHEN the audit records the last crawl, differences and follow-up for stale or unexpected versions.
- [ ] 2.8 **Fetch size limits.** Measure the uncompressed size of the HTML, and of each script and stylesheet needed to render it, for key templates and indexable PDFs. Compare each with the limit the target crawler documents. DONE WHEN each sampled file is within the limit, or the audit shows that the title, main content, links and structured data all appear before the cut-off.
- [ ] 2.9 **Indexed by mistake.** Where task 1 or item 2.3 finds private, staging or withdrawn URLs in search results, list every variant of each URL and fix it at the source with access control, removal or `noindex`. Record the owner's decision on a temporary removal request. DONE WHEN each listed URL requires sign-in, returns 404 or 410, or serves a crawlable `noindex`, and the audit records the owner's decision and the date of any removal request.

## Task 3 of 15: JavaScript and discovery

START: when JavaScript loads content, routes or navigation.

GOAL: make important content and destinations available to the crawlers the owner wants.

- [ ] 3.1 **Rendered content.** Compare initial HTML and a crawler's rendered output for the title, main text, offers, links and metadata. DONE WHEN intended crawlers can read the critical content, including in initial HTML for those without script support.
- [ ] 3.2 **Real links.** Use an `<a>` element with an `href` with a resolvable URL for navigation to discoverable pages. DONE WHEN extracting links from the supported rendering finds each key destination without clicking a control.
- [ ] 3.3 **Direct URLs.** Give each distinct page a working path or query URL. Keep fragments for sections of a document. DONE WHEN opening or refreshing a deep link in a new session loads the right content.
- [ ] 3.4 **Missing routes.** Test a missing client-side route and a deleted record. Prefer a real error status. DONE WHEN each returns 404 or 410, reaches a genuine missing-page response, or exposes a crawlable `noindex` fallback if the server cannot signal the error.
- [ ] 3.5 **Rendering failures.** Check for failed API and asset requests, script errors and content that loads only after interaction. DONE WHEN a clean render without stored browser state shows the expected body and links with no missing critical resource.

## Task 4 of 15: Preferred URLs and moves

START: when public URLs have variants or may change.

GOAL: consolidate duplicates without hiding distinct content.

- [ ] 4.1 **Preferred origin.** Choose an HTTPS host and a path convention. Test equivalent HTTP, host and slash variants the project serves. DONE WHEN each duplicate reaches the intended secure URL without a loop or unnecessary hops, and distinct routes still work.
- [ ] 4.2 **Canonical target.** Inspect canonical links and headers. Prefer one absolute target for each group of equivalent pages, with a self-reference on the preferred page. DONE WHEN declared targets agree and resolve directly to an indexable equivalent URL.
- [ ] 4.3 **Consistent URLs.** Compare internal links, sitemap entries, redirects and canonical targets. DONE WHEN a crawl reports no unexplained disagreement on preferred URLs.
- [ ] 4.4 **Filters and sorting.** Separate useful filtered views from duplicate sorts, tracking variants and impossible combinations. DONE WHEN tests preserve distinct landing pages, consolidate equivalent pages and limit crawling of redundant combinations.
- [ ] 4.5 **Stable paths.** Use clear, stable paths where practical. Keep session tokens and private fields out of public URLs. DONE WHEN examples remain usable across visits without a session identifier or unnecessary parameters.
- [ ] 4.6 **Permanent moves.** Map old URLs to relevant replacements with 301 or 308, or return 404 or 410 when no equivalent exists. DONE WHEN tests find no loops or unrelated targets and the redirect plan covers the migration period, generally at least a year for Google.
- [ ] 4.7 **Migration checks.** For site moves, compare the old inventory with new links, sitemaps, access rules and verified search properties. DONE WHEN the launch plan covers removal of staging blocks, post-move monitoring on both sites and a recovery owner.

## Task 5 of 15: Links and sitemaps

START: when public pages should be discovered.

GOAL: provide crawlable paths to each important page.

- [ ] 5.1 **Reachable pages.** Follow links with working `href` values from public entry points. Compare discovered URLs with the intended inventory. DONE WHEN each priority page is reachable or documented as an intentional standalone entry point.
- [ ] 5.2 **Link text.** Read link text in context and check image links for meaningful alternatives. DONE WHEN a reviewer can predict each sampled destination, including repeated links to different items.
- [ ] 5.3 **Sitemap contents.** If useful, list absolute, indexable preferred URLs. Include `lastmod` only for reliable significant changes. DONE WHEN each file validates, stays within 50,000 URLs and 50 MB uncompressed, and sampled entries return 200 with accurate dates if supplied.
- [ ] 5.4 **Sitemap discovery.** Check discovery through a `Sitemap:` line in `robots.txt` or a supported submission channel. DONE WHEN the referenced file and any child maps load, and available reports show no unresolved processing errors.
- [ ] 5.5 **IndexNow.** If used, check the host key and notifications for added, meaningfully updated and removed public URLs. DONE WHEN a mock endpoint receives only intended changes, duplicate retries are bounded and errors are logged.
- [ ] 5.6 **Pagination.** Check infinite scroll and load-more lists for linked pages with unique URLs and appropriate canonicals. DONE WHEN following links reaches later items without a click handler and distinct pages do not all point to page one as canonical.
- [ ] 5.7 **Broken destinations.** Check internal navigation, including links to images, files and alternate languages. DONE WHEN a crawl identifies no unintended dead end, loop or link to a retired address in scope.

## Task 6 of 15: Titles, descriptions and headings

START: when pages are intended for search.

GOAL: tell readers what each page offers.

- [ ] 6.1 **Document title.** Check for one concise, accurate `<title>` on each page. Review repeated titles across different topics. DONE WHEN sampled titles identify the subject and no unintended empty, generic or duplicate templates remain.
- [ ] 6.2 **Descriptions.** Check important pages for concise, accurate descriptions and fix empty or misleading templates. DONE WHEN sampled descriptions reflect current page details and a review explains intentional omissions or repetitions.
- [ ] 6.3 **Main heading.** Identify the visible primary heading and compare it with the document title. DONE WHEN a reader can pick out the main subject and neither label contradicts it.
- [ ] 6.4 **Language.** Check the language and script of titles, descriptions and headings against the main text. DONE WHEN samples for every supported locale contain no unintended fallback text.
- [ ] 6.5 **Keyword stuffing.** Review generated titles, headings, body text and hidden text for irrelevant phrases and repeated keyword lists. DONE WHEN a sample of long and short pages contains no text inserted solely to manipulate search.
- [ ] 6.6 **Preview rules.** Where previews need limits, check `nosnippet`, `max-snippet` and `data-nosnippet` against the owner's policy. DONE WHEN rendered samples show the intended rules and no private material relies on preview controls for protection.
- [ ] 6.7 **Site name.** Check the home page of each host for `WebSite` structured data naming the site, and check that crawlers can fetch the icon the home page declares. DONE WHEN the name in the markup matches the name used in the home page title and heading, and the declared icon URL returns a square image that robots.txt does not block.

## Task 7 of 15: Useful, trustworthy content

START: when publishing content for search.

GOAL: help readers answer a question or complete a real task.

- [ ] 7.1 **Purpose.** Check the opening of each priority page against its intended query, including pop-ups and overlays. DONE WHEN a mobile reader can find the answer or next action without an unrelated promotion blocking it.
- [ ] 7.2 **Distinct value.** Identify original evidence, useful synthesis, first-hand examples or a service the reader can use. DONE WHEN each priority page offers a specific benefit the reviewer can identify.
- [ ] 7.3 **Evidence.** Trace consequential claims, figures, quotations and endorsements to reliable sources and dates where relevant. DONE WHEN each sampled claim has supporting evidence, with no fabricated attribution or unsupported promise.
- [ ] 7.4 **Navigation within pages.** Check that headings describe their sections and that comparisons have clear labels and units. DONE WHEN a reader can find a named section and compare like values without guessing the units.
- [ ] 7.5 **Current facts.** Compare time-sensitive prices, eligibility, hours and instructions with the responsible source. DONE WHEN sampled facts and displayed dates are accurate, with an owner and review trigger recorded.
- [ ] 7.6 **Accountability.** Check business details, contact paths, authorship and reviewer qualifications where readers would expect them. DONE WHEN a visitor can identify the responsible publisher and reach a working contact or correction route.
- [ ] 7.7 **Machine-only content.** Compare crawler-visible material with what readers receive. Check the purpose and contents of any AI-specific files. DONE WHEN no deceptive alternative pages, hidden claims, unintended disclosures or unsupported ranking promises remain.
- [ ] 7.8 **Redirects and Back.** Open sampled pages from a search result link on mobile and desktop, then press Back once. Include pages that load third-party advertising or widget scripts. DONE WHEN each visit lands on the content the result promised, no device or referrer is sent to a different destination, and one press of Back returns to the results page.
- [ ] 7.9 **Page owners.** List every published content page with its owner, last substantive update and next review date. Skip help articles, which the support list covers. DONE WHEN the list covers every content URL in the sitemap, no page lacks an owner or review date, and a test page given a past review date appears in the overdue report.
- [ ] 7.10 **Publishing controls.** In a test copy of the content system, follow one change from draft to live. Check preview, review by a second person, scheduled publishing and restoring an earlier version. DONE WHEN the draft is visible only through an authorised preview, a role outside the owner's recorded publishing rule cannot make it live, a scheduled change appears at the set time and restoring the previous version brings back its text, title and description.

## Task 8 of 15: Pages generated at scale

START: when templates, feeds, databases or AI generate public pages.

GOAL: keep empty, inaccurate and repetitive pages out of search.

- [ ] 8.1 **Publication criteria.** Define the required content for each template and safe handling of incomplete data. DONE WHEN a test with missing fields cannot publish a misleading indexable page, and a complete example passes.
- [ ] 8.2 **Near duplicates.** Compare similar locations, terms and categories, including the least populated examples. DONE WHEN each sampled indexable variant meets a distinct need and leads to the promised information.
- [ ] 8.3 **Source rights and accuracy.** Review imported, translated and generated claims for accuracy, permission and added value. DONE WHEN sampled records link to a source and permission basis, and unsupported content fails review.
- [ ] 8.4 **Browsing paths.** Trace links from category or index pages to generated pages. DONE WHEN a crawl reaches a sample from every category, including deep and recently added items.
- [ ] 8.5 **Staged release.** For large changes define a pilot, review criteria and a way to pause or revert publication. DONE WHEN the plan names who reviews errors, duplicates and index coverage and what would halt expansion.

## Task 9 of 15: Languages and regions

START: when targeting more than one language or region.

GOAL: help readers and engines reach the intended local version.

- [ ] 9.1 **Distinct URLs.** Check that each intended locale has a stable URL independent of cookies. DONE WHEN each URL loads its intended language or region in a fresh session.
- [ ] 9.2 **Alternate links.** Check `hreflang` in HTML, headers or sitemaps for equivalent versions, including self-references and return links. DONE WHEN each declared pair uses full working URLs and links both ways, with no conflicting declarations.
- [ ] 9.3 **Locale codes.** Validate language and optional script or region codes, such as `en-GB`. Use `x-default` for a fallback if useful. DONE WHEN every annotation uses supported codes and any fallback loads the intended page.
- [ ] 9.4 **Language choice.** Check that visitors can switch language and retain an explicit choice without an unwanted redirect. DONE WHEN following direct and switcher links reaches each permitted version regardless of browser preference.
- [ ] 9.5 **Translation quality.** Have a fluent reviewer check primary content, links, offers, dates and local terms. DONE WHEN every target locale has a recorded review and the sampled pages show no misleading translation.
- [ ] 9.6 **Local canonicals.** Compare each target with its canonical and language alternatives. DONE WHEN distinct translations remain independently indexable and duplicates within a language have consistent targets.

## Task 10 of 15: Structured data

START: when using structured data or targeting a supported search feature.

GOAL: describe visible facts in the format the intended consumer supports.

- [ ] 10.1 **Type and format.** Check the type, required properties and format for the intended feature. Test rendered markup with a suitable validator. DONE WHEN samples have no blocking errors and warnings are reviewed against the feature's rules.
- [ ] 10.2 **Visible facts.** Compare marked-up content with what a visitor sees, including the correct variant, currency and availability. DONE WHEN each sampled name, value and date agrees with the corresponding page.
- [ ] 10.3 **Ratings and reviews.** Trace each displayed rating to genuine visible reviews and check eligibility for the entity and publisher. DONE WHEN sampled review counts and scores reconcile and ineligible self-serving stars are excluded from the rich result plan.
- [ ] 10.4 **Freshness.** Test a price, availability or event change through the publishing and cache paths. DONE WHEN the rendered facts and markup update or disappear together after the documented refresh interval.
- [ ] 10.5 **Supported features.** List each structured data type the site emits and the search feature it is meant to earn. Compare the list with the provider's current feature gallery and change log. DONE WHEN each type maps to a feature that is still listed, or the audit records it as kept for another consumer or marked for removal.
- [ ] 10.6 **Paywalled content.** Where crawlers receive content that signed-out visitors cannot read, check the page for `isAccessibleForFree` set to false and a selector that matches the gated section. DONE WHEN a rendered sample marks exactly the gated section, the free part matches what visitors see, and no gated page serves crawlers the full text without the markup.

## Task 11 of 15: AI search and model training

START: when public content may be used by AI services.

GOAL: record what the owner permits and check each provider's controls separately.

- [ ] 11.1 **Owner policy.** Separate search visibility, retrieval for a user's request, use as a source for answers and model training by provider and host. DONE WHEN the audit records the owner's choices and notes which uses cannot be controlled independently.
- [ ] 11.2 **Search crawlers.** Check relevant rules for `OAI-SearchBot`, `Claude-SearchBot` and `PerplexityBot`, including firewall and CDN rules. DONE WHEN rule tests match the owner's policy for allowed and excluded paths and any contrary fetch evidence is resolved.
- [ ] 11.3 **User-requested access.** Review policies for `ChatGPT-User`, `Claude-User` and `Perplexity-User`. Keep private content behind authentication. DONE WHEN the audit records which controls each provider honours and signed-out requests cannot retrieve private content.
- [ ] 11.4 **Training choices.** Check `GPTBot`, `ClaudeBot` and `Google-Extended` rules against the owner's decision on each host. DONE WHEN rules match the approved policy and the audit records any effect on using pages as sources for answers.
- [ ] 11.5 **Google Search AI.** Review the effective Search generative AI setting in Search Console, including inherited settings and page preview rules. DONE WHEN dated evidence for each relevant property matches the owner's policy.
- [ ] 11.6 **Crawler identity.** Where a crawler receives special handling, use the provider's verification method. Avoid exceptions based on a name alone. DONE WHEN a test using only a claimed user-agent receives no bypass and private routes stay protected.
- [ ] 11.7 **Shared training signal.** Check each host's `robots.txt` for a `User-Agent: __usage_ai-training` group. Compare it with the owner's training decision and with the rules for named training crawlers. DONE WHEN the group is present or deliberately absent on every host, agrees with the recorded decision, and the audit lists which providers honour it on the audit date.
- [ ] 11.8 **Microsoft AI preferences.** Search pages and response headers for `noarchive` and `nocache` used to limit Bing or Copilot. Record the owner's separate training and grounding choices for Microsoft and compare them with the `ai-training` and `ai-grounding` preferences each host publishes for Bingbot. DONE WHEN each choice that differs from the default appears in `robots.txt` or on sampled pages in the syntax Microsoft documents, no choice rests on `noarchive` or `nocache` alone, and the audit records any temporary preference set in Bing Webmaster Tools.
- [ ] 11.9 **Other AI crawlers.** List the other AI agents seen in logs or named in the owner's policy, such as `Applebot-Extended`, `Meta-ExternalAgent`, `Meta-ExternalFetcher`, `CCBot` and `GoogleOther`. Check each rule against the vendor's current page. DONE WHEN every listed token is spelt as the vendor documents it, its rule matches the owner's policy, and the audit notes which agents may ignore robots.txt.
- [ ] 11.10 **Hosted agent browsers.** Record the owner's decision on browsers that AI agents drive at a user's request, such as `Google-Agent` and `Claude-Agent`. Check firewall, CDN and bot rules against each provider's published identity method. DONE WHEN a rules test gives a request with the token and a published address the decided treatment at each step of a key journey, and a request with the token alone receives no bypass.

## Task 12 of 15: Pictures, videos and shared links

START: when pages include discoverable media or link previews.

GOAL: help people recognise the right content without disclosing private information.

- [ ] 12.1 **Shared previews.** Inspect the initial HTML for a localised title, description, URL, type and image where supported. DONE WHEN the intended app or a safe preview test displays the right public content without session data or private details.
- [ ] 12.2 **Preview images.** Check the actual target apps' limits, image URL, format and crop. DONE WHEN each chosen client has a working public image that meets its limits or a tested fallback.
- [ ] 12.3 **Image alternatives.** Match text alternatives to image purpose, including linked images, charts and decoration. DONE WHEN meaningful images have an equivalent description, controls have a usable name and purely decorative `img` elements use `alt=""`.
- [ ] 12.4 **Image discovery.** Check essential public images in rendered HTML, including lazy and responsive variants. DONE WHEN a crawler can resolve a working `img` source without scrolling, with relevant nearby text and no unintended block.
- [ ] 12.5 **Video pages.** Where video search matters, check the public watch page, main video and thumbnail. DONE WHEN an indexable watch page embeds a prominent playable video with a stable, accessible thumbnail and consistent metadata.

## Task 13 of 15: Local businesses

START: when an eligible business serves customers in person.

GOAL: keep local listings accurate without exposing private addresses.

- [ ] 13.1 **Profiles.** Have the owner check eligibility, verification, category, contact information, photos and special hours for selected services. DONE WHEN the audit records dated evidence for each intended listing, with no unresolved duplicate or inaccurate profile.
- [ ] 13.2 **Consistent details.** Compare public business names, hours, phone numbers and visitor addresses or service areas across the site and profiles. DONE WHEN each location agrees with the owner's records and service-only locations expose no private street address.
- [ ] 13.3 **Honest reviews.** Review the request and response process against each platform's rules. Avoid incentives, pressure and filtering out unhappy customers. DONE WHEN approved examples invite eligible customers neutrally where permitted and responses reveal no private details.

## Task 14 of 15: External links and user content

START: when others publish content, offer promotions or supply links.

GOAL: keep paid placements clear and prevent abusive publishing.

- [ ] 14.1 **Paid links.** Check paid and affiliate links for `rel="sponsored"` or a supported alternative such as `nofollow`. Review reader-facing disclosures separately. DONE WHEN each sampled placement has the intended markup and any required visible disclosure.
- [ ] 14.2 **User links.** Inspect untrusted links in posts, profiles and comments for `ugc` or `nofollow` where appropriate. DONE WHEN a test post renders the configured relationship and cannot silently remove it.
- [ ] 14.3 **Link schemes.** Review link-building offers, exchange terms and outsourced content for manipulation or false guarantees. DONE WHEN there is no active manipulative placement or agreement to buy rankings.
- [ ] 14.4 **Spam response.** Check moderation, reporting and handling of suspicious bursts of new content. DONE WHEN a harmless test submission follows the intended review path and a moderator can remove it from public view.

## Task 15 of 15: Monitoring and regression tests

START: when maintaining or preparing a public site.

GOAL: catch regressions and measure results without overstating their cause.

- [ ] 15.1 **Regression tests.** Test representative public, excluded, restricted and missing URLs for status, title, canonical and indexing rules as applicable. DONE WHEN the test fails for a deliberately hidden public template and for a restricted fixture exposed by mistake.
- [ ] 15.2 **Visibility trends.** Compare dated indexing, query, click and impression reports. Keep provider-specific AI metrics separate. DONE WHEN the report states the period, scope, available metrics and gaps without adding overlapping totals.
- [ ] 15.3 **Review timing.** Log releases, recrawl dates, seasonality and other changes. Pick a follow-up date based on available data. DONE WHEN each comparison identifies its baseline and explains whether there is enough evidence to interpret it.
- [ ] 15.4 **Priorities for improvement.** Review pages with lost visibility, weak results for relevant queries or unmet visitor needs. DONE WHEN each proposed action links to a page group, evidence, a hypothesis and a follow-up measure.
- [ ] 15.5 **Manual actions and security.** Review Search Console reports for manual actions and security issues. Escalate live warnings to the owner. DONE WHEN dated reports show no unresolved action or warning and earlier incidents have documented outcomes.
- [ ] 15.6 **Page experience.** Review loading, responsiveness and layout stability for key templates using field data where available. DONE WHEN the audit compares results with performance targets and labels lab estimates and missing field data.
