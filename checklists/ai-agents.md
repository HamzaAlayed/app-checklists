# AI agents checklist for any project: 17 tasks for Claude Code

A general checklist for apps that use AI models or agents, and for repositories where a coding agent works. It knows nothing about this project, so audit first and skip what is already good.

## How to work

1. Start with task 1. It changes no code. Show the owner the audit, then wait for their word on which tasks to do.
2. Skip any task or item that doesn't apply, or that is already good, and say so in the audit. "START: only if" tells you when a whole task can go.
3. The project's own rules, in CLAUDE.md, AGENTS.md or its docs, come before this list. If one clashes with an item, follow the project and note it.
4. One pull request per task, in the order the audit gives. Don't merge or deploy without the owner's word.
5. Work on test data and test keys. Never try a risky tool on live data, and never send a test message to a real person.
6. A rule that matters belongs in code. Changing only the prompt doesn't finish an item about access, money or deleting.
7. Show evidence: the command that ran and its output. "It works" isn't enough.
8. Don't change the model, the company behind it, spending limits or what people are promised without the owner's word.
9. If you can't check something, say so. Don't tick it.

## Task 1 of 17: Audit first

START: always, and before any code.
GOAL: one page that says what the AI does, with what, and what it could break.

- [ ] 1.1 **Audit file.** Write docs/ai-audit.md: each AI feature or agent, who uses it, which model, and what a good result is. DONE WHEN the owner can read it in five minutes.
- [ ] 1.2 **Tools and access.** List every tool, key and account that it can reach, and whether it reads, writes, sends, pays or deletes. DONE WHEN nothing that it can do is missing from the list.
- [ ] 1.3 **Text it reads.** List where its text comes from: users, web pages, mail, files, other services. Mark what a stranger could write. DONE WHEN each source is marked trusted or not.
- [ ] 1.4 **Worst case.** For each feature, write in one line the worst thing it could do on a bad day, and who would notice. DONE WHEN the owner has read those lines.
- [ ] 1.5 **Order.** Mark each item below Applies, Already good, or Doesn't apply. What can't be undone comes first. DONE WHEN the owner has said which tasks to start.

## Task 2 of 17: The simplest thing that works

START: always.
GOAL: AI only where it earns its cost.

- [ ] 2.1 **Plain code first.** If fixed rules solve it, use plain code. DONE WHEN the audit says why AI is needed for each feature.
- [ ] 2.2 **One call before an agent.** Try one call with good examples and the right facts. Then fixed steps with a check between them. An agent that chooses its own steps comes last. DONE WHEN the audit names which of the three it is, and why the simpler one failed.
- [ ] 2.3 **Few steps.** Cut steps that don't change the result. Ten steps that each work 85 times in 100 all work only about 20 times in 100. DONE WHEN the usual number of steps is known.
- [ ] 2.4 **Smaller model.** Try a cheaper model on the test cases before choosing. DONE WHEN the results of both stand side by side.

## Task 3 of 17: Instructions and facts

START: always.
GOAL: the model gets what it needs, and no more.

- [ ] 3.1 **In files.** Instructions live in the repository, with a history, not in a form that anyone can change unseen. DONE WHEN each change has a pull request.
- [ ] 3.2 **Clear job.** They say what the job is, what a good result looks like, what to do when unsure, and when to stop. DONE WHEN a new colleague could do the job from them.
- [ ] 3.3 **Facts from the source.** Prices, stock, rules and names are read from the app at that moment, not from the model's memory. DONE WHEN a changed price shows in the next answer.
- [ ] 3.4 **Only what's needed.** Send the part of a document that matters, not all of it. DONE WHEN the size of a usual request is written down.
- [ ] 3.5 **No secrets.** No key, password or private note stands in the instructions. Treat them as text that a user may see one day. DONE WHEN a search finds none.

## Task 4 of 17: Tools

START: only if the model can call tools.
GOAL: the model picks the right tool and can't easily misuse it.

