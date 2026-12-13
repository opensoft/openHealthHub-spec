## Why

A shared exchange should let a practice use more than one chart source without rewriting billing rules. First prove that it preserves the meaning of a signed visit, a correction and a withdrawal. The accepted openChart and openPractice connection remains the reference.

## What Changes

- Define a Java-free Rust service boundary with a separate Frappe administration app.
- Specify an opt-in billing route, a pointer-only event, a versioned facts read and a correlated receipt.
- Exercise both pinned upstream adapters with generated credentials, disposable ledgers and synthetic records.
- Leave shared QA, all clinical routing, permissions and checkpoint history unchanged.

## Capabilities

### New Capabilities

- `exchange-routing` defines source authority, isolation, access and delivery semantics.
- `ehr2-compatibility` defines the openChart to openPractice billing comparison and recovery conditions.

### Modified Capabilities

None. This proposal makes no changes to either source contract.

## Impact

The specification repository owns the compatibility profile and examples. The code repository hosts the offline reference harness. The assembly locks reviewed inputs together. A running hub, live migration, real records, payer traffic and OpenEMR access are outside this change.
