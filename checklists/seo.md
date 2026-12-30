# SEO and AI answers checklist for any project: 15 tasks for Claude Code

A general checklist for being found in search engines and named in AI answers. It knows nothing about this project, so audit first and skip what is already good. Nobody can promise a first place, and this list doesn't.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Say what was checked and how, before and after. A test page or a script beats an opinion.
6. Never invent facts, numbers, quotes, reviews or people to fill a page. Leave the gap and tell the owner.
7. Don't publish, delete or hide pages, change robots.txt on the live site, or sign in to Search Console without the owner's word. Those are their accounts.
8. Write for the reader. If a change helps only a machine, leave it out.

## Task 1 of 15: Audit first

START: always, and before any code.
GOAL: a short audit, so work goes to the pages people look for.

- [ ] 1.1 **Audit file.** Write docs/seo-audit.md: the kinds of public pages, how many of each, who looks for them and in which words. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **What is found today.** Search for site: and the domain. Read Search Console and Bing Webmaster Tools if the owner gives you an export. DONE WHEN the audit says how many pages should be found and how many are.
- [ ] 1.3 **Words people use.** List ten to twenty real questions that these pages should answer, in the languages of the users. Think of newcomers and experts. DONE WHEN each question has one page that should answer it, or is marked as missing.
- [ ] 1.4 **AI answers today.** The owner asks the same questions in two or three AI chats and writes down which sites they name. Answers change from one try to the next, so ask each three times. DONE WHEN the audit has a small table with the date.
- [ ] 1.5 **Order.** Mark each item below Applies, Already good, or Doesn't apply. Pages that can't be opened or found come first. DONE WHEN the owner has read it and said which tasks to start.

## Task 2 of 15: Pages that can be opened and found

START: always.
GOAL: search engines can open every public page, and no private one.

- [ ] 2.1 **robots.txt.** It blocks no public page and none of the CSS or scripts that they need. DONE WHEN a test of each kind of page passes.
- [ ] 2.2 **Hidden by mistake.** No public page carries noindex, and none sends it in a header. DONE WHEN a script checks one page of each kind.
- [ ] 2.3 **Kept out on purpose.** Test sites, search results inside the app, carts and account pages carry noindex or need a sign-in. robots.txt alone doesn't keep a page out. DONE WHEN the list of such pages is in the audit.
- [ ] 2.4 **Right answer codes.** A missing page answers 404, a moved one redirects, a page that needs a sign-in answers 401 or sends people there. DONE WHEN a made-up address answers 404, not 200.
- [ ] 2.5 **Same page on a phone.** The phone version has the same text, headings, links and structured data as the wide one. DONE WHEN nothing important waits behind a tap that loads it.
- [ ] 2.6 **Protection that blocks too much.** The firewall or bot protection lets the search engines' own crawlers in. DONE WHEN the logs show them getting 200.

## Task 3 of 15: Content without scripts

START: only if pages are built in the browser with JavaScript.
GOAL: the main text is in what the server sends.

- [ ] 3.1 **Text from the server.** Title, main text, links and prices are in the first HTML, by server rendering or pages made ahead. DONE WHEN they are there with scripts switched off.
- [ ] 3.2 **Real links.** Every link that matters is an a element with an href. No click handler takes its place. DONE WHEN a crawler that runs no scripts reaches each kind of page.
- [ ] 3.3 **No addresses after a hash.** Each page has its own address, without #. DONE WHEN opening the address directly shows the same page.
- [ ] 3.4 **Error screens.** A page that shows "not found" also answers 404, or carries noindex. DONE WHEN no error screen answers 200 without it.

## Task 4 of 15: One address for each page

START: always.
GOAL: each page has one address, and old ones lead to it.

- [ ] 4.1 **One form.** Choose http or https, with or without www, with or without a last slash. The others redirect. DONE WHEN the four forms of the home page end at one address in one step.
- [ ] 4.2 **Named address.** Each page names its own address in a canonical link, in full, and only once. DONE WHEN the check finds one per page, and it opens.
- [ ] 4.3 **Same signal everywhere.** Sitemap, canonical link and links inside the site all use the same address. DONE WHEN a script finds no mismatch.
- [ ] 4.4 **Filters and sorting.** Pages that differ only by filter, order or tracking tags name the main page as their address. DONE WHEN the number of addresses in the index stays close to the number of pages.
- [ ] 4.5 **Readable.** Addresses use words that a person understands, not numbers alone. DONE WHEN the owner can guess the page from its address.
- [ ] 4.6 **Moved pages.** Each old address redirects for good to its own new page, in one step, and stays for at least a year. Don't send them all to the home page. DONE WHEN a list of old addresses passes a test.

## Task 5 of 15: Links and the sitemap

