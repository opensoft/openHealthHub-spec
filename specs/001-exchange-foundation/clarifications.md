# Clarification record

Retrospective review on 2026-12-13. No new owner statements were collected.

| Question | Resolution | Basis |
| --- | --- | --- |
| What does the comparison prove? | Native direct results agree with a second native pair whose evidence is checked offline. | Comparison scenario and the [design](../../openspec/changes/define-exchange-baseline/design.md) |
| What does 2.0 replace? | Clinical facts only. Independent patient-link 1.0 remains pinned. | [Upstream lock](../../contracts/upstreams.lock.json) |
| Is a receipt permission to bill? | No. The recipient must perform a current read and separate review. | [Profile](../../contracts/v1/README.md) and receipt actions |
| Can the harness talk to QA? | No. Synthetic loopback only. | Explicit project scope and isolated tests |
| Does Phase 1 include the service? | No. Server, durable queue, management interface and OpenEMR work are deferred. | [OpenSpec tasks](../../openspec/changes/define-exchange-baseline/tasks.md) |

The owner still needs to decide whether to accept the retrospective record and
adopt its proposed boundaries. That is an approval decision, not a missing
functional definition for the offline baseline.
