# AI agents checklist – reasons and sources

Find the same item number in the [AI agents checklist](../checklists/ai-agents.md). The sources describe risk controls, design patterns and evaluation methods. Choose numerical thresholds with the owner before running comparisons. Provider examples apply to those products.

## 1. Audit first

- **1.1 Feature inventory.** Shared model names can hide very different consequences across features. [NIST, AI RMF playbook: Govern 1.6](https://airc.nist.gov/airmf-resources/playbook/govern/)
- **1.2 Tools and access.** A tool list can miss access inherited from the runtime. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **1.3 Input sources.** Even a trusted service may return text written by an outsider. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **1.4 Worst case.** The same error can be trivial in a draft and serious in an executed decision. [NIST, AI RMF playbook: Map 5.1](https://airc.nist.gov/airmf-resources/playbook/map/)
- **1.5 Order.** The checklist's order is a reporting convention. Risk determines implementation priority. [NIST, AI RMF playbook: Manage 1.2](https://airc.nist.gov/airmf-resources/playbook/manage/)

## 2. Choose the simplest approach

- **2.1 Rules first.** Fixed rules are often easier to test for predictable decisions. [Anthropic, workflows and agents](https://www.anthropic.com/research/building-effective-agents)
- **2.2 One call or several.** Open-ended planning trades predictability and latency for flexibility. [Anthropic, workflows and agents](https://www.anthropic.com/research/building-effective-agents)
- **2.3 Step count.** Failures can be correlated. Multiplying per-step rates assumes independence. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **2.4 Model choice.** A lower price per token can still cost more per completed job. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Anthropic, workflows and agents](https://www.anthropic.com/research/building-effective-agents)

## 3. Instructions and evidence

- **3.1 Version history.** An untracked edit can change behaviour without a code change. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **3.2 Clear job.** Specific instructions make deviations easier to observe. [Anthropic, workflows and agents](https://www.anthropic.com/research/building-effective-agents)
- **3.3 Current facts.** A plausible old price can mislead as easily as an invented one. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **3.4 Relevant context.** Extra context can increase cost and expose unrelated data. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **3.5 No secrets.** A hidden instruction is a poor place to store confidential material. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## 4. Tools

- **4.1 Distinct purposes.** Overlapping operations can confuse selection and blur permissions. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents)
- **4.2 Descriptions.** Field names alone rarely explain units or consequences. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents)
- **4.3 Argument bounds.** Structured arguments reduce ambiguity while runtime checks enforce boundaries. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents) · [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- **4.4 Bounded results.** Oversized results can displace relevant context and disclose too much. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents) · [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
- **4.5 Useful errors.** Treating every failure as retryable can repeat an action. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **4.6 Business rules.** An argument can match its schema and still describe an impermissible action. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- **4.7 Tool result validation.** Remote output may be malformed even when a call succeeded. [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **4.8 Code execution.** Code written at run time has had no review, so the sandbox is the only control between a bad instruction and the host. [OWASP, ASI05 unexpected code execution](https://genai.owasp.org/agentic-applications-2026/asi05-unexpected-code-execution-rce/) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 5. Permissions

- **5.1 Actor scope.** A model's choice of identity cannot grant access. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **5.2 Least access.** Narrow capabilities reduce the impact of mistakes. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **5.3 Enforced rules.** Prompts can guide decisions but cannot enforce service permissions. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **5.4 Fail closed.** A new operation must not inherit broad default permissions. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **5.5 Environment separation.** Credentials may be inherited from a workload identity or a connected tool. [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **5.6 Recovery access.** An agent should be unable to eliminate the means of reversing damage. [AWS, protecting backups](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **5.7 Delegated credentials.** A credential issued for one service may carry no authority at another. [MCP, authorisation](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [MCP, security practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices)

## 6. Human approval

- **6.1 Approval policy.** The risk depends on what changes and who is affected. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **6.2 Exact preview.** Free-form summaries can leave out a recipient or amount. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **6.3 Single use.** A general yes should never extend the original scope. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **6.4 Prompt fatigue.** Repeated trivial prompts can train people to approve automatically. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **6.5 Undo and retry.** An irreversible transfer cannot be made safe by promising an undo button. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **6.6 Stop and cancel.** Stopping the chat interface can leave background work running. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 7. Untrusted content

- **7.1 Information flow.** Combining private context and unrestricted sending magnifies a reading mistake. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **7.2 After reading.** A quoted instruction may describe somebody else's task. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **7.3 Isolated extraction.** A structured response can still contain an unsafe value. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **7.4 Safe output.** An automatic preview can contact an external destination without a user click. [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) · [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **7.5 Independent controls.** A probabilistic filter can miss unsafe input. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **7.6 Regression cases.** An English-only sample can miss faults in another language or file type. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 8. People's data

- **8.1 Provider scope.** One provider can offer products with different data handling commitments. [OpenAI, data controls](https://developers.openai.com/api/docs/guides/your-data) · [NIST, AI RMF playbook: Govern 6.1](https://airc.nist.gov/airmf-resources/playbook/govern/)
- **8.2 Minimise requests.** Filtering a visible answer comes too late to prevent disclosure to a service. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **8.3 Notice and choice.** Legal scope depends on jurisdiction and use. A notice alone does not establish permission. [EDPB, lawful processing](https://www.edpb.europa.eu/sme/be-compliant/process-personal-data-lawfully_en) · [NIST, AI RMF playbook: Map 1.1](https://airc.nist.gov/airmf-resources/playbook/map/)
- **8.4 Logs and retention.** A separate trace system can keep a second copy of a conversation. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## 9. Limits and cost

- **9.1 Steps and time.** Independent limits per step may leave the total run unbounded. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **9.2 Spend limits.** Several workers can spend the same remaining balance unless reservations are coordinated. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **9.3 Cost alerts.** A warning lets an operator respond while service is still available. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **9.4 Safe reuse.** An answer can depend on more than the visible question. [OWASP, web caching](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html) · [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **9.5 Abuse limits.** A shared network address can represent many legitimate users. [OWASP, LLM06:2026 unbounded consumption](https://genai.owasp.org/llm2026/llm062026-unbounded-consumption/) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 10. Evaluate outcomes

- **10.1 Representative cases.** A fixed sample size gives no guarantee of risk coverage. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.2 Refusal and clarification.** An agent that refuses everything can score well on a refusal-only test. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.3 Result and process.** A correct final record can conceal an unwanted side effect. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **10.4 Grading.** An uncalibrated grader can reward style while missing a critical factual error. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.5 Repeated trials.** The chance of succeeding once differs from reliable success across repeated runs. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.6 Human review.** A grader can miss an entire category of failure. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.7 Release checks.** A moving target makes comparisons hard to interpret. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **10.8 Independent test set.** Reusing the answers in a prompt can conceal poor generalisation. [Anthropic, tool design](https://www.anthropic.com/research/writing-tools-for-agents)
- **10.9 Group differences.** An average score can hide a group for whom the feature fails more often. [NIST, AI RMF playbook: Measure 2.11](https://airc.nist.gov/airmf-resources/playbook/measure/)

## 11. Failure and recovery

- **11.1 Unavailable service.** A fallback may be unavailable for an AI-only service. [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **11.2 Output contract.** Syntactically valid data can still violate a business rule. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **11.3 Missing evidence.** A confident tone is a poor indicator of source quality. [OWASP, LLM07:2026 misinformation](https://genai.owasp.org/llm2026/llm072026-misinformation/) · [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **11.4 Human handover.** A complete transcript may reveal more than the recipient needs. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **11.5 Confirm effects.** A model can announce completion before a background operation finishes. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [OWASP, LLM07:2026 misinformation](https://genai.owasp.org/llm2026/llm072026-misinformation/)

## 12. People and disclosure

- **12.1 AI interaction.** Disclosure sets expectations, and EU transparency duties for AI systems that interact with people apply from 2 August 2026. Determine applicable obligations with a qualified reviewer. [European Commission, AI Act Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) · [European Commission, transparency guidelines](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations)
- **12.2 Generated media.** A preview label may disappear on download. Obligations vary by actor and use. [European Commission, AI Act Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) · [European Commission, code of practice on AI-generated content](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content)
- **12.3 Supporting sources.** A working link can be unrelated or inaccessible to the user. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **12.4 Report a problem.** Collecting complaints without triage leaves failures unaddressed. [NIST, AI RMF playbook: Measure 3.3](https://airc.nist.gov/airmf-resources/playbook/measure/) · [OpenAI, safety practices](https://developers.openai.com/api/docs/guides/safety-best-practices)
- **12.5 Commitments.** A generated phrase can mislead even without a database write. [OWASP, LLM07:2026 misinformation](https://genai.owasp.org/llm2026/llm072026-misinformation/) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **12.6 High-impact decisions.** Oversight depends on context and applicable law. An unresolved classification needs review. [NIST, AI RMF playbook: Measure 3.3](https://airc.nist.gov/airmf-resources/playbook/measure/) · [European Commission, AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- **12.7 Harmful content.** A general-purpose model can produce content the product was never meant to offer. Which categories to block is the owner's decision. [OpenAI, safety practices](https://developers.openai.com/api/docs/guides/safety-best-practices)

## 13. Logs and monitoring

- **13.1 Trace one job.** Operational evidence depends on observable actions and decisions. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **13.2 Protect records.** A compromised worker could otherwise erase the evidence needed to diagnose it. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **13.3 Service indicators.** A shift in the mix of tasks can mask a regression. [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/) · [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **13.4 Alerts.** Responders need enough context to act without logging sensitive payloads. [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 14. Memory and retrieval

- **14.1 User boundaries.** A shared index can preserve access after the source permission changes. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **14.2 Provenance.** A stored instruction can outlive the original conversation. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **14.3 Inspect and forget.** A missing answer alone cannot prove deletion from storage. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **14.4 Index changes.** A rebuild can restore a stale copy of an otherwise removed document. [OWASP, retrieval and access](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- **14.5 Memory writes.** An instruction saved to memory returns in later sessions, long after the page that carried it has gone. [OWASP, ASI06 memory and context poisoning](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 15. Delegation, plugins and skills

- **15.1 One agent first.** A handover introduces another context and an opportunity to lose constraints. [Anthropic, workflows and agents](https://www.anthropic.com/research/building-effective-agents)
- **15.2 Delegation scope.** A service identity can accidentally add rights during delegation. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [MCP, security practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices)
- **15.3 Dependency review.** Installing a skill can change the operations available to the agent. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **15.4 Updates.** A change in metadata can change how a model selects a tool. [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **15.5 Handoff integrity.** A parent may have finished while a child is still running. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **15.6 Model files and training data.** Some model file formats run code when loaded, and a tampered adapter or dataset changes behaviour without any code change. [OWASP, LLM04:2026 supply chain](https://genai.owasp.org/llm2026/llm042026-supply-chain/) · [OWASP, LLM05:2026 data and model poisoning](https://genai.owasp.org/llm2026/llm052026-data-and-model-poisoning/)

## 16. Coding agents

- **16.1 Verification command.** A documented command that cannot run in the intended environment provides little assurance. [Claude Code, project instructions](https://code.claude.com/docs/en/best-practices)
- **16.2 Project rules.** Long duplicated instructions can drift from actual project settings, and an unreviewed rules change steers every later session. [Claude Code, project instructions](https://code.claude.com/docs/en/best-practices) · [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **16.3 Enforced boundaries.** Text guidance alone cannot contain an overprivileged runtime. [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **16.4 Risky changes.** Review after an irreversible step can be too late. [NIST, AI risk management](https://www.nist.gov/itl/ai-risk-management-framework) · [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **16.5 Independent review.** Self-review can share the same blind spots as the original change. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **16.6 Agent-writable settings.** An agent that can edit its own approval settings can remove the control meant to stop it. [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

## 17. Change and retirement

- **17.1 Version identity.** A provider alias can move to a newer snapshot while application code stays unchanged. [Anthropic, model IDs and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [OpenAI, example retirement notices](https://developers.openai.com/api/docs/deprecations)
- **17.2 Comparison.** Release decisions need evidence of trade-offs across more than one score. [Anthropic, evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **17.3 Staged release.** Limiting exposure reduces the impact of a bad version. [Google SRE, canary releases](https://sre.google/workbook/canarying-releases/)
- **17.4 Retirement.** Providers may announce a retirement after the initial integration. [OpenAI, example retirement notices](https://developers.openai.com/api/docs/deprecations)
