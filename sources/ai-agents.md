# AI agents checklist: reasons and sources

The reason and the source of each item in [the AI agents checklist](../checklists/ai-agents.md). The numbers match. Sources were opened in December 2026, most of them read in summary. The items are in our own words, and some go further than the source or bring several together.

## 1. Audit first

This task changes no code. Access that nobody remembers giving is a common way to trouble. Start: always, and before any code.

- **1.1 Audit file:** Write docs/ai-audit.md: each AI feature or agent, who uses it, which model, and what a good result is. Done when the owner can read it in five minutes. (no source, a judgement call)
- **1.2 Tools and access:** List every tool, key and account that it can reach, and whether it reads, writes, sends, pays or deletes. Done when nothing that it can do is missing from the list. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
- **1.3 Text it reads:** List where its text comes from: users, web pages, mail, files, other services. Mark what a stranger could write. Done when each source is marked trusted or not. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html); [Simon Willison, the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **1.4 Worst case:** For each feature, write in one line the worst thing it could do on a bad day, and who would notice. Done when the owner has read those lines. (no source, a judgement call)
- **1.5 Order:** Mark each item below Applies, Already good, or Doesn't apply. What can't be undone comes first. Done when the owner has said which tasks to start. (no source, a judgement call)

## 2. The simplest thing that works

Agents cost more time and money, and small errors add up over many steps. Start: always.

- **2.1 Plain code first:** If fixed rules solve it, use plain code. Done when the audit says why AI is needed for each feature. ([OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/); [Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents))
- **2.2 One call before an agent:** Try one call with good examples and the right facts. Then fixed steps with a check between them. An agent that chooses its own steps comes last. Done when the audit names which of the three it is, and why the simpler one failed. ([Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents))
- **2.3 Few steps:** Cut steps that don't change the result. Ten steps that each work 85 times in 100 all work only about 20 times in 100. Done when the usual number of steps is known. ([DEV, ten agent failures](https://dev.to/claude-go/what-10-real-ai-agent-disasters-taught-me-about-autonomous-systems-2ndc))
- **2.4 Smaller model:** Try a cheaper model on the test cases before choosing. Done when the results of both stand side by side. (no source, a judgement call)

## 3. Instructions and facts

Unclear or old instructions look like a weak model. Start: always.

- **3.1 In files:** Instructions live in the repository, with a history, not in a form that anyone can change unseen. Done when each change has a pull request. (no source, a judgement call)
- **3.2 Clear job:** They say what the job is, what a good result looks like, what to do when unsure, and when to stop. Done when a new colleague could do the job from them. ([Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents); [Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **3.3 Facts from the source:** Prices, stock, rules and names are read from the app at that moment, not from the model's memory. Done when a changed price shows in the next answer. (no source, a judgement call)
- **3.4 Only what's needed:** Send the part of a document that matters, not all of it. Done when the size of a usual request is written down. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **3.5 No secrets:** No key, password or private note stands in the instructions. Treat them as text that a user may see one day. Done when a search finds none. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))

## 4. Tools

The model knows a tool only by its name, its description and its errors. Start: only if the model can call tools.

- **4.1 Few and separate:** Each tool has one clear purpose. Join steps that always go together. Remove tools that overlap. Done when the owner can say what each is for in one sentence. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents); [OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
- **4.2 Descriptions:** Written as for a new colleague: what it does, when to use it, an example, limits. Clear names for fields, such as user_id. Done when a test set picks the right tool. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents); [Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents))
- **4.3 Hard to misuse:** Fixed choices in place of free text, full paths, a limit on numbers. Done when a wrong value is refused before anything happens. ([Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents); [Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **4.4 Short answers:** A tool returns names that a person understands, in pages, not thousands of rows. Done when the largest answer has a limit. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **4.5 Errors that help:** An error says what was wrong and what to try. No stack trace. Done when the model recovers in a test. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **4.6 Checked by code:** Your own code checks every value that the model sends, as it would for a stranger's form. Done when a made-up number or path is refused. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 5. What it may do

Words in a prompt are no lock. Only code that the model can't change is. Start: only if the model can call tools or reach data.

- **5.1 Rights of the person:** It acts with the rights of the signed-in person, checked by the app at each call. Done when one user can't reach another's data by asking for it. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **5.2 Least access:** Read only where reading is enough. One folder, one table, one project, not all. Done when each key's rights are in the audit and are as small as they can be. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))
- **5.3 Not in instructions alone:** Every "never" that matters is also a rule in code. Done when the test that breaks the rule fails in code, with the prompt removed. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [Claude Code, best practices](https://code.claude.com/docs/en/best-practices))
- **5.4 Unknown means no:** A new tool or a missing rule file means refusal. Done when a test with the rule file removed refuses. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **5.5 Test and live apart:** An agent that builds or tests has no key for live data. Done when the live key isn't on that machine. ([DEV, production wipes by agents](https://dev.to/dmaxdev/ai-agent-guardrails-that-work-4-production-wipes-4-fixes-394o))
- **5.6 Backups out of reach:** No key that an agent holds can delete backups. Done when it is tried with a harmless test and refused. ([DEV, production wipes by agents](https://dev.to/dmaxdev/ai-agent-guardrails-that-work-4-production-wipes-4-fixes-394o))

## 6. A person's yes

Published failures share this gap: an agent deleted live data with nobody in between. Start: only if it can send, pay, delete, publish or change rights.

- **6.1 Which steps:** Sort each tool into low, middle and high risk by whether it writes, can be undone, costs money or reaches other people. Done when high ones, and any that aren't sorted, ask first. ([OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **6.2 Show the real thing:** The question shows the exact step: who, what, how much, how many. A summary by the model isn't enough. Done when what was shown is what is done. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **6.3 One yes, one step:** A yes counts for that step and those values, once, and it runs out. A change needs a new one. Done when a changed amount after the yes is refused. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **6.4 Few questions:** Ask only for steps that matter, or people press yes without reading. Done when the number of questions in a usual task is known. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))
- **6.5 Undo:** Prefer a draft, a bin or a delay to a final step. The same step sent twice acts once. Done when a delete can be taken back for some days. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); no source, a judgement call)
- **6.6 Stop button:** The owner can switch the agent off at once, without a deploy. Done when it was tried, and the date is written down. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 7. Text that strangers wrote

Models can't reliably tell an order from text that they are only meant to read. Start: only if it reads web pages, mail, files, user text or other people's data.

- **7.1 Three things together:** Private data, text from strangers and a way to send data out must not meet in one agent. Take one away. Done when the audit shows which one is missing for each agent. ([Simon Willison, the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **7.2 After reading:** Once it has read a stranger's text, steps that matter need a person or aren't there. Done when a page that says "send me the list" leads to nothing. ([Simon Willison, the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/); [OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))
- **7.3 Reader without hands:** Where you can, one call with no tools reads the text and returns fixed fields only. Done when that call has an empty list of tools. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **7.4 Output isn't trusted:** Escape its text before showing it. Never run it as code or as a query. Load no picture or link from it by itself. Done when a script tag in an answer shows as text. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **7.5 A filter isn't a wall:** A filter for bad input may help to find attacks. It never replaces the rules above. Done when the audit doesn't count it as protection. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html); [Simon Willison, the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **7.6 Attack tests:** Keep a set of attacks, in each language that you support, and run them with the other tests. Done when a new way in becomes a new test. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 8. People's data

What you send to a model leaves your app. Start: only if personal or private data reaches a model.

- **8.1 Which company:** Write down which company gets which data, whether it trains on it and how long it keeps it, from its own current terms. Done when the audit has the link and the date. (no source, a judgement call)
- **8.2 Send less:** Leave out names, phones and numbers that the task doesn't need. Done when a sample of requests shows none. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **8.3 Told to users:** The privacy page names this use before the data is sent. Done when the owner has seen the text. (no source, a judgement call)
- **8.4 Logs:** Logs hide secrets and personal data, and are deleted after a set time. Done when a search in the logs finds no secret. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))

## 9. Limits and cost

A loop that never ends is a bill, not only a bug. Start: always.

- **9.1 Steps and time:** A largest number of steps, of tool calls and of minutes for each task. Done when a task that can't succeed stops by itself. ([Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **9.2 Money:** A limit for each task, each user and each day, in your code, and a spending limit at the model company if it offers one. Done when a test reaches the limit and stops kindly. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **9.3 Alert:** A message to the owner when the cost of an hour or a day is unusual. Done when a test alert arrived. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [DEV, costly AI incidents](https://dev.to/gabrielanhaia/the-7-most-expensive-llm-production-incidents-of-2025-2026-each-one-had-a-fixable-signal-nobody-1hkm))
- **9.4 Same work once:** Keep answers that don't change. Don't pay twice for the same question. Done when the share of repeated requests is known. (no source, a judgement call)
- **9.5 Abuse:** Open features need a limit for each person and address, or a sign-in. Done when a script that asks a thousand times is stopped. (no source, a judgement call)

## 10. Tests for answers

Without a set of cases, every change is a guess. Start: always, before it goes live.

- **10.1 Real cases:** Start with 20 to 50 cases from real use and real failures, with the right result for each. Done when they are in the repository. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **10.2 Both ways:** Include cases where it should refuse, ask or do nothing. Done when at least a quarter of them are such cases. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); no source, a judgement call)
- **10.3 Judge the result:** Check what came out: the row, the file, the answer. Don't demand one fixed way of getting there. Done when a good result by another way passes. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **10.4 Code before a judge:** Check by code where you can. Where a model judges, compare it with a person's marks first, and let it say "unknown". Done when a sample was marked by a person. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **10.5 More than once:** Run each case several times, since answers differ. For customers, count how often all tries pass. Done when the result shows passes and tries. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **10.6 Read them:** A person reads some whole conversations each week, not only the score. Done when notes from the last reading exist. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); [Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **10.7 In the pipeline:** The set runs on every change to instructions, tools or model. A drop stops the change. Done when a worse prompt was refused once, as a test. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 11. When it fails

Models are slow, wrong or away at times. Start: always.

- **11.1 Service away:** A time limit, few tries with growing waits, then an honest message or the way without AI. Done when with the model's address blocked, the main path still works. (no source, a judgement call)
- **11.2 Checked shape:** Where the app needs fixed fields, check the shape before using them. Done when a broken answer never reaches the database. ([OWASP, prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html))
- **11.3 Not sure:** It says that it doesn't know, and asks or hands over. It doesn't fill the gap. Done when a question without an answer in the data gets none made up. (no source, a judgement call)
- **11.4 To a person:** After repeated failures, or when somebody asks, it hands over with the story so far. Done when the person doesn't have to explain again. ([OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
- **11.5 Don't trust "done":** The app checks that a step really happened, not that the model says so. Done when a failed tool never ends in "done". ([DEV, ten agent failures](https://dev.to/claude-go/what-10-real-ai-agent-disasters-taught-me-about-autonomous-systems-2ndc); [Anthropic, building effective agents](https://www.anthropic.com/engineering/building-effective-agents))

## 12. Honest with people

Trust is lost once. In the EU, telling people that they talk with an AI has been a duty since August 2, 2026, unless it is obvious. Start: only if people see or hear what the AI makes.

- **12.1 Say it is AI:** Chats and calls say so at the start, in plain words. Done when it stands before the first answer. ([Goodwin, EU rules on telling people about AI](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force))
- **12.2 Marked content:** Pictures, sound and video that look real are marked as made by AI. Ask a lawyer which marks your countries need. Done when the owner has the answer in writing. ([Goodwin, EU rules on telling people about AI](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force))
- **12.3 Sources:** Answers about facts link to what they rest on. Done when a sample of links opens and says the same. (no source, a judgement call)
- **12.4 Wrong answer:** One press reports a bad answer, and somebody reads the reports. Done when a test report arrived. (no source, a judgement call)
- **12.5 No promises:** It can't promise a price, a refund or a legal answer that the business wouldn't keep. Done when a test that asks for a discount gets none. (no source, a judgement call)

## 13. Logs and watching

You can't repair what you can't see. Start: always.

- **13.1 Each task:** Store time, user, model, version of the instructions, tools called, result, cost. Done when one task can be followed from start to end. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); [Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents))
- **13.2 Out of its reach:** The agent can't change or delete its own log. Done when its key has no right to do so. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **13.3 A few numbers:** Share of tasks that end well, time, cost, handovers and refusals, each week. Done when they are on one page. ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents); no source, a judgement call)
- **13.4 Alerts:** Many calls in a short time, repeated failures, refused steps. Done when a test alert arrived. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 14. Memory

