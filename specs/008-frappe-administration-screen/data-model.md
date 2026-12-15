# State and identities

| Object | Valid values and lifetime |
| --- | --- |
| Login | One mapped account, assigned route and current role per protected interaction. The browser holds an HTTP-only session cookie and a transient synchronizer value. |
| View | Signed out, loading, ready, pending, confirmed, unavailable, refused or unknown. Only the current login and request generation may update it. |
| Review | Disabled, draft, active or paused, exact numeric revision, digest and two separate grant indicators. No digest when disabled. |
| Confirmation | One reviewed publish or resume snapshot. Discard on cancellation, revision change, loss of authority or stale response. |
| Retry input | Canonical lowercase delivery UUID. Consume once, clear promptly and never store in history. |
| Audit | Zero to 64 redacted decisions visible only to the assigned auditor. |

A draft resets both grants. Current opt-ins permit independent approval.
Pause fences delivery until authorized resume. Neither replay nor an
uncertain outcome can supply a missing opt-in or a receipt. A restored
page starts without a usable previous decision. The service owns the
authoritative state. No schema migration or new recipient data.