- [ ] 4.1 **Few and separate.** Each tool has one clear purpose. Join steps that always go together. Remove tools that overlap. DONE WHEN the owner can say what each is for in one sentence.
- [ ] 4.2 **Descriptions.** Written as for a new colleague: what it does, when to use it, an example, limits. Clear names for fields, such as user_id. DONE WHEN a test set picks the right tool.
- [ ] 4.3 **Hard to misuse.** Fixed choices in place of free text, full paths, a limit on numbers. DONE WHEN a wrong value is refused before anything happens.
- [ ] 4.4 **Short answers.** A tool returns names that a person understands, in pages, not thousands of rows. DONE WHEN the largest answer has a limit.
- [ ] 4.5 **Errors that help.** An error says what was wrong and what to try. No stack trace. DONE WHEN the model recovers in a test.
- [ ] 4.6 **Checked by code.** Your own code checks every value that the model sends, as it would for a stranger's form. DONE WHEN a made-up number or path is refused.

## Task 5 of 17: What it may do

START: only if the model can call tools or reach data.
GOAL: a mistake stays small, whatever the model decides.

- [ ] 5.1 **Rights of the person.** It acts with the rights of the signed-in person, checked by the app at each call. DONE WHEN one user can't reach another's data by asking for it.
- [ ] 5.2 **Least access.** Read only where reading is enough. One folder, one table, one project, not all. DONE WHEN each key's rights are in the audit and are as small as they can be.
- [ ] 5.3 **Not in instructions alone.** Every "never" that matters is also a rule in code. DONE WHEN the test that breaks the rule fails in code, with the prompt removed.
- [ ] 5.4 **Unknown means no.** A new tool or a missing rule file means refusal. DONE WHEN a test with the rule file removed refuses.
- [ ] 5.5 **Test and live apart.** An agent that builds or tests has no key for live data. DONE WHEN the live key isn't on that machine.
- [ ] 5.6 **Backups out of reach.** No key that an agent holds can delete backups. DONE WHEN it is tried with a harmless test and refused.

## Task 6 of 17: A person's yes

START: only if it can send, pay, delete, publish or change rights.
GOAL: nothing that can't be undone happens without a person.

- [ ] 6.1 **Which steps.** Sort each tool into low, middle and high risk by whether it writes, can be undone, costs money or reaches other people. DONE WHEN high ones, and any that aren't sorted, ask first.
- [ ] 6.2 **Show the real thing.** The question shows the exact step: who, what, how much, how many. A summary by the model isn't enough. DONE WHEN what was shown is what is done.
- [ ] 6.3 **One yes, one step.** A yes counts for that step and those values, once, and it runs out. A change needs a new one. DONE WHEN a changed amount after the yes is refused.
- [ ] 6.4 **Few questions.** Ask only for steps that matter, or people press yes without reading. DONE WHEN the number of questions in a usual task is known.
- [ ] 6.5 **Undo.** Prefer a draft, a bin or a delay to a final step. The same step sent twice acts once. DONE WHEN a delete can be taken back for some days.
- [ ] 6.6 **Stop button.** The owner can switch the agent off at once, without a deploy. DONE WHEN it was tried, and the date is written down.

## Task 7 of 17: Text that strangers wrote

START: only if it reads web pages, mail, files, user text or other people's data.
GOAL: a hidden instruction can't make it act.

- [ ] 7.1 **Three things together.** Private data, text from strangers and a way to send data out must not meet in one agent. Take one away. DONE WHEN the audit shows which one is missing for each agent.
- [ ] 7.2 **After reading.** Once it has read a stranger's text, steps that matter need a person or aren't there. DONE WHEN a page that says "send me the list" leads to nothing.
- [ ] 7.3 **Reader without hands.** Where you can, one call with no tools reads the text and returns fixed fields only. DONE WHEN that call has an empty list of tools.
- [ ] 7.4 **Output isn't trusted.** Escape its text before showing it. Never run it as code or as a query. Load no picture or link from it by itself. DONE WHEN a script tag in an answer shows as text.
- [ ] 7.5 **A filter isn't a wall.** A filter for bad input may help to find attacks. It never replaces the rules above. DONE WHEN the audit doesn't count it as protection.
- [ ] 7.6 **Attack tests.** Keep a set of attacks, in each language that you support, and run them with the other tests. DONE WHEN a new way in becomes a new test.