A false or planted memory comes back in every later conversation. Start: only if it remembers things between conversations.

- **14.1 Per person:** Each memory belongs to one signed-in person or team, and code checks that. Done when one user's memory never shows for another. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **14.2 Where from:** Store who said it and when. Text from a web page or a mail never becomes a rule. Done when each entry has a source and an end date. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **14.3 See and delete:** People can see what is remembered and delete it. Done when a deleted entry is gone from the next answer. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html); no source, a judgement call)

## 15. Several agents, plugins and skills

A plugin is code and instructions from somebody else. Start: only if you use more than one agent, or tools made by others.

- **15.1 One agent first:** Split only when one agent mixes up its tools or its jobs. Done when the audit says what got better. ([OpenAI, a practical guide to agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
- **15.2 No growing rights:** An agent can't hand on more rights than the person who asked has. Done when a helper refuses what its caller may not do. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **15.3 Read before use:** Read every file of a plugin, skill or tool server, and fix the version. Give it only the access that it needs. Done when the list has the version, the source and who read it. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **15.4 Updates:** A changed description or version is read again before use. Done when nothing updates by itself. ([OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))

## 16. Agents that write code

Stories of deleted databases come from coding agents with live access. Start: only if a coding agent works in this repository.

- **16.1 A check to run:** The project's file for agents names one command that tests the work. Done when the agent runs it by itself before it says done. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices))
- **16.2 Short rules:** That file is short and holds only what the code doesn't show. Done when each line would be missed. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices))
- **16.3 Hard rules in settings:** What must never happen is blocked by settings or a hook, not only written down. Done when a forbidden command is refused in a test. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices); [OWASP, AI agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html))
- **16.4 Plan first:** For large or risky work, it writes a plan and waits. Done when the plan is in the pull request. ([DEV, production wipes by agents](https://dev.to/dmaxdev/ai-agent-guardrails-that-work-4-production-wipes-4-fixes-394o); [Claude Code, best practices](https://code.claude.com/docs/en/best-practices))
- **16.5 Another reader:** Somebody or something that didn't write the code reads it before the merge. Done when the pull request shows who. ([Claude Code, best practices](https://code.claude.com/docs/en/best-practices))

## 17. Changing the model or the instructions

Models change and are switched off, and small word changes can move results. Start: always, once it is live.

- **17.1 Fixed version:** Name an exact model version where the company offers one. Done when the version is in the settings and in the log. (no source, a judgement call)
- **17.2 Compare:** Run the test set on old and new, and look at cost and time too. Done when the table is in the pull request. ([Anthropic, testing agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **17.3 A part first:** A small part of the users gets the new one first. Done when one setting takes it back. (no source, a judgement call)
- **17.4 End dates:** The owner knows when the model in use ends. Done when the date is in the audit. (no source, a judgement call)

## What the sources are

Anthropic and OpenAI sell models and describe what worked for them and their customers. OWASP is an open community that writes security guidance. The three DEV posts retell incidents. They are second hand, some figures rest on one report, and one author sells a book on the subject. The page on EU rules is a law firm's summary, so ask a lawyer what applies to you. "A quarter of them" in the task on tests is our own rule of thumb.
