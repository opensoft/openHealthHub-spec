# Disposable state

| Entity | Scope and transition | Guard |
| --- | --- | --- |
| Run | Fresh installation, ready, retired | One independent lifetime, no extension or recovered sessions |
| Account | Generated login, enabled or disabled | Current assignment to one of two tenants, one route and one role |
| Session | Framework-issued cookie and CSRF pair, logout or expiry | Current account, matching token, no alternate credentials |
| Channel | Fresh for one authenticated invocation, then discarded | Fixed controller and scope, no user-provided destination |
| Policy | Disabled, draft, active, paused | Separate opt-ins and distinct approval on exact revision and digest |
| Retry | Original eligible ID to one bounded attempt | Preserve holds, backoff, receipt and unknown outcomes |
| Evidence | Seven-field audit or aggregate checks | No request bodies, session values or identities exported |

A retired run is terminal. The web app owns neither grant bits nor a copy of
the ledger. Only an independent client can exercise a participant decision.
