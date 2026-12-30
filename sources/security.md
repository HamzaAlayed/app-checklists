# Security checklist – reasons and sources

Find a number from the [Security checklist](../checklists/security.md) to see why the check matters. Links give background. Entries marked “Project choice” describe this workflow. The examples and tests are ways to apply the linked guidance within its scope.

## 1. Know what to protect

- **1.1 Private audit.** An audit can reveal how a system works even after sensitive values are removed. [OWASP, threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **1.2 Every way in.** “Signed in” alone cannot distinguish two customers, an administrator and a background service. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **1.3 Highest risks.** A description of likely harm helps the owner decide which controls matter first. [OWASP, threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
- **1.4 Every item below.** Project choice. Configuration in source control may differ from what the host actually runs.
- **1.5 Order.** Handing a hosting decision to someone without access can leave it unresolved. [OWASP, threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

## 2. Who may do what

- **2.1 Every route.** A hidden button controls visibility in one interface. The same operation may be available through other clients. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **2.2 Records by ID.** Ownership is one possible rule. Delegation and shared workspaces require an explicit policy for each action. [OWASP, access to objects by id](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **2.3 New routes.** A new endpoint can miss checks that existing handlers perform correctly. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- **2.4 Fields a user may set.** An allowed profile edit does not grant permission to change every property on the account. [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
- **2.5 Customer isolation.** A hostname, URL or form value can identify a requested workspace. Membership determines whether the caller may use it. [OWASP, multi-tenant apps](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- **2.6 Admin area.** A particular status code alone cannot prove that an administrative action was blocked. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **2.7 Taking access away.** An old session can outlive a change in account status. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **2.8 Jobs and commands.** Access can change while work waits in a queue. [OWASP, multi-tenant apps](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **2.9 Fields a user may see.** Permission to see an order need not include its internal notes. Hiding a field after download still sends its contents. [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)

## 3. Accounts and sign-in

- **3.1 Password rules.** A shorter minimum for multi-factor use depends on the extra factor being required whenever that password is used. [NIST SP 800-63B-4, §3.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html)
- **3.2 Limit on tries.** Relying on a single counter can leave either the account or the service unprotected. [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b/authenticators) · [OWASP, authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- **3.3 Same answer.** A generic message can still reveal account status through a different redirect or an early return. [OWASP, authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) · [OWASP, forgotten passwords](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **3.4 Reset.** A reset that leaves old sessions active may leave control with the wrong person. [OWASP, forgotten passwords](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **3.5 Sensitive account changes.** A changed recovery address can redirect future resets and lock out the original owner. [OWASP, authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) · [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **3.6 Second factor and recovery.** The recovery path can be weaker than the sign-in method it replaces. [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) · [W3C, WebAuthn](https://www.w3.org/TR/webauthn-3/)
- **3.7 Codes by message.** Short codes need strict limits and one-time consumption even when two requests arrive together. [OWASP, forgotten passwords](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) · [NIST SP 800-63B-4, §3.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html)
- **3.8 Sign-in with an identity provider.** Email can change or be reassigned. A verified address does not establish present control of both accounts. [OpenID Connect Core, §5.7](https://openid.net/specs/openid-connect-core-1_0.html#ClaimStability) · [Auth0, account linking](https://auth0.com/docs/manage-users/user-accounts/user-account-linking)
- **3.9 Password storage.** A password-specific hashing function makes verification deliberately costly. Per-password salts keep identical passwords from sharing the same stored representation. [OWASP, password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) · [NIST SP 800-63B-4, §3.1.1](https://pages.nist.gov/800-63-4/sp800-63b.html)
- **3.10 OAuth and OpenID Connect callbacks.** Matching an account is separate from verifying the sign-in exchange. [RFC 9700, OAuth practices](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP, OAuth](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)
- **3.11 Passkeys.** Successful enrolment cannot prove correct verification on subsequent visits. [W3C, WebAuthn](https://www.w3.org/TR/webauthn-3/) · [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)

## 4. Sessions and cookies

- **4.1 Session cookie.** A cookie policy has to protect the session while preserving legitimate identity-provider redirects. [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- **4.2 Where it is kept.** URLs can survive in history and diagnostic tools after a session ends. [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [OWASP, password recovery](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **4.3 New session.** Rotating the identifier separates an anonymous session from the authenticated one. [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- **4.4 Session lifetime.** Frequent activity can keep an idle timer from ever expiring. An absolute limit caps the total session lifetime. [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [OWASP, forgotten passwords](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- **4.5 Cross-site requests.** A browser can attach a session cookie to a request initiated elsewhere. Controlling who may read the response cannot prevent the change. [OWASP, CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) · [MDN, CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
- **4.6 Token validation.** Different services or token types can share an issuer while granting different rights. [RFC 8725, JWT practice](https://www.rfc-editor.org/rfc/rfc8725.html) · [OWASP, REST services](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- **4.7 Refresh and revocation.** Ending a browser session may leave a separate grant active. [RFC 9700, OAuth practices](https://www.rfc-editor.org/rfc/rfc9700.html) · [OWASP, sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## 5. What comes in and what goes out

- **5.1 Checking input.** Clients can differ in how much validation they perform. The shared handler must enforce the contract. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- **5.2 Database queries.** Parameters handle values. Query structure needs a separate choice among permitted options. [OWASP, parameterised queries](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- **5.3 Text on a page.** HTML text and attribute values have different encoding rules. [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **5.4 Data inside scripts.** JSON output placed inside an HTML document has to respect the surrounding parser too. [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **5.5 Web links.** A valid string can still describe a destination the application should never open. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **5.6 Going back to a page.** A trusted starting page can otherwise send a person to an unintended destination. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- **5.7 Commands, paths and stored objects.** Unexpected input can change the meaning of an operation when passed to a general-purpose interpreter. [OWASP, input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

## 6. Uploads and files

- **6.1 Type.** Names and browser-supplied types describe what the sender claims the file contains. [OWASP, file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- **6.2 Pictures.** Changing dimensions alone may leave a photograph's original location attached. [OWASP, file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- **6.3 Size and number.** A small compressed file can require substantial memory when decoded. [OWASP, file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- **6.4 Names.** Two users can legitimately upload files with the same name. [OWASP, file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- **6.5 Private downloads.** Anyone holding a valid bearer link may be able to use it until expiry. Require a session-checked download if each use needs a fresh permission check. [OWASP, file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [AWS, presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)
- **6.6 Exports.** Spreadsheet programs can treat an imported text value as a formula. Escaping behaviour depends on the reader and format. [OWASP, CSV exports](https://owasp.org/www-community/attacks/CSV_Injection) · [OWASP, property-level authorisation](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/)
- **6.7 Untrusted file processing.** The resources required after unpacking may exceed the original upload size. [OWASP, uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## 7. Requests your server makes and receives

- **7.1 Fetching an address.** Validating only the first URL can miss a different eventual destination. [OWASP, server-side requests](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- **7.2 Time and size.** A connection can succeed quickly and still deliver an unbounded response. [AWS, timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- **7.3 Webhooks.** Parsing and re-encoding a request can change the bytes a provider signed. [OWASP, webhooks](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html) · [Stripe, webhook delivery](https://docs.stripe.com/webhooks)
- **7.4 Duplicate and delayed events.** Providers can retry delivery or send related events out of order. An event's creation time alone cannot determine its validity. [Stripe, webhook delivery](https://docs.stripe.com/webhooks) · [OWASP, webhooks](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html)
- **7.5 Keys between systems.** Shared credentials make revocation and attribution harder. [OWASP, secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **7.6 Persistent connections.** A connection may outlive the permission held at handshake time. [OWASP, WebSocket security](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html)

## 8. Payments and business rules

- **8.1 Prices.** The amount displayed in a browser can be stale or inconsistent with the order. [OWASP, payment gateways](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) · [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- **8.2 Paid means paid.** The browser can return before the payment is final. Entitlement has to follow verified provider state. [OWASP, payment gateways](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) · [Stripe, payment lifecycle](https://docs.stripe.com/payments/payment-intents)
- **8.3 Twice at once.** Two workers can both read an available seat before either records the booking. [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- **8.4 Limits.** An invalid request may count toward abuse limits without using a customer's paid allowance. [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- **8.5 Order of steps.** A redirect can hide an error after an operation has already changed data. [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- **8.6 Transfers.** A person cannot approve a transfer meaningfully if its destination can change afterwards. [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)

## 9. Too many requests

- **9.1 Limits by route.** Different operations consume different resources. One site-wide limit can be too loose for exports and too strict for reading. [OWASP, multi-tenant apps](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) · [RFC 6585, additional status codes](https://www.rfc-editor.org/rfc/rfc6585.html)
- **9.2 Visitor address.** A forwarding header alone cannot establish the identity of the caller. [MDN, trusted forwarding headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For)
- **9.3 What costs money.** A per-user limit alone cannot cap the service's total bill. [OWASP, business logic](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html) · [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- **9.4 What grows.** Counting growth helps identify a trend but cannot prevent storage exhaustion. [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)
- **9.5 Heavy work.** A queue without a capacity limit can move an overload from the web server to the workers. [OWASP, resource limits](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html) · [OWASP, resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## 10. Headers, caches and addresses

- **10.1 HTTPS.** A broad policy can block a subdomain that still needs migration. [OWASP, HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) · [OWASP, HSTS](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html)
- **10.2 Basic headers.** An error document may be served by a different part of the stack and miss the normal protections. [OWASP, HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **10.3 Content Security Policy.** A report-only policy records problems but cannot stop a script from running. [OWASP, HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) · [OWASP, Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- **10.4 Cross-origin access.** CORS controls which responses browser scripts may read. A cross-origin request can still reach the server. [MDN, CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) · [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **10.5 Private pages.** HTTP cache directives and code-managed storage have different rules. [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [MDN, Cache API](https://developer.mozilla.org/en-US/docs/Web/API/Cache) · [OWASP, web caches](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html)
- **10.6 Cache keys.** Leaving a real variant out of the key can serve the wrong content. Including irrelevant values can waste capacity. [OWASP, web caches](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html) · [RFC 9111, HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html)
- **10.7 Subdomains and old records.** A stale mapping can survive long after the underlying service is removed. [OWASP, subdomain takeover](https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html)
- **10.8 Service transport.** An HTTPS page alone says little about its dependencies. [OWASP, transport security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)

## 11. Secrets and settings

- **11.1 In the code.** Deleting a value from the latest version cannot invalidate copies of a credential. [OWASP, secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- **11.2 In the browser.** Anything shipped to a browser can be read by its recipient. [OWASP, secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **11.3 Each key.** Replacing one integration's credential should leave the others working. [OWASP, secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **11.4 Live settings.** A missing production setting must not silently enable a development fallback. [OWASP, Laravel](https://cheatsheetseries.owasp.org/cheatsheets/Laravel_Cheat_Sheet.html) · [OWASP, error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) · [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- **11.5 Tools for developers.** A signed-in user may still lack permission to read other people's logs or mail. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **11.6 Sensitive stored values.** A storage guarantee covers only the copies and access paths included in its configuration. [OWASP, protecting stored data](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [OWASP, secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## 12. Server, database and backups

- **12.1 Network exposure.** A published container port can have different exposure from the service's internal network configuration. [OWASP, Docker](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) · [OWASP, databases](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html)
- **12.2 Behind the CDN.** An unrestricted origin can miss controls applied only at the edge. [Cloudflare, protecting the origin](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/)
- **12.3 Database user.** A routine application request should never need the ability to restructure its database. [OWASP, databases](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [OWASP, multi-tenant apps](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- **12.4 App user.** Keeping code read-only limits the impact of an accidental file write. [OWASP, Docker](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- **12.5 Cloud rights.** A host may hold access to services beyond the files on its own disk. [AWS, instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) · [OWASP, secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **12.6 Backups.** A backup in the same failure domain as the app can disappear in the same incident. [OWASP, databases](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [AWS, recovery drills](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)
- **12.7 Restore.** A successful backup job cannot prove that the restored application can use its files and records. [OWASP, multi-tenant apps](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) · [AWS, recovery tests](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)
- **12.8 Updates.** A regular schedule alone may leave urgent changes waiting too long. [OWASP, Docker](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) · [OWASP, databases](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html)

## 13. Packages, builds and coding agents

- **13.1 Dependency checks.** A list of advisories without a decision rule can leave a critical update waiting indefinitely. [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) · [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **13.2 Locked builds.** A legitimate update changes the lockfile. The failure to catch is an unreviewed difference between the requested and installed dependencies. [npm, clean installs](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
- **13.3 New versions.** A fixed waiting period can delay a critical patch and cannot establish that a release is trustworthy. [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) · [npm, installation configuration](https://docs.npmjs.com/cli/v11/using-npm/config/)
- **13.4 New packages.** An unnecessary dependency adds ongoing maintenance as well as code to review. [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) · [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **13.5 Build steps.** Two workflows that run similar tests can operate with very different privileges depending on the trigger. [GitHub, secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- **13.6 Main branch.** A passing build cannot protect a branch if changes can bypass the build. [GitHub, protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- **13.7 Coding agents.** Instructions in a file alone cannot limit a process that already has access to privileged tools. [OWASP, coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) · [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **13.8 Build provenance.** Source review does not confirm which package was deployed. [OWASP, software supply chain](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) · [GitHub, secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

## 14. AI features and tools

- **14.1 Text from outside.** External content can include instructions intended for a different audience. The application controls what tools can actually do. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)
- **14.2 Rights.** Models can request an operation. Only the service knows the current user's rights to a particular record. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)
- **14.3 Few tools.** A tool that is unavailable to a browsing job cannot be invoked by a page that job reads. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)
- **14.4 Big steps.** A generic yes can be applied to a different recipient or amount than the user saw. [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, AI agent controls](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- **14.5 What comes out.** Model output can include content taken directly from an untrusted document. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, output encoding](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **14.6 Secrets and people.** Printing complete model context to prove a filter works can put the very data being checked into logs. [OWASP, prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **14.7 Record and cap.** A log can explain an irreversible action, but cannot undo it. Approval and cost limits must act earlier. [OWASP, MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## 15. Errors, logs and personal data

- **15.1 Error pages.** A reference helps support diagnose the failure without showing server details to the visitor. [OWASP, error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- **15.2 When a check fails.** An unavailable decision service cannot establish permission. [OWASP, authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **15.3 What to log.** An audit trail needs to distinguish attempted changes from successful ones. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **15.4 What never to log.** A redacted application log can still be accompanied by an unfiltered error report. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [OWASP, error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- **15.5 Alerts.** An alert that reaches an abandoned inbox cannot help the person responsible for recovery. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **15.6 Less data.** A retention date is only effective when the system enforces it. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [EDPB, personal data security](https://www.edpb.europa.eu/sme/be-compliant/secure-personal-data_en)
- **15.7 Leaving.** Immediate deletion, delayed backup expiry and required retention are different outcomes users may need to understand. [EDPB, individual rights in the EU](https://www.edpb.europa.eu/sme/be-compliant/respect-individuals-rights_en)
- **15.8 Log integrity and access.** Logs can themselves disclose information or misrepresent an event. [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## 16. The owner's own accounts and a bad day

- **16.1 Second factor.** A provider account can grant control over the app even if the app's own sign-in is secure. [OWASP, multifactor authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **16.2 Who has access.** An integration can retain access after the person who installed it has left. [OWASP, secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **16.3 The domain.** A domain failure can also cut off the mailbox needed to recover it. [ICANN, domain renewal](https://www.icann.org/resources/pages/domain-name-renewal-expiration-faqs-2018-12-07-en)
- **16.4 Reporting a problem.** A predictable contact helps reports reach a responsible person privately. [RFC 9116, security.txt](https://www.rfc-editor.org/rfc/rfc9116.html) · [OWASP, vulnerability disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)
- **16.5 The first hour.** A drill can reveal that a response depends on access lost in the incident itself. [OWASP, secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [OWASP, logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **16.6 Again.** Changes to data, payments and integrations can alter the consequences of a failure. [OWASP, threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

## How to use the references

OWASP describes common risks and defensive practices. NIST's password requirements apply to systems following that guidance. The provider documents illustrate particular implementations. Check the project's actual identity, storage and payment providers before choosing settings. Confirm operational controls with their owners in private.
