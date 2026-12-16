# Participant terminal and control boundary

Use one isolated terminal per assignment. No endpoints, identities,
keys or selectors on its command line. Read one bounded ASCII line at a
time. Accept `review`, `grant`, `revoke`, `confirm <challenge>`, `cancel`
or `quit`. Reject ambiguous whitespace, extra fields and unknown commands.
EOF closes the session. Never echo input or upstream errors. Display only
fixed instructions, trusted aliases, side, policy and single-use prompt.

Only the adapter keeps the pending selection and exact reviewed state.
Use private process channels and finite frames. Validate both endpoints
against the provisioned assignment. Consume the prompt before submission.
The transport accepts only a closed command, never caller-selected scope.
Use TLS 1.3 to the assigned loopback control port with a fresh peer identity
and verified server. Bound connection, handshake, write and read by one
deadline of at most five seconds. No redirects, retries or background polling.

POST only `/management/v1/control` using [Management v1](../../005-exchange-administration/contracts/management.md).
Set tenant and route from the trusted binding. Review takes no other fields.
Grant and revoke require the reviewed revision and digest. Accept a complete
bounded no-store response with exact framing, unique fields and the
[policy shape](../data-model.md). Confirm only a matching transition.
Discard an invalid review. For an ambiguous submission report unknown,
require review and direct urgent withdrawals to the independent operator.
Never attribute a later state to an uncertain attempt.

Audit only time, run, role, revision, operation, outcome and counts under
the inherited aliases. No journal extension, clinical content or patient
identifiers. Keep confirmation values, digests, private channels and raw
responses out of logs and exports.
