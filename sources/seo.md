# SEO and AI answers checklist – reasons and sources

Numbers match the [SEO and AI answers checklist](../checklists/seo.md). Google's recommendations describe Google Search. Other providers have separate policies and reporting limits. Recheck live controls before changing them.

The audit format, evidence requirements and approval steps are project choices. Examples and suggested tests show one way to apply the linked guidance.

## 1. Audit first

- **1.1 Audit file.** The inventory defines which pages should be counted. Public access alone does not establish an intention to rank. [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical) · [Google content controls](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)
- **1.2 Index coverage.** Google warns that the operator can omit indexed URLs. Its indexing report helps explain exclusions. [Google site operator](https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site) · [Search Console indexing report](https://support.google.com/webmasters/answer/7440203?hl=en)
- **1.3 Search language.** Readers with different levels of expertise may search for the same thing using different words. [Google SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- **1.4 AI visibility.** Google measures visibility across supported features and Bing reports citations. A few prompts cannot measure overall coverage. [Search Console generative AI report](https://support.google.com/webmasters/answer/16984139?hl=en) · [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)
- **1.5 Priorities.** Project choice. Start with problems that expose data or affect entire sections before editing individual pages.

## 2. Crawling and indexing

- **2.1 robots.txt.** Google scopes the file to its origin and treats errors differently. A missing file can be intentional. [Google robots.txt rules](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) · [RFC 9309 robots exclusion](https://www.rfc-editor.org/rfc/rfc9309.html)
- **2.2 Accidental exclusions.** Google can receive indexing restrictions in HTML or HTTP headers, including headers for non-HTML files. [Google noindex guide](https://developers.google.com/search/docs/crawling-indexing/block-indexing) · [Google robots directives](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- **2.3 Deliberate exclusions.** A blocked URL can still appear in results. A crawler cannot obey a directive it cannot fetch, and exclusion cannot secure private content. [Google content controls](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share) · [Google noindex guide](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- **2.4 HTTP responses.** Search engines interpret HTTP responses before processing page content. Google treats 301 and 308 as permanent and 302, 303 and 307 as temporary for indexing. Repeated server errors can slow crawling. [Google HTTP status handling](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) · [Google redirect types](https://developers.google.com/search/docs/crawling-indexing/301-redirects) · [RFC 9110 HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- **2.5 Mobile content.** Google indexes the mobile version. Different layouts are fine if essential content remains available. [Google mobile indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
- **2.6 Crawler access.** A successful status alone can hide an interstitial. URL Inspection distinguishes a live fetch from stored index evidence. [Search Console URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en) · [Google crawler verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests)
- **2.7 Indexed versus live.** A passing live test cannot demonstrate inclusion in the index or which duplicate the engine selected. [Search Console URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en)

## 3. JavaScript and discovery

- **3.1 Rendered content.** Google can render scripts after fetching. Server rendering can also serve clients that do not run scripts. [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- **3.2 Real links.** Google can discover anchors inserted by script but cannot reliably follow event handlers alone. [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- **3.3 Direct URLs.** Hash-based routes can leave different pages sharing a single fetched address. [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- **3.4 Missing routes.** Google documents redirecting to a real 404 or adding an exclusion for client-rendered soft errors. [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Google HTTP status handling](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)
- **3.5 Rendering failures.** Blocked resources and reliance on local state can leave the crawler with only a shell. [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Google mobile indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)

## 4. Preferred URLs and moves

- **4.1 Preferred origin.** Google generally prefers HTTPS. Host and trailing slash choices depend on which paths really are equivalent. [Google canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Google URL structure](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- **4.2 Canonical target.** Canonical declarations are preferences. Conflicting tags or a target with different content weaken the signal. [Google canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- **4.3 Consistent URLs.** Consistent hints help the engine recognise which duplicate the site prefers. [Google canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- **4.4 Filters and sorting.** Facets can create an enormous crawl space. Pointing every filter to a broader page can discard meaningful distinctions. [Google faceted navigation](https://developers.google.com/crawling/docs/faceted-navigation) · [Google canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- **4.5 Stable paths.** Descriptive words help people interpret links. Numeric identifiers alone do not justify a migration. [Google URL structure](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- **4.6 Permanent moves.** Google advises keeping move redirects long enough to transfer signals. Sending every obsolete address to the home page can produce soft errors. [Google site migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Google HTTP status handling](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)
- **4.7 Migration checks.** Testing replacements alone misses inherited exclusions and loss of access to reports for the old site. [Google site migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

## 5. Links and sitemaps

- **5.1 Reachable pages.** Google recommends at least one internal link to pages the publisher cares about. [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- **5.2 Link text.** Descriptive anchors and the surrounding sentence tell readers and crawlers what to expect. [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- **5.3 Sitemap contents.** Google accepts several sitemap formats. Dates are optional and must reflect significant updates to be useful. [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **5.4 Sitemap discovery.** These are alternative submission methods. A successful fetch does not promise indexing. [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **5.5 IndexNow.** Participating engines acknowledge submissions independently of indexing. Key placement affects which paths can be submitted. [IndexNow protocol](https://www.indexnow.org/documentation) · [IndexNow FAQ](https://www.indexnow.org/faq)
- **5.6 Pagination.** Search crawlers generally follow anchors without pressing buttons or scrolling to request another batch. [Google pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- **5.7 Broken destinations.** Direct links reduce the cost of repeated redirects and keep the destination usable after a move. [Google site migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)

## 6. Titles, descriptions and headings

- **6.1 Document title.** Google may generate the displayed title from several signals. There is no fixed brand position or character limit. [Google title links](https://developers.google.com/search/docs/appearance/title-link)
- **6.2 Descriptions.** Google often builds snippets from the content itself. A useful summary can be generated from page data. [Google snippets](https://developers.google.com/search/docs/appearance/snippet)
- **6.3 Main heading.** Google considers prominent visible text as well as titles. A fixed heading count is unnecessary for this test. [Google title links](https://developers.google.com/search/docs/appearance/title-link)
- **6.4 Language.** A mismatch between a title and its content can lead Google to choose other text. [Google title links](https://developers.google.com/search/docs/appearance/title-link) · [Google multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **6.5 Keyword stuffing.** Google prohibits keyword stuffing and distinguishes deceptive hidden content from legitimate accessible text. [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **6.6 Preview rules.** Page and text controls have different scopes. Restricting snippets can also affect Google's AI features. [Google robots directives](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) · [Google AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)

## 7. Useful, trustworthy content

- **7.1 Purpose.** Promotional overlays can hide useful content. Required consent or age checks can serve a legitimate purpose. [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) · [Google interstitial guidance](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials)
- **7.2 Distinct value.** Google asks publishers to consider originality and added value when evaluating a page. [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **7.3 Evidence.** Clear sourcing helps readers assess reliability. Verification may use confidential records without publishing them. [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **7.4 Navigation within pages.** Organised content helps people scan and interpret longer answers. A table is optional. [Google SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- **7.5 Current facts.** Changing a date without a substantive update can create a misleading impression of freshness. [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **7.6 Accountability.** Google encourages clear authorship where appropriate. Contact and correction paths are project trust checks. [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **7.7 Machine-only content.** Google Search needs no special AI file or schema. Other consumers may use such files, so review their actual purpose. [Google AI optimisation guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)

## 8. Pages generated at scale

- **8.1 Publication criteria.** Project-specific quality tests work better than a fixed word or fact count. Google evaluates the value of scaled content. [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) · [Google helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- **8.2 Near duplicates.** Google's doorway rules cover pages made to capture similar queries without a useful destination of their own. [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **8.3 Source rights and accuracy.** Scraping and automated rewrites with little added value can violate search policies. Rights clearance is a separate owner check. [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **8.4 Browsing paths.** A browsable hierarchy helps discovery without a universal maximum click count. [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- **8.5 Staged release.** Project choice. A pilot limits the number of pages affected by a bad template.

## 9. Languages and regions

- **9.1 Distinct URLs.** Google may miss versions served only through browser preferences or location detection. [Google multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **9.2 Alternate links.** A single supported method can suffice. Google may ignore unpaired annotations. [Google localised versions](https://developers.google.com/search/docs/specialty/international/localized-versions)
- **9.3 Locale codes.** A country alone cannot identify the language. The fallback is optional. [Google localised versions](https://developers.google.com/search/docs/specialty/international/localized-versions)
- **9.4 Language choice.** Forced redirection can hide a version from crawlers and people whose preferred language differs from their location. [Google multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **9.5 Translation quality.** Translating navigation alone can leave the main text duplicated. Human review is a project safeguard. [Google multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- **9.6 Local canonicals.** Google recommends selecting a canonical in the same language where possible. A global default can suppress intended local pages. [Google canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Google localised versions](https://developers.google.com/search/docs/specialty/international/localized-versions)

## 10. Structured data

- **10.1 Type and format.** Google's rich result tests cover supported features. Schema.org validation checks broader syntax and vocabulary. Neither guarantees display. [Google structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Schema.org validator](https://schema.org/docs/validator.html)
- **10.2 Visible facts.** Syntactically valid markup can still misrepresent what a page contains. [Google structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- **10.3 Ratings and reviews.** Google excludes self-serving review snippets for an organisation or local business reviewing itself, including through embedded widgets. [Google review snippets](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)
- **10.4 Freshness.** Separate caches can leave stale facts in search even when the visible content looks correct. [Google structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

## 11. AI search and model training

- **11.1 Owner policy.** Providers group uses differently. Google separates Search AI controls from the token covering specified training and non-Search uses. [Google AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) · [OpenAI crawler guide](https://developers.openai.com/api/docs/bots) · [Anthropic crawler guide](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
- **11.2 Search crawlers.** These agents support discovery in their respective products. Allowing access cannot guarantee a citation. [OpenAI crawler guide](https://developers.openai.com/api/docs/bots) · [Anthropic crawler guide](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Perplexity crawler guide](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- **11.3 User-requested access.** User-triggered retrieval is distinct from crawling. OpenAI says robots rules may not apply to these requests. Other providers document their own controls. [OpenAI crawler guide](https://developers.openai.com/api/docs/bots) · [Anthropic crawler guide](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Perplexity crawler guide](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- **11.4 Training choices.** Google-Extended is a product token covering specified training and non-Search grounding uses. It does not control ordinary Search ranking. [OpenAI crawler guide](https://developers.openai.com/api/docs/bots) · [Anthropic crawler guide](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Google-Extended](https://developers.google.com/crawling/docs/google-extended)
- **11.5 Google Search AI.** A property can inherit its parent's choice. This control covers specified features in Search and Discover. Model training has separate controls. [Search Console AI settings](https://support.google.com/webmasters/answer/16908024?hl=en) · [Google AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)
- **11.6 Crawler identity.** User-agent strings can be copied. Verification options differ, and some providers may not offer stable address ranges. [Google crawler verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) · [Perplexity crawler guide](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [Anthropic crawler guide](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

## 12. Pictures, videos and shared links

- **12.1 Shared previews.** Open Graph defines the core properties. Individual clients decide what to display and may rely on early HTML. [Open Graph protocol](https://ogp.me/) · [WhatsApp link previews](https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/)
- **12.2 Preview images.** WhatsApp recommends an absolute URL, under 600 KB, width at least 300 px and aspect ratio no wider than 4 to 1. Other apps differ. [WhatsApp link previews](https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/)
- **12.3 Image alternatives.** The same picture can be informative or decorative depending on context. Complex diagrams may need a longer equivalent nearby. [W3C image alternatives](https://www.w3.org/WAI/tutorials/images/decision-tree/)
- **12.4 Image discovery.** Google discovers images from HTML image elements. A CSS background alone is unreliable for image search. [Google image SEO](https://developers.google.com/search/docs/appearance/google-images)
- **12.5 Video pages.** Google distinguishes a page dedicated to watching a video from a page with a supplementary clip. [Google video SEO](https://developers.google.com/search/docs/appearance/video)

## 13. Local businesses

- **13.1 Profiles.** Google Business Profile and Bing Places are separate services. The owner decides where a listing is useful. [Google Business Profile](https://support.google.com/business/answer/7091?hl=en) · [Bing Places](https://blogs.bing.com/search/2025/10/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners%2C-Powered-by-Research/)
- **13.2 Consistent details.** Google asks service-area businesses without a customer-facing location to hide the business address. [Google business guidelines](https://support.google.com/business/answer/3038177?hl=en)
- **13.3 Honest reviews.** Google Maps prohibits paid, fabricated and selectively solicited positive reviews. [Google Maps review policies](https://support.google.com/contributionpolicy/answer/7400114?hl=en)

## 14. External links and user content

- **14.1 Paid links.** Google prefers sponsored for paid links. Search markup alone cannot inform readers about a commercial relationship. [Google link qualifiers](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) · [US FTC endorsement guidance](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- **14.2 User links.** Google supports marking links from user submissions. An attribute alone does not moderate abuse. [Google link qualifiers](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) · [Google abuse prevention](https://developers.google.com/search/docs/monitor-debug/prevent-abuse)
- **14.3 Link schemes.** Google identifies several kinds of link manipulation and deceptive third-party publishing as spam. [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- **14.4 Spam response.** Early review of untrusted submissions reduces opportunities for spam to accumulate on public hosts. [Google abuse prevention](https://developers.google.com/search/docs/monitor-debug/prevent-abuse)

## 15. Monitoring and regression tests

- **15.1 Regression tests.** Project choice. Test both directions of a visibility change using safe fixtures. [Google Search technical requirements](https://developers.google.com/search/docs/essentials/technical) · [Google content controls](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)
- **15.2 Visibility trends.** Google AI data overlaps broader performance reporting. Bing citations describe appearances within supported experiences, not visits. [Search Console generative AI report](https://support.google.com/webmasters/answer/16984139?hl=en) · [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)
- **15.3 Review timing.** Search changes can take different amounts of time. Demand and reporting changes can also move the numbers. [Google SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) · [Google traffic diagnosis](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
- **15.4 Priorities for improvement.** Breaking results down by page and query helps distinguish changing demand from a site problem. [Google traffic diagnosis](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
- **15.5 Manual actions and security.** Policy actions and signs of compromise have different reports and remedies. A lack of access cannot establish a clean result. [Search Console manual actions](https://support.google.com/webmasters/answer/9044175?hl=en) · [Search Console security issues](https://support.google.com/webmasters/answer/9044101?hl=en)
- **15.6 Page experience.** Core Web Vitals describe user experience. Good scores alone do not ensure visibility. [Google Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)
