# Installed administration session

Use ordinary synthetic Frappe login and logout through the isolated HTTP
listener. Send one session cookie and its current CSRF header over loopback.
Only POST to `/api/method/exchange_admin.api.submit` with a closed JSON object
may reach management. Require one operation and exactly these extra fields.

| Operation | Role | Extra fields |
| --- | --- | --- |
| review | editor, approver, operator | none |
| draft | editor | revision |
| publish, resume | approver | revision and digest |
| pause | operator | none |
| retry | operator | revision and delivery_id |
| audit | auditor | none |

Require a nonnegative integer revision, a lowercase 64-hex digest and a
canonical original delivery UUID when applicable. Reject ambiguous keys and
alternative identity sources. Apply current enabled-user and assignment
checks before forwarding. Keep only browser protocol fields and the
[005 projection](../../005-exchange-administration/contracts/management.md).
On refusal return no protected value. Never infer a committed mutation from
HTTP status alone. An uncertain result requires a separately authorized read.
No caching or automatic replay. No public provisioning or control endpoint.
