# Ephemeral assessment model

| Record | Identity and lifetime | Invariant |
| --- | --- | --- |
| Source | Release digest, installed version, issuer and audience per run | Bound before any read |
| Binding | Independent patient, link generation and grant | Compare current state on read and use, reject older generations |
| Observation | Subject, encounter, assertion and revision, provenance references | A fresh read stays in its original scope |
| Control | Known transition and unaffected history | Independent of the reader, never supplied as missing evidence |
| Revision | Same assertion, distinct successor and exact predecessor | Repeat is idempotent. Retired revisions never reappear as current |
| Result | Capability, verdict, closed reason and elapsed duration | No identifier, payload or verbatim error survives |

A planned exercise becomes attempted, then controlled or incomplete. A completed
negative comparison can be unsupported. An unexecuted one stays unproven. No state
permits clinical publication. Dispose of all inputs on exit and enforce the shorter
watchdog even on loss of the launcher.

An assessment outcome is distinct from the eight evidence observations.
The approved outcome is **ineligible** only when the full negative case
is reproduced. Otherwise the current run is inconclusive and the recorded
exclusion stands. No state can make the source clinically eligible.
