# Cost and resource use checklist – reasons and sources

Find the same item number in the [Cost and resource use checklist](../checklists/cost-resources.md). These are operational planning checks. Provider billing behaviour varies. FinOps offers management practices and W3C sustainability guidance is advisory. A resource proxy alone does not establish a carbon reduction.

## 1. Build a baseline

- **1.1 Scope.** A service billed outside the main cloud account may drive most of a feature's cost. [FinOps, billing data](https://www.finops.org/framework/capabilities/data-ingestion/) · [FinOps, allocation](https://www.finops.org/framework/capabilities/allocation/)
- **1.2 Billing basis.** Comparing a promotional month to a standard month can mimic a usage spike. [FinOps, billing data](https://www.finops.org/framework/capabilities/data-ingestion/)
- **1.3 Priorities.** A speculative saving should be distinguishable from an observed charge. [AWS, cost optimisation](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html)

## 2. Attribute usage

- **2.1 Allocation.** Shared costs can disappear between team dashboards. [FinOps, allocation](https://www.finops.org/framework/capabilities/allocation/)
- **2.2 Unit economics.** Cost per request can improve while more people fail to finish. [FinOps, unit economics](https://www.finops.org/framework/capabilities/unit-economics/)
- **2.3 Cost drivers.** A flat extrapolation can miss step changes in price. [FinOps, forecasting](https://www.finops.org/framework/capabilities/forecasting/)
- **2.4 Scenarios.** An outage may increase usage precisely when completed outcomes fall. [FinOps, forecasting](https://www.finops.org/framework/capabilities/forecasting/) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## 3. Control exposure

- **3.1 Budget and warning.** Billing reports can update hours after usage occurs. [FinOps, budgeting](https://www.finops.org/framework/capabilities/budgeting/) · [AWS, budget limits and delays](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- **3.2 Enforced limits.** An asynchronous alert cannot prevent all charges already underway. [OWASP, resource consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **3.3 Anomalies.** A fixed threshold can miss a small service growing unexpectedly fast. [FinOps, anomalies](https://www.finops.org/framework/capabilities/anomaly-management/)
- **3.4 Retry cost.** Independent retry loops can multiply billed work. [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## 4. Avoid unused work

- **4.1 Idle resources.** A rarely used recovery resource can still be vital. [AWS, resource lifecycle management](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost03-bp02.html)
- **4.2 Capacity.** Average utilisation can conceal short critical peaks. [FinOps, usage optimisation](https://www.finops.org/framework/capabilities/usage-optimization/) · [Google SRE, overload](https://sre.google/sre-book/handling-overload/)
- **4.3 Storage lifecycle.** Cheap archival storage may be slow or expensive to restore. [AWS, data retention policies](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost03-bp03.html) · [AWS, storage class transition charges](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html) · [AWS, recovery drills](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)
- **4.4 Transfer and client work.** Server spend can fall by shifting unnecessary work to user devices. [W3C, Web Sustainability Guidelines (Group Note)](https://www.w3.org/TR/web-sustainability-guidelines/) · [MDN, page visibility](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- **4.5 Scheduled work.** Background jobs can consume resources even in a quiet application. [Azure, background jobs](https://learn.microsoft.com/en-us/azure/architecture/best-practices/background-jobs) · [FinOps, usage optimisation](https://www.finops.org/framework/capabilities/usage-optimization/)
- **4.6 Commitments and discounts.** An unused commitment is still paid for in full, and steady usage left at the standard rate costs more than it needs to. [FinOps, rate optimisation](https://www.finops.org/framework/capabilities/rate-optimization/) · [AWS, pricing model analysis](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost07-bp01.html)
- **4.7 Licences and seats.** Seats and plans bought at sign-up keep renewing after the people or the need have gone. [FinOps, licensing and SaaS](https://www.finops.org/framework/capabilities/licensing-saas/) · [AWS, third-party agreements](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost07-bp03.html)
- **4.8 Telemetry volume.** Logs, metric series and traces are billed by volume and retention, and can grow faster than the traffic they describe. [OpenTelemetry, sampling](https://opentelemetry.io/docs/concepts/sampling/) · [Prometheus, instrumentation practices](https://prometheus.io/docs/practices/instrumentation/) · [AWS, data retention policies](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost03-bp03.html)

## 5. Verify results

- **5.1 Comparison.** A lower total bill alone does not establish better efficiency. [FinOps, unit economics](https://www.finops.org/framework/capabilities/unit-economics/) · [FinOps, forecasting](https://www.finops.org/framework/capabilities/forecasting/)
- **5.2 Environmental estimates.** Bytes and currency cannot be converted into reliable emissions without additional assumptions. [Green Software Foundation, SCI](https://sci.greensoftware.foundation/) · [AWS, measuring sustainability](https://docs.aws.amazon.com/wellarchitected/latest/framework/sus01.html)
- **5.3 Regression review.** A short-lived saving can be undone by demand changes or a reliability regression. [FinOps, budgeting](https://www.finops.org/framework/capabilities/budgeting/) · [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)
- **5.4 Hosting energy claims.** Emissions from a region's electricity depend on the power plants feeding its grid and on when the energy is used. W3C guidance favours providers that publish indicators such as renewable energy use. [Google Cloud, carbon-free energy by region](https://cloud.google.com/sustainability/region-carbon) · [W3C, Web Sustainability Guidelines (Group Note)](https://www.w3.org/TR/web-sustainability-guidelines/)
- **5.5 Data saving and batch timing.** `Save-Data` signals a preference for reduced data use, but some widely used browsers do not support it. W3C guidance suggests batching tasks to run when carbon intensity is lower. [MDN, Save-Data](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data) · [W3C, Web Sustainability Guidelines (Group Note)](https://www.w3.org/TR/web-sustainability-guidelines/)
