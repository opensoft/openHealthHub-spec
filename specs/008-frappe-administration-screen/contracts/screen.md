# Browser interface · synthetic installation only

One fixed loopback origin at port 8080. Serve the non-cacheable screen at
`/screen` with fixed local styles and script. The browser posts to
`/screen/login`, `/screen/submit` and `/screen/logout`. Reject unsupported
paths, methods, origins, scope overrides, duplicate names and query
arguments. The original installed POST paths retain their 007 behavior.
Login accepts only generated username and password, establishes the
framework session and returns the mapped role and required synchronizer
header. Use the current session and token for subsequent actions. No
participant, service selector or management credential reaches the page.

| Visible action | Role | Additional fields |
| --- | --- | --- |
| Review | Editor, approver, operator | None |
| Draft | Editor | Reviewed revision |
| Publish or resume | Approver | Exact reviewed revision and full digest after confirmation |
| Pause | Operator | None |
| Retry | Operator | Reviewed revision and original delivery ID |
| Audit | Auditor | None |

Use the [existing projections](../../005-exchange-administration/contracts/management.md)
without additional management fields. A confirmed retry acknowledges only
the operation. Empty, invalid, late or lost responses never establish an
effect. Keep missing and foreign work indistinguishable. No automatic
mutation retry. An invalid session clears protected state. Sign-out and
history return clear pending inputs and confirmations. Present state with
plain text and labeled controls, live feedback, visible focus and keyboard
access at both required widths.