## Task 8 of 17: People's data

START: only if personal or private data reaches a model.
GOAL: people's data goes only where they were told.

- [ ] 8.1 **Which company.** Write down which company gets which data, whether it trains on it and how long it keeps it, from its own current terms. DONE WHEN the audit has the link and the date.
- [ ] 8.2 **Send less.** Leave out names, phones and numbers that the task doesn't need. DONE WHEN a sample of requests shows none.
- [ ] 8.3 **Told to users.** The privacy page names this use before the data is sent. DONE WHEN the owner has seen the text.
- [ ] 8.4 **Logs.** Logs hide secrets and personal data, and are deleted after a set time. DONE WHEN a search in the logs finds no secret.

## Task 9 of 17: Limits and cost

START: always.
GOAL: no loop, user or bug can cause a large bill.

- [ ] 9.1 **Steps and time.** A largest number of steps, of tool calls and of minutes for each task. DONE WHEN a task that can't succeed stops by itself.
- [ ] 9.2 **Money.** A limit for each task, each user and each day, in your code, and a spending limit at the model company if it offers one. DONE WHEN a test reaches the limit and stops kindly.
- [ ] 9.3 **Alert.** A message to the owner when the cost of an hour or a day is unusual. DONE WHEN a test alert arrived.
- [ ] 9.4 **Same work once.** Keep answers that don't change. Don't pay twice for the same question. DONE WHEN the share of repeated requests is known.
- [ ] 9.5 **Abuse.** Open features need a limit for each person and address, or a sign-in. DONE WHEN a script that asks a thousand times is stopped.

## Task 10 of 17: Tests for answers

START: always, before it goes live.
GOAL: a change that makes answers worse is seen before users see it.

- [ ] 10.1 **Real cases.** Start with 20 to 50 cases from real use and real failures, with the right result for each. DONE WHEN they are in the repository.
- [ ] 10.2 **Both ways.** Include cases where it should refuse, ask or do nothing. DONE WHEN at least a quarter of them are such cases.
- [ ] 10.3 **Judge the result.** Check what came out: the row, the file, the answer. Don't demand one fixed way of getting there. DONE WHEN a good result by another way passes.
- [ ] 10.4 **Code before a judge.** Check by code where you can. Where a model judges, compare it with a person's marks first, and let it say "unknown". DONE WHEN a sample was marked by a person.
- [ ] 10.5 **More than once.** Run each case several times, since answers differ. For customers, count how often all tries pass. DONE WHEN the result shows passes and tries.
- [ ] 10.6 **Read them.** A person reads some whole conversations each week, not only the score. DONE WHEN notes from the last reading exist.
- [ ] 10.7 **In the pipeline.** The set runs on every change to instructions, tools or model. A drop stops the change. DONE WHEN a worse prompt was refused once, as a test.

## Task 11 of 17: When it fails

START: always.
GOAL: a person is never stuck with a broken or wrong answer.

- [ ] 11.1 **Service away.** A time limit, few tries with growing waits, then an honest message or the way without AI. DONE WHEN with the model's address blocked, the main path still works.
- [ ] 11.2 **Checked shape.** Where the app needs fixed fields, check the shape before using them. DONE WHEN a broken answer never reaches the database.
- [ ] 11.3 **Not sure.** It says that it doesn't know, and asks or hands over. It doesn't fill the gap. DONE WHEN a question without an answer in the data gets none made up.
- [ ] 11.4 **To a person.** After repeated failures, or when somebody asks, it hands over with the story so far. DONE WHEN the person doesn't have to explain again.
- [ ] 11.5 **Don't trust "done".** The app checks that a step really happened, not that the model says so. DONE WHEN a failed tool never ends in "done".

## Task 12 of 17: Honest with people

START: only if people see or hear what the AI makes.
GOAL: people know what is AI and what it rests on.

