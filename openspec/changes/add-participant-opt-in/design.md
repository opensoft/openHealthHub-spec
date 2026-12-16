# Design · Independent participant clients

## Context

[Management v1](../../../specs/005-exchange-administration/contracts/management.md)
already defines the operations and [Rust enforces the transition rules](https://github.com/opensoft/openHealthHub-code/blob/d9926600eda64a017760bbb91fa4f4e002a11c0e/durable-delivery/src/bin/exchange/control.rs#L86-L137).
The source and destination [peer identities](https://github.com/opensoft/openHealthHub-code/blob/d9926600eda64a017760bbb91fa4f4e002a11c0e/durable-delivery/src/bin/exchange/policy.rs#L164-L185)
also carry exchange privileges. Giving either client a peer key would
give it more power than the three actions in the [proposal](proposal.md).
[008](../add-frappe-administration-screen/proposal.md) deliberately
keeps both identities out of Frappe.

## Goals / Non-Goals

Meet [PI1–PI6](specs/participant-opt-in/spec.md) on synthetic loopback.
Use a trusted local provisioner to assign each participant a session.
This proves separation for the supplied identities. Real organization
enrollment, human identity proofing, a general participant portal,
new policy content, patient consent management and changes to Rust
privileges are outside this proposal.

## Decisions

### 1. Separate the two participants and their transports

Run the same small terminal program in separate isolated processes for
source and destination. Each receives one private, short-lived channel
to its own trusted adapter and only the streams required for interaction.
Use distinct channels, process isolation and disjoint credentials for
both tenants. A shared role selector would let the client choose its
authority. Adding controls to Frappe would give administrators a path to
participant privileges.

Provision each adapter independently from a trusted fixture. Bind its
session, participant identity, tenant, route, server trust, control
endpoint and safe display aliases together before launch. Verify the
binding against the assigned client and peer. Fail closed on mismatch
or replacement. Bind channel ownership and lifetime to that process.
Forbid other handles, key files, inherited signing access, unrestricted
networking and cross-process inspection by the client. Never supply
credentials through command arguments, environment or terminal input.

Accept only bounded, strictly framed requests for review, selection,
confirmation or cancellation. Keep the current review and pending
decision in the adapter. Accept no caller-supplied wire fields. Build
only the corresponding review, grant or revoke POST to the fixed
`/management/v1/control` endpoint using the assigned mutual TLS identity.
Inject operation, tenant and route internally. Add the reviewed revision
and digest only for grant or revoke. Use one bounded deadline through
connection, handshake, request and response. Never expose a generic
transport, new network listener, delivery path or signing interface.

### 2. Confirm a single reviewed transition

Display the assigned synthetic aliases and side, both opt-ins, state,
revision and digest. Identify whose grant changes and explain the
consequence before confirming. A draft digest identifies the version
under review. It conveys no clinical content. A digest alone cannot
detect a concurrent grant because grants advance the revision only.

Use a single-use, session-bound confirmation tied to the selected
operation and displayed snapshot. Require a fresh deliberate response
specific to that prompt. Reject queued input from an earlier prompt.
Invalidate on cancel, replacement, expiry, interruption or dispatch.
Prevent overlapping commands. Review again before another decision.

| Prior state | Confirmed action | Expected state |
| --- | --- | --- |
| Disabled | Neither action available | Disabled |
| Draft | Grant or revoke own bit | Draft |
| Active | Revoke own grant | Paused |
| Paused | Grant or revoke own bit | Paused |

Check the previous bit permits the change. Require the opposite bit to
stay fixed, the requested bit to flip, the digest to stay fixed and
the revision to advance by exactly one without overflow. A redraft by
the editor resets both bits. Publish and resume still require a separate
approver, both grants and a current review. A participant can withdraw
permission even if Frappe is offline.

### 3. Keep uncertainty visible

Accept only the authenticated, correlated Management v1 result for this
request. For a success require the bounded, complete, non-cacheable 200
response with exactly one each of `state`, `revision`, `digest`, `source`
and `destination`. Validate the state, unsigned 64-bit integer, full
64-character lowercase hexadecimal digest and two booleans. The
disabled state requires revision zero, an empty digest and no grants.
Every other state requires a positive revision and a full digest.
Draft and paused can have zero, one or both grants. Active requires
both grants. Reject duplicate or additional fields, invalid types,
impossible transitions and terminal control text.

Distinguish a local refusal, an authenticated definitive denial, a
confirmed transition and an unknown outcome. Once dispatch is possible,
treat any ambiguous failure as unknown. Drop the channel for a broken
exchange and discard late replies. Never resubmit a decision or silently
refresh it onto a new revision. Show how to review again and when to
contact the independently authorized operator for an urgent pause.
A later review shows current state. It cannot prove who caused it.

### 4. Verify actual outcomes independently

Exercise real terminal input and output, separate adapters and existing
Rust services for two tenants. Observe state with a separate authorized
reviewer and audit with an independent auditor. Compare revisions, grant
bits, journal entries, authorization boundaries and receiver counts.
Distinguish rejection before dispatch from a recorded service denial.
Use synchronized races and separately controlled fault cases, including
a lost reply after commit. Verify that a local refusal sends no request,
that an authenticated service refusal leaves policy unchanged and that
the independent observer can establish a commit even when the client
cannot. Keep fault injection and observer authority
outside participant and administration interfaces. Repeat inherited
installed Frappe and browser checks independently.

Use fresh trust, private loopback, isolated unprivileged processes,
read-only runtime images and bounded volatile storage. No shared bench,
host networking, host mounts, published ports, external traffic or
persistent terminal history. Verify confinement and independent expiry
before testing. Scan output and diagnostics for prohibited markers in
memory. Keep only redacted results. Limit audit fields to time, run,
role, revision, operation, outcome and counts using the existing aliases.
No stored facts. Protect temporary ledgers, references and backups with
encryption and separate key custody. Apply the [existing deadlines](../add-exchange-runtime/owner-ratification.md)
on normal exit and abandonment.

## Risks / Trade-offs

- A compromised adapter holds wider authority. Confine each trusted
  adapter separately, limit its reachable service to the control port
  and demonstrate that clients cannot recover its key or redirect it.
- Reviews consume journal capacity. Use explicit reviews without polling,
  budget observers within the 64-entry bound and use fresh runs before
  exceeding the 240-second lifetime. Preserve fail-closed retirement.
- Revocation can race with an external effect. Prove the next check denies
  old authority and reconcile uncertain deliveries under existing rules.
  Never promise reversal of an effect already committed.
- Terminal qualification proves one synthetic interaction model. It
  confers no live participant identity, source eligibility or site approval.

## Migration Plan

Start only in a fresh disposable run after ratification and entry checks.
There is no site, schema or permission migration. Roll back by terminating
the run, invalidating its channels and trust, verifying cleanup and
returning to the [008 assembly](https://github.com/opensoft/openHealthHub/commit/1b904ca5e5ae313129f87d407eef46d509a9745d).