START: always.
GOAL: every public page can be reached, and changes are announced.

- [ ] 5.1 **No page alone.** Every public page is linked from at least one other public page. DONE WHEN a crawl from the home page finds them all.
- [ ] 5.2 **Link words.** The words of a link say what is behind it. No "click here". DONE WHEN a list of link texts makes sense on its own.
- [ ] 5.3 **Sitemap.** It holds only public pages that answer 200, under their main address, with a true date of change. Google says small sites, up to about 500 pages, may not need one. DONE WHEN a script opens a sample, and all pass.
- [ ] 5.4 **Announced.** The sitemap is named in robots.txt. The owner adds it in Search Console and Bing Webmaster Tools. DONE WHEN both show it as read.
- [ ] 5.5 **Told about changes.** If Bing and others matter, send new, changed and removed addresses with IndexNow. Google isn't on its list. DONE WHEN a changed page is sent once, and not again within five minutes.

## Task 6 of 15: Titles, descriptions and headings

START: always.
GOAL: a person knows from the result whether the page is for them.

- [ ] 6.1 **Title.** Each page has its own, short and exact, with the name of the thing first and the site's name last. DONE WHEN no two public pages share one.
- [ ] 6.2 **Description.** One or two sentences on what this page holds. On sites with many pages, make it from the page's own data. DONE WHEN none is empty or the same as another. Google may still show other text.
- [ ] 6.3 **Main heading.** One clear main heading that fits the title. DONE WHEN the two don't contradict each other.
- [ ] 6.4 **Same language.** Title, description and heading are in the language of the page. DONE WHEN a sample in each language passes.
- [ ] 6.5 **No word lists.** No row of keywords in titles, text or hidden places. Forget the keywords tag. DONE WHEN nothing reads as if it were written for a machine.

## Task 7 of 15: Content worth naming

START: always.
GOAL: each important page answers its question better than what is already there.

- [ ] 7.1 **Answer first.** The page answers its main question near the top, in plain sentences. DONE WHEN a reader finds the answer without scrolling on a phone.
- [ ] 7.2 **Own knowledge.** Say something that others can't: own numbers, tests, photos, prices, experience. DONE WHEN each important page has at least one such thing.
- [ ] 7.3 **Facts with a source.** Numbers have a date and a source with a link. Never invent a number, a quote or a review to look trustworthy. DONE WHEN the owner can show where each one comes from.
- [ ] 7.4 **Clear parts.** Headings that name what follows, short paragraphs, and a table where people compare. DONE WHEN a reader can find a part by its heading.
- [ ] 7.5 **Kept true.** Prices, hours, names and rules are right. The page shows when it was last checked, if that matters. DONE WHEN there is an owner and a rhythm for the check.
- [ ] 7.6 **Who stands behind it.** The site says who runs it and how to reach them. DONE WHEN the page is linked from every page.
- [ ] 7.7 **No trick for machines.** No page written only for AI, no text cut into bits, no extra file promised to help with Google. An llms.txt does no harm, and Google doesn't use it. DONE WHEN the audit lists what was left out and why.

## Task 8 of 15: Many pages made from data

START: only if pages are made from a database, a template or by AI.
GOAL: every page is useful alone, and thin ones stay out of search.

- [ ] 8.1 **A bar for each page.** Write down what a page must hold before it may be found, such as five true facts that aren't on the page above it. DONE WHEN a page under the bar carries noindex by itself.
- [ ] 8.2 **No copies with another name.** No page for each town or word that says the same and leads to one place. DONE WHEN a sample of ten pages side by side shows real differences.
- [ ] 8.3 **Own words.** Text isn't copied or translated from other sites. DONE WHEN the source of each fact is stored.
- [ ] 8.4 **Room for browsing.** Lists lead from the general to the exact, with pages that people can walk through. DONE WHEN each made page is at most a few steps from the home page.
- [ ] 8.5 **Start small.** Open a part first, watch how it is found, then open more. DONE WHEN the audit says what must be seen before the next part.

## Task 9 of 15: Languages and countries

START: only if the site has more than one language or country.
GOAL: each person gets the version in their language.

- [ ] 9.1 **Own address.** Each language has its own address. A cookie alone doesn't change the language of a page. DONE WHEN each version opens directly.
- [ ] 9.2 **Language links.** Each version names itself and all the others with hreflang, in full addresses, and the others name it back. DONE WHEN a script finds no missing link back.
- [ ] 9.3 **Right codes.** Language code first, country second if needed, such as en-GB. Add x-default for everyone else. DONE WHEN a check finds no unknown code.
- [ ] 9.4 **No forced change.** Suggest the visitor's language. Don't send them there by force. DONE WHEN every version can be reached from anywhere.
- [ ] 9.5 **Checked translation.** A person who speaks the language reads the main pages. Half translated pages stay out of search. DONE WHEN the audit names who checked which language.