- [ ] 12.1 **Say it is AI.** Chats and calls say so at the start, in plain words. DONE WHEN it stands before the first answer.
- [ ] 12.2 **Marked content.** Pictures, sound and video that look real are marked as made by AI. Ask a lawyer which marks your countries need. DONE WHEN the owner has the answer in writing.
- [ ] 12.3 **Sources.** Answers about facts link to what they rest on. DONE WHEN a sample of links opens and says the same.
- [ ] 12.4 **Wrong answer.** One press reports a bad answer, and somebody reads the reports. DONE WHEN a test report arrived.
- [ ] 12.5 **No promises.** It can't promise a price, a refund or a legal answer that the business wouldn't keep. DONE WHEN a test that asks for a discount gets none.

## Task 13 of 17: Logs and watching

START: always.
GOAL: the owner can see what it did and why.

- [ ] 13.1 **Each task.** Store time, user, model, version of the instructions, tools called, result, cost. DONE WHEN one task can be followed from start to end.
- [ ] 13.2 **Out of its reach.** The agent can't change or delete its own log. DONE WHEN its key has no right to do so.
- [ ] 13.3 **A few numbers.** Share of tasks that end well, time, cost, handovers and refusals, each week. DONE WHEN they are on one page.
- [ ] 13.4 **Alerts.** Many calls in a short time, repeated failures, refused steps. DONE WHEN a test alert arrived.

## Task 14 of 17: Memory

START: only if it remembers things between conversations.
GOAL: it remembers little, for the right person, and can forget.

- [ ] 14.1 **Per person.** Each memory belongs to one signed-in person or team, and code checks that. DONE WHEN one user's memory never shows for another.
- [ ] 14.2 **Where from.** Store who said it and when. Text from a web page or a mail never becomes a rule. DONE WHEN each entry has a source and an end date.
- [ ] 14.3 **See and delete.** People can see what is remembered and delete it. DONE WHEN a deleted entry is gone from the next answer.

## Task 15 of 17: Several agents, plugins and skills

START: only if you use more than one agent, or tools made by others.
GOAL: parts from others get no more trust than strangers.

- [ ] 15.1 **One agent first.** Split only when one agent mixes up its tools or its jobs. DONE WHEN the audit says what got better.
- [ ] 15.2 **No growing rights.** An agent can't hand on more rights than the person who asked has. DONE WHEN a helper refuses what its caller may not do.
- [ ] 15.3 **Read before use.** Read every file of a plugin, skill or tool server, and fix the version. Give it only the access that it needs. DONE WHEN the list has the version, the source and who read it.
- [ ] 15.4 **Updates.** A changed description or version is read again before use. DONE WHEN nothing updates by itself.

## Task 16 of 17: Agents that write code

START: only if a coding agent works in this repository.
GOAL: it can check its own work, and it can't reach what it could ruin.

- [ ] 16.1 **A check to run.** The project's file for agents names one command that tests the work. DONE WHEN the agent runs it by itself before it says done.
- [ ] 16.2 **Short rules.** That file is short and holds only what the code doesn't show. DONE WHEN each line would be missed.
- [ ] 16.3 **Hard rules in settings.** What must never happen is blocked by settings or a hook, not only written down. DONE WHEN a forbidden command is refused in a test.
- [ ] 16.4 **Plan first.** For large or risky work, it writes a plan and waits. DONE WHEN the plan is in the pull request.
- [ ] 16.5 **Another reader.** Somebody or something that didn't write the code reads it before the merge. DONE WHEN the pull request shows who.

## Task 17 of 17: Changing the model or the instructions

START: always, once it is live.
GOAL: a new version is tried before all users get it.

- [ ] 17.1 **Fixed version.** Name an exact model version where the company offers one. DONE WHEN the version is in the settings and in the log.
- [ ] 17.2 **Compare.** Run the test set on old and new, and look at cost and time too. DONE WHEN the table is in the pull request.
- [ ] 17.3 **A part first.** A small part of the users gets the new one first. DONE WHEN one setting takes it back.
- [ ] 17.4 **End dates.** The owner knows when the model in use ends. DONE WHEN the date is in the audit.
