# HTTP APIs checklist – reasons and sources

Find the same item number in the [HTTP APIs checklist](../checklists/api.md). HTTP standards define wire behaviour. OpenAPI describes a contract. Google and Azure patterns are design choices unless the service explicitly adopts them.

## 1. Inventory and scope

- **1.1 Consumers.** An undocumented client may rely on the old behaviour. [OWASP, inventory management](https://api-security.owasp.org/editions/2023/en/0xa9-improper-inventory-management/) · [Google AIP-180, compatibility](https://google.aip.dev/180)
- **1.2 Critical paths.** A successful response need not mean the intended action finished. [Azure, API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) · [Azure, asynchronous requests](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply)
- **1.3 Priorities.** Changing the response to an existing client can be as disruptive as downtime. [Google AIP-180, compatibility](https://google.aip.dev/180)

## 2. Contract

- **2.1 Operation definition.** Code and documentation can drift independently. [OpenAPI specification](https://spec.openapis.org/oas/latest.html)
- **2.2 Examples.** A valid schema cannot show whether its examples fit together. [OpenAPI specification](https://spec.openapis.org/oas/latest.html)
- **2.3 Optional fields.** Confusing absence with an empty value can erase existing data. [OpenAPI specification](https://spec.openapis.org/oas/latest.html) · [Google AIP-180, compatibility](https://google.aip.dev/180)
- **2.4 Types and units.** Different runtimes cannot represent every JSON number with equal precision. [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259.html) · [RFC 3339, timestamps](https://www.rfc-editor.org/rfc/rfc3339.html)
- **2.5 Media negotiation.** The content type tells a consumer which parser to use. [RFC 9110, HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) · [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- **2.6 HTTP semantics.** Clients and intermediaries use method semantics to decide how to handle a request. [RFC 9110, HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- **2.7 Unsupported methods.** A route that answers methods nobody documented has behaviour nobody reviewed. [RFC 9110, HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) · [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## 3. Authorisation and exposure

- **3.1 Auth contract.** Client acceptance cannot establish authority to modify data. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- **3.2 Record scope.** Totals can reveal a private record even if its body is hidden. [OWASP, tenant isolation](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **3.3 Fields.** Write and read permissions can differ for a single field. [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
- **3.4 Browser and transport.** Read access from browser scripts and server permission are separate decisions. [MDN, CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) · [OWASP, CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) · [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- **3.5 Logs and secrets.** A URL may be retained far beyond a single request. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html)

## 4. Collections and resource limits

- **4.1 Pagination.** Inserting pagination into an existing unbounded contract can silently truncate old clients. [Google AIP-158, pagination](https://google.aip.dev/158)
- **4.2 Cursor scope.** A page token identifies a continuation rather than a permission. [Google AIP-158, pagination](https://google.aip.dev/158) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **4.3 Selection and limits.** An ordinary row count can conceal an expensive nested response. [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) · [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- **4.4 Throttling.** Rate-limited clients need to know when another attempt is useful. [RFC 6585, additional status codes](https://www.rfc-editor.org/rfc/rfc6585.html) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **4.5 Concurrent changes.** An evolving list cannot always offer snapshot guarantees. [Google AIP-158, pagination](https://google.aip.dev/158) · [PostgreSQL, transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)

## 5. Writes and long operations

- **5.1 Repeat submission.** A fresh key represents a different logical request under this pattern. [Google AIP-155, request IDs](https://google.aip.dev/155) · [Stripe, idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- **5.2 Conditional updates.** An unconditional last write can erase a change made seconds earlier. [RFC 9110, HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) · [Google AIP-154, resource freshness](https://google.aip.dev/154)
- **5.3 Bulk outcome.** An ambiguous partial response can duplicate successful work. [Google AIP-233, batch create](https://google.aip.dev/233) · [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **5.4 Job lifecycle.** An acceptance response only confirms that the service received the work. [Azure, asynchronous requests](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply)
- **5.5 Polling and callbacks.** A network can reorder or redeliver completion messages. [Azure, asynchronous requests](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply) · [Stripe, webhook delivery](https://docs.stripe.com/webhooks)
- **5.6 Outbound webhooks.** A receiver can only reject forged or replayed messages if the sender signs the identifier and timestamp as well as the body. [Standard Webhooks, specification](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md) · [Stripe, webhook delivery](https://docs.stripe.com/webhooks)
- **5.7 Failing receivers and secret rotation.** The Standard Webhooks specification recommends disabling an endpoint that fails over a long period and notifying its owner by another channel. Its signature header is a list so that a secret can be rotated without downtime. [Standard Webhooks, specification](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md) · [Stripe, webhook delivery](https://docs.stripe.com/webhooks)
- **5.8 Delivery log and resend.** Without visibility into failed deliveries a receiver cannot debug an outage, and manual replay lets it recover missed messages afterwards. [Standard Webhooks, specification](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md) · [Stripe, webhook delivery](https://docs.stripe.com/webhooks)

## 6. Errors and recovery

- **6.1 Error contract.** A human-readable message can change without a version bump. [RFC 9457, problem details](https://www.rfc-editor.org/rfc/rfc9457.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **6.2 Retry rules.** Retrying in several layers can multiply traffic during an outage. [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **6.3 Cache behaviour.** A correct response can become wrong after storage under an incomplete key. [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [OWASP, web caching](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html)
- **6.4 Correlation.** A correlation ID aids investigation. It does not itself ensure idempotency. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [Google SRE, monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)

## 7. Evolution and release

- **7.1 Compatibility.** A schema diff cannot detect every semantic break. [Google AIP-180, compatibility](https://google.aip.dev/180)
- **7.2 Deprecation.** Deprecation alone does not communicate a shutdown time. [RFC 9745, deprecation](https://www.rfc-editor.org/rfc/rfc9745.html) · [RFC 8594, sunset](https://www.rfc-editor.org/rfc/rfc8594.html)
- **7.3 Release gate.** Rolling back the server may leave clients that already adopted the new contract. [Google AIP-180, compatibility](https://google.aip.dev/180) · [Google SRE, canary releases](https://sre.google/workbook/canarying-releases/)
- **7.4 Close the audit.** An old passing result may describe a retired service version. [OpenAPI specification](https://spec.openapis.org/oas/latest.html)
