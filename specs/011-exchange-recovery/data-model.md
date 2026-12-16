# Recovery records and invariants

| Record | Identity and contents | Lifetime and checks |
|---|---|---|
| Run | Fresh route binding, creation, original deadlines, trust, independent generation | One synthetic service. Missing or contradictory identity closes access. |
| Source intent | Original event, message, destination, encounter, sequence and delivery references | Created in source commit. Verify installed outbox, exact pin set and peer eligibility. |
| Delivery | Bound intent, ordered state, attempt count, earliest retry, lease token, expiry, generation and outcome | Durable in PostgreSQL. Only one current owner per stream. Original clocks survive restart. |
| Effect | Practice binding, message, outcome and committed receipt evidence | Practice owned. Compare from a separate reader. No notification creates a charge. |
| Witness | Independent high-water evidence, generation, active path, revision, consumed requests, authority, holds, retirement and decision count | Excluded from backup. Progress is monotonic even across restore. |
| Checkpoint | Authenticated hub state, run and progress at capture | Expires at original removal boundary. Never contains facts, keys or a renewable grant. |
| Handoff | Fenced path, intended successor, common checkpoint and distinct approval | Only one active path. Every interruption preserves the fence. |

A committed intent may become eligible, leased, uncertain and finally settled.
An independently confirmed absence may return it to eligibility only after
lease expiry and backoff within budget. A gap, conflict, exhausted attempt or
unresolved outcome stays held. Late completion cannot release a successor.
Restore and handback both enter a paused barrier. Only reconciled current
authority and separate approval can activate a new sender. Retirement is
terminal. Discard all volatile state at teardown, at latest 24 hours from
creation. Sanitized exports expire within 30 days.
