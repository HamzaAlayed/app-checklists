# SEO and AI answers checklist: reasons and sources

The reason and the source of each item in [the SEO and AI answers checklist](../checklists/seo.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. Better words don't help a page that search engines can't open. Start: always, and before any code.

- **1.1 Audit file:** Write docs/seo-audit.md: the kinds of public pages, how many of each, who looks for them and in which words. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.2 What is found today:** Search for site: and the domain. Read Search Console and Bing Webmaster Tools if the owner gives you an export. Done when the audit says how many pages should be found and how many are. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **1.3 Words people use:** List ten to twenty real questions that these pages should answer, in the languages of the users. Think of newcomers and experts. Done when each question has one page that should answer it, or is marked as missing. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **1.4 AI answers today:** The owner asks the same questions in two or three AI chats and writes down which sites they name. Answers change from one try to the next, so ask each three times. Done when the audit has a small table with the date. (no source, a judgement call)
- **1.5 Order:** Mark each item below Applies, Already good, or Doesn't apply. Pages that can't be opened or found come first. Done when the owner has read it and said which tasks to start. (no source, a judgement call)

## 2. Pages that can be opened and found

A page that isn't in the index can't appear in search or in Google's AI answers. Start: always.

- **2.1 robots.txt:** It blocks no public page and none of the CSS or scripts that they need. Done when a test of each kind of page passes. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide); [Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))
- **2.2 Hidden by mistake:** No public page carries noindex, and none sends it in a header. Done when a script checks one page of each kind. ([Google, controls for AI answers](https://developers.google.com/search/docs/fundamentals/gen-ai-controls))
- **2.3 Kept out on purpose:** Test sites, search results inside the app, carts and account pages carry noindex or need a sign-in. robots.txt alone doesn't keep a page out. Done when the list of such pages is in the audit. ([Google, titles](https://developers.google.com/search/docs/appearance/title-link))
- **2.4 Right answer codes:** A missing page answers 404, a moved one redirects, a page that needs a sign-in answers 401 or sends people there. Done when a made-up address answers 404, not 200. ([Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))
- **2.5 Same page on a phone:** The phone version has the same text, headings, links and structured data as the wide one. Done when nothing important waits behind a tap that loads it. ([Google, phones first](https://developers.google.com/search/mobile-sites/faq))
- **2.6 Protection that blocks too much:** The firewall or bot protection lets the search engines' own crawlers in. Done when the logs show them getting 200. ([Perplexity, its crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md); no source, a judgement call)

## 3. Content without scripts

Google can run scripts, but it takes longer, and many other crawlers don't. Start: only if pages are built in the browser with JavaScript.

- **3.1 Text from the server:** Title, main text, links and prices are in the first HTML, by server rendering or pages made ahead. Done when they are there with scripts switched off. ([Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))
- **3.2 Real links:** Every link that matters is an a element with an href. No click handler takes its place. Done when a crawler that runs no scripts reaches each kind of page. ([Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))
- **3.3 No addresses after a hash:** Each page has its own address, without #. Done when opening the address directly shows the same page. ([Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))
- **3.4 Error screens:** A page that shows "not found" also answers 404, or carries noindex. Done when no error screen answers 200 without it. ([Google, JavaScript and search](https://developers.google.com/search/docs/ajax-crawling))

## 4. One address for each page

Copies of a page split its value and waste the crawler's time. Start: always.

- **4.1 One form:** Choose http or https, with or without www, with or without a last slash. The others redirect. Done when the four forms of the home page end at one address in one step. ([Google, duplicate addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls); [Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **4.2 Named address:** Each page names its own address in a canonical link, in full, and only once. Done when the check finds one per page, and it opens. ([Google, duplicate addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls))
- **4.3 Same signal everywhere:** Sitemap, canonical link and links inside the site all use the same address. Done when a script finds no mismatch. ([Google, duplicate addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls))
- **4.4 Filters and sorting:** Pages that differ only by filter, order or tracking tags name the main page as their address. Done when the number of addresses in the index stays close to the number of pages. ([Google, duplicate addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls))
- **4.5 Readable:** Addresses use words that a person understands, not numbers alone. Done when the owner can guess the page from its address. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **4.6 Moved pages:** Each old address redirects for good to its own new page, in one step, and stays for at least a year. Don't send them all to the home page. Done when a list of old addresses passes a test. ([Google, moving addresses](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes))

## 5. Links and the sitemap

Crawlers find pages by links first. A sitemap helps large and new sites. Start: always.

- **5.1 No page alone:** Every public page is linked from at least one other public page. Done when a crawl from the home page finds them all. ([Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable))
- **5.2 Link words:** The words of a link say what is behind it. No "click here". Done when a list of link texts makes sense on its own. ([Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **5.3 Sitemap:** It holds only public pages that answer 200, under their main address, with a true date of change. Google says small sites, up to about 500 pages, may not need one. Done when a script opens a sample, and all pass. ([Google, sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview))
- **5.4 Announced:** The sitemap is named in robots.txt. The owner adds it in Search Console and Bing Webmaster Tools. Done when both show it as read. ([Google, sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview); no source, a judgement call)
- **5.5 Told about changes:** If Bing and others matter, send new, changed and removed addresses with IndexNow. Google isn't on its list. Done when a changed page is sent once, and not again within five minutes. ([IndexNow, questions](https://www.indexnow.org/faq))

## 6. Titles, descriptions and headings

The title and the short text are what people see before they choose. Start: always.

- **6.1 Title:** Each page has its own, short and exact, with the name of the thing first and the site's name last. Done when no two public pages share one. ([Google, titles](https://developers.google.com/search/docs/appearance/title-link); [Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **6.2 Description:** One or two sentences on what this page holds. On sites with many pages, make it from the page's own data. Done when none is empty or the same as another. Google may still show other text. ([Google, descriptions](https://developers.google.com/search/docs/appearance/snippet))
- **6.3 Main heading:** One clear main heading that fits the title. Done when the two don't contradict each other. ([Google, titles](https://developers.google.com/search/docs/appearance/title-link))
- **6.4 Same language:** Title, description and heading are in the language of the page. Done when a sample in each language passes. ([Google, titles](https://developers.google.com/search/docs/appearance/title-link))
- **6.5 No word lists:** No row of keywords in titles, text or hidden places. Forget the keywords tag. Done when nothing reads as if it were written for a machine. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies); [Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide); [GEO study, 2024](https://arxiv.org/html/2311.09735v2))

## 7. Content worth naming

This is what Google asks for in search and in AI answers. The study on AI answers saw gains from facts, sources and quotes, and a loss from repeating keywords. Start: always.

- **7.1 Answer first:** The page answers its main question near the top, in plain sentences. Done when a reader finds the answer without scrolling on a phone. ([CXL, review of the research](https://cxl.com/blog/generative-engine-optimization/); no source, a judgement call)
- **7.2 Own knowledge:** Say something that others can't: own numbers, tests, photos, prices, experience. Done when each important page has at least one such thing. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide))
- **7.3 Facts with a source:** Numbers have a date and a source with a link. Never invent a number, a quote or a review to look trustworthy. Done when the owner can show where each one comes from. ([GEO study, 2024](https://arxiv.org/html/2311.09735v2); [CXL, review of the research](https://cxl.com/blog/generative-engine-optimization/))
- **7.4 Clear parts:** Headings that name what follows, short paragraphs, and a table where people compare. Done when a reader can find a part by its heading. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))
- **7.5 Kept true:** Prices, hours, names and rules are right. The page shows when it was last checked, if that matters. Done when there is an owner and a rhythm for the check. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))
- **7.6 Who stands behind it:** The site says who runs it and how to reach them. Done when the page is linked from every page. (no source, a judgement call)
- **7.7 No trick for machines:** No page written only for AI, no text cut into bits, no extra file promised to help with Google. An llms.txt does no harm, and Google doesn't use it. Done when the audit lists what was left out and why. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [CXL, review of the research](https://cxl.com/blog/generative-engine-optimization/))

## 8. Many pages made from data

Google counts many pages of little value as spam, however they are made. Start: only if pages are made from a database, a template or by AI.

- **8.1 A bar for each page:** Write down what a page must hold before it may be found, such as five true facts that aren't on the page above it. Done when a page under the bar carries noindex by itself. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies); no source, a judgement call)
- **8.2 No copies with another name:** No page for each town or word that says the same and leads to one place. Done when a sample of ten pages side by side shows real differences. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies))
- **8.3 Own words:** Text isn't copied or translated from other sites. Done when the source of each fact is stored. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies))
- **8.4 Room for browsing:** Lists lead from the general to the exact, with pages that people can walk through. Done when each made page is at most a few steps from the home page. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies); [Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable))
- **8.5 Start small:** Open a part first, watch how it is found, then open more. Done when the audit says what must be seen before the next part. (no source, a judgement call)

## 9. Languages and countries

Wrong language links are ignored, and a forced redirect can hide versions from people and crawlers. Start: only if the site has more than one language or country.

- **9.1 Own address:** Each language has its own address. A cookie alone doesn't change the language of a page. Done when each version opens directly. ([Google, sites in several languages](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites))
- **9.2 Language links:** Each version names itself and all the others with hreflang, in full addresses, and the others name it back. Done when a script finds no missing link back. ([Google, language versions](https://developers.google.com/search/docs/advanced/crawling/localized-versions))
- **9.3 Right codes:** Language code first, country second if needed, such as en-GB. Add x-default for everyone else. Done when a check finds no unknown code. ([Google, language versions](https://developers.google.com/search/docs/advanced/crawling/localized-versions))
- **9.4 No forced change:** Suggest the visitor's language. Don't send them there by force. Done when every version can be reached from anywhere. ([Google, sites in several languages](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites))
- **9.5 Checked translation:** A person who speaks the language reads the main pages. Half translated pages stay out of search. Done when the audit names who checked which language. (no source, a judgement call; [Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies))

## 10. Structured data

It can bring richer results. Google says that AI answers need no special markup. Start: only if a type fits what the page shows.

- **10.1 Right type:** Use the most exact type that fits, as JSON-LD, with the fields that it requires. Done when Google's test finds no error for each kind of page. ([Google, structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies))
- **10.2 Same as the page:** It says only what a visitor sees on that page. Done when a script compares name, price and date with the page. ([Google, structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies))
- **10.3 No false stars:** No review, rating or answer that isn't on the page and real. Done when the source of each rating is known. ([Google, structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies))
- **10.4 Kept up:** It changes with the data. Done when it is made from the same data as the page. ([Google, structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies); no source, a judgement call)

## 11. AI search crawlers

Search crawlers and training crawlers are separate, so a site can allow one and refuse the other. Start: always.

- **11.1 Decision:** Ask the owner two questions: may AI search show our pages, and may our pages train models? Done when both answers are written in the audit. ([OpenAI, its crawlers](https://developers.openai.com/api/docs/bots); [Anthropic, its crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler); [Google, controls for AI answers](https://developers.google.com/search/docs/fundamentals/gen-ai-controls))
- **11.2 Search crawlers:** To be named in AI answers, let OAI-SearchBot, Claude-SearchBot and PerplexityBot in. Done when robots.txt allows them, and the logs show 200. ([OpenAI, its crawlers](https://developers.openai.com/api/docs/bots); [Anthropic, its crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler); [Perplexity, its crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md))
- **11.3 Visits for a person:** ChatGPT-User, Claude-User and Perplexity-User come when somebody asks. Blocking them keeps your page out of that answer. Done when they get the public pages. ([OpenAI, its crawlers](https://developers.openai.com/api/docs/bots); [Anthropic, its crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler); [Perplexity, its crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md))
- **11.4 Training crawlers:** GPTBot, ClaudeBot and Google-Extended follow the owner's answer. Refusing Google-Extended doesn't change a place in Google Search. Done when robots.txt matches the decision, on every subdomain. ([OpenAI, its crawlers](https://developers.openai.com/api/docs/bots); [Anthropic, its crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler); [Google, controls for AI answers](https://developers.google.com/search/docs/fundamentals/gen-ai-controls))
- **11.5 Google's own setting:** Search Console has a setting for AI answers. The owner checks that it says what they want. Done when the setting is written in the audit. ([Google, controls for AI answers](https://developers.google.com/search/docs/fundamentals/gen-ai-controls); [Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide))
- **11.6 Real or fake:** Where the firewall lets a crawler through, check its name and its published addresses together. Done when a request with only the name doesn't get special treatment. ([Perplexity, its crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md))

## 12. Pictures and shared links

Many people first see a page as a preview in a chat. Start: only if pages are shared or show pictures.

- **12.1 Preview:** Title, short text and picture for each kind of page, in the page's language. Done when a test link in two chat apps shows them. ([Meta, pictures for shared links](https://developers.facebook.com/docs/sharing/webmasters/images); [Meta, WhatsApp link previews](https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/))
- **12.2 Picture size:** 1200 by 630 pixels suits most apps. Keep it under 600 KB, or WhatsApp may leave it out. Done when a script checks size and weight. ([Meta, pictures for shared links](https://developers.facebook.com/docs/sharing/webmasters/images); [Meta, WhatsApp link previews](https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/))
- **12.3 Words for pictures:** Pictures that carry meaning have a short alternative text and stand near the text about them. Done when each has one, and decoration has an empty one. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))

## 13. A local business

Google weighs how well a place fits, how near it is and how well known it is. Nobody can buy a better place. Start: only if customers come to a place, or the business serves an area.

- **13.1 Profile:** The owner claims and fills the Google and Bing business profiles: category, hours, special hours, photos. Done when both are complete, and the date is in the audit. ([Google, local ranking](https://support.google.com/business/answer/7091); [Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))
- **13.2 Same facts:** Name, address, phone and hours are the same on the site and in the profiles. Done when a comparison finds no difference. ([Google, local ranking](https://support.google.com/business/answer/7091); [Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))
- **13.3 Real reviews:** Ask all customers for a review, not only the happy ones, and answer them. Never write, buy or reward one. Done when the way of asking is written down. ([Google, local ranking](https://support.google.com/business/answer/7091); no source, a judgement call)

## 14. Links and content from others

Paid links that aren't marked and spam from users count against the site that shows them. Start: only if users can post, or the site pays or is paid for links.

- **14.1 Paid links:** Mark paid links as sponsored. Buy none to climb in search. Done when a list of such links is marked. ([Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies); [Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable))
- **14.2 Links from users:** Mark them as ugc or nofollow, and look at new accounts that post many. Done when a test post gets the mark. ([Google, links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies))
- **14.3 Offers of quick wins:** Refuse sellers of links, made-up mentions and guaranteed first places. Done when the audit says so in one line. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Google, spam policies](https://developers.google.com/search/docs/essentials/spam-policies))

## 15. Look back and keep

Changes take from hours to months to show, so numbers need patience. Start: always.

- **15.1 Tests:** A test in the pipeline checks title, canonical link, noindex and answer code for one page of each kind. Done when a pull request that hides the site from search fails. (no source, a judgement call)
- **15.2 Monthly look:** Once a month: pages found, searches, clicks, and which pages AI answers name, from Search Console and Bing. Done when the numbers are in one table with dates. ([Google, optimising for AI answers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview); [Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **15.3 Wait before judging:** Give a change a few weeks. Change one kind of thing at a time. Done when each entry says what changed and when. ([Google, SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))
- **15.4 What to improve:** Look at pages that are found and rarely chosen or named, and improve those first. Done when the next month's list comes from the numbers. ([Bing, AI performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview); no source, a judgement call)

## What the sources are

Google, Bing, OpenAI, Anthropic and Perplexity describe their own systems, so they are the best source on those and silent on how pages are chosen. The GEO study ran in 2023 on a test set-up of its own and on a small sample in Perplexity. Its gains show a direction, not a forecast, and pages already in first place lost with the same changes. CXL is a marketing company that sums up studies by others. "Five true facts" in the task on pages made from data is our own rule of thumb.
