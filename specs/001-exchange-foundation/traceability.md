# Coverage and review handoff

This is a map of the existing implementation, not an approval history. Paths
are relative to the specification repository unless the code component is named.
[Profile](contracts/profile.md) · [Test evidence](evidence.md) · [Tasks](tasks.md)

| Scope | Feature requirements | Checks or limit |
| --- | --- | --- |
| EHR compatibility, Preserve both native contracts | FR-001, FR-010 | Export, byte checks, independent link schema and native pin rejection |
| EHR compatibility, Signed billing evidence | FR-003, FR-007 | Signed read, extra content and unconfirmed source tests |
| EHR compatibility, Exact version lineage | FR-004, FR-005, FR-006, FR-010 | Native holds and replay, Rust correction and withdrawal checks |
| EHR compatibility, No shared side effects | FR-002, SC-003 | Disposable pair setup, loopback HTTP and clean peer checkouts |
| Routing, Explicit opt-in route | FR-008, FR-009, SC-002 | Offline binding checks only. No live authorization service |
| Routing, Reliable delivery | FR-006, SC-001 | Both native ledgers. Hub persistence and independent retry workers outstanding |
| Routing, Standalone operation | Deferred | Requires the service and an administration outage test |
| Routing, Isolated administration | Deferred | Requires a real administrative change and approval flow |

## Review and admission

The implementation came first. [Owner decisions](../../openspec/changes/define-exchange-baseline/owner-ratification.md)
were recorded on 2026-12-13. Original branch review and admission evidence are unavailable.
The backfill makes no assertions about prior approval and grants no authority.
Use the assembly and spec heads together when reviewing this packet. Confirm
the code pin has not moved. Resolve review findings and record the disposition
of deferred routing requirements before archiving. Recompute assembly pins if a
merge rewrites the spec commit. No site change belongs to this handoff.
