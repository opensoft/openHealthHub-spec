# Decisions from inspection of the pinned inputs

## Runtime and compatibility

Use the Linux amd64 Frappe 15.128.0 bench and Python 3.11 from
[007](../007-frappe-integration/quickstart.md). Keep administration on the
original image. Install the two source apps (0.1.0) on separate sites via
Frappe's own installer. Include the practice's claimlab package. Both apps
declare jsonschema >=4.18,<5 and rfc3339-validator >=0.1.4,<1. For these
sites only, use the entire eight-wheel Linux closure in openChart's uv.lock.
The practice's tzdata dependency is Windows-only. Its setuptools backend
(>=68) is present at 84.2.1. The chart's flit_core >=3.4,<4 is absent.
Neither backend executes for a Frappe source installation. Exclude package
builds, network resolution and fallback to the harness's 4.25.1. Install
the verified runtime wheels in a separate immutable image because rpds
needs native code and temporary storage is non-executable.

The chart declares a 10.6 MariaDB reference environment. Verify 10.11.19
on this bench by installation, migration and actual transactions. Do not
infer support elsewhere. The after_migrate hooks skip ledger creation
when ehr_exchange is absent. Configure a disabled relationship before
SiteMigration, run the practice's own seed hooks and inspect all 23 tables
including the revocation migration after reconnect. Keep schedulers off.

## Native authority

Use the [pinned peers](../../contracts/upstreams.lock.json). The chart's
clinical-facts.md and both ehr_admission modules require dual-signed empty
inventory transitions on a new pair. With traffic disabled and no grants,
progress through legacy, frozen, drain and retired. Use separate signing
authority outside the sites and publish a read-only current witness.
Verify both retired records and audits before any exchange. Never admit a
clinical 1.0 packet. Check the distinct link contract and keys separately.

Use real Frappe role assignments, generated users and site-local API
credentials. The peers' ehr_transport supports 127.0.0.1 origins only
with paired .localhost site names and the configured Host. Keep mediated
sites in separate network namespaces. Relay only the intended operation
over bounded private pipes. A common network with reachable peer endpoints
would leave the causal test ambiguous. Use an independent direct control.

## Committed effects

Use open_chart.ehr_site.sign, withdraw and explicit scheduler dispatch
(limit one). Match the committed signed event, message, outbox and delivery
digests. The installed final includes Encounter. Advance its version along
with a corrected Condition and bind the predecessor explicitly. For the
independent historical case withdraw a different, uncorrected final.
Whole-encounter withdrawal after a correction can require multiple versions
of the same reference, outside the current unique-target mapping. Hold
unrepresentable histories without changing the mapping.

Use open_practice.ehr_site.receive once. The receipt is a durable native
effect, separate from review. There is no supported receipt lookup after
loss. Apply [Q6](../../openspec/changes/verify-installed-peer-exchange/standing-directions.md)
via read-only practice evidence. Avoid admission helpers with implicit
commits in this path. Preserve the genuine signed answer at the practice
boundary. Neither another POST nor an event replay is a lookup. Use the
exchange's existing receipt reconciliation path. Keep the sender held when
the exact result or an authentic reply cannot be established.

The practice's review calls read_facts and the chart's read. Require an
unused nonce and current authority through release. Review status must
reject obsolete evidence. Rust's existing linked-only pilot needs explicit
verified historical evidence for the authorized exception. Its status and
read operations remain unavailable after unlinking. Observe the journal
independently and keep participant and patient decisions separate.

## Timing

Prewarm sites before issuing authority. Keep each binding independent,
respect the synchronous Rust callback deadline and the source transport
deadline, and never nest an exchange call inside its own callback. Use
fresh isolated runs for additional cases. Instrument practice and source
state during dispatch because the public 202 response can follow handling.
The earlier SQLite pair remains an inherited control only.