## Task 10 of 15: Structured data

START: only if a type fits what the page shows.
GOAL: the page's facts can be read by machines, and they are true.

- [ ] 10.1 **Right type.** Use the most exact type that fits, as JSON-LD, with the fields that it requires. DONE WHEN Google's test finds no error for each kind of page.
- [ ] 10.2 **Same as the page.** It says only what a visitor sees on that page. DONE WHEN a script compares name, price and date with the page.
- [ ] 10.3 **No false stars.** No review, rating or answer that isn't on the page and real. DONE WHEN the source of each rating is known.
- [ ] 10.4 **Kept up.** It changes with the data. DONE WHEN it is made from the same data as the page.

## Task 11 of 15: AI search crawlers

START: always.
GOAL: the owner has decided which AI services may read the site.

- [ ] 11.1 **Decision.** Ask the owner two questions: may AI search show our pages, and may our pages train models? DONE WHEN both answers are written in the audit.
- [ ] 11.2 **Search crawlers.** To be named in AI answers, let OAI-SearchBot, Claude-SearchBot and PerplexityBot in. DONE WHEN robots.txt allows them, and the logs show 200.
- [ ] 11.3 **Visits for a person.** ChatGPT-User, Claude-User and Perplexity-User come when somebody asks. Blocking them keeps your page out of that answer. DONE WHEN they get the public pages.
- [ ] 11.4 **Training crawlers.** GPTBot, ClaudeBot and Google-Extended follow the owner's answer. Refusing Google-Extended doesn't change a place in Google Search. DONE WHEN robots.txt matches the decision, on every subdomain.
- [ ] 11.5 **Google's own setting.** Search Console has a setting for AI answers. The owner checks that it says what they want. DONE WHEN the setting is written in the audit.
- [ ] 11.6 **Real or fake.** Where the firewall lets a crawler through, check its name and its published addresses together. DONE WHEN a request with only the name doesn't get special treatment.

## Task 12 of 15: Pictures and shared links

START: only if pages are shared or show pictures.
GOAL: a link looks right in a chat, and pictures can be found.

- [ ] 12.1 **Preview.** Title, short text and picture for each kind of page, in the page's language. DONE WHEN a test link in two chat apps shows them.
- [ ] 12.2 **Picture size.** 1200 by 630 pixels suits most apps. Keep it under 600 KB, or WhatsApp may leave it out. DONE WHEN a script checks size and weight.
- [ ] 12.3 **Words for pictures.** Pictures that carry meaning have a short alternative text and stand near the text about them. DONE WHEN each has one, and decoration has an empty one.

## Task 13 of 15: A local business

START: only if customers come to a place, or the business serves an area.
GOAL: maps, search and the site say the same.

- [ ] 13.1 **Profile.** The owner claims and fills the Google and Bing business profiles: category, hours, special hours, photos. DONE WHEN both are complete, and the date is in the audit.
- [ ] 13.2 **Same facts.** Name, address, phone and hours are the same on the site and in the profiles. DONE WHEN a comparison finds no difference.
- [ ] 13.3 **Real reviews.** Ask all customers for a review, not only the happy ones, and answer them. Never write, buy or reward one. DONE WHEN the way of asking is written down.

## Task 14 of 15: Links and content from others

START: only if users can post, or the site pays or is paid for links.
GOAL: nobody else's spam harms the site.

- [ ] 14.1 **Paid links.** Mark paid links as sponsored. Buy none to climb in search. DONE WHEN a list of such links is marked.
- [ ] 14.2 **Links from users.** Mark them as ugc or nofollow, and look at new accounts that post many. DONE WHEN a test post gets the mark.
- [ ] 14.3 **Offers of quick wins.** Refuse sellers of links, made-up mentions and guaranteed first places. DONE WHEN the audit says so in one line.

## Task 15 of 15: Look back and keep

START: always.
GOAL: the owner sees what changed, and nothing breaks quietly.

- [ ] 15.1 **Tests.** A test in the pipeline checks title, canonical link, noindex and answer code for one page of each kind. DONE WHEN a pull request that hides the site from search fails.
- [ ] 15.2 **Monthly look.** Once a month: pages found, searches, clicks, and which pages AI answers name, from Search Console and Bing. DONE WHEN the numbers are in one table with dates.
- [ ] 15.3 **Wait before judging.** Give a change a few weeks. Change one kind of thing at a time. DONE WHEN each entry says what changed and when.
- [ ] 15.4 **What to improve.** Look at pages that are found and rarely chosen or named, and improve those first. DONE WHEN the next month's list comes from the numbers.
