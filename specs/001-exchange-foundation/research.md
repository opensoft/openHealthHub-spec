# Phase 1 decisions and evidence

This is a retrospective of the committed implementation. It requires no live
vendor discovery or new architecture decision.

| Decision | Evidence and reason | Alternative considered |
| --- | --- | --- |
| Keep native versions independent | [Lock](../../contracts/upstreams.lock.json) pins clinical facts 2.0 and patient-link 1.0. They have independent lifecycles. | A single version switch would mislabel link revocation. |
| Verify exact Git objects | The exporter checks heads, gitlinks and both packaged schema bytes. A newer default branch can differ. | Testing whatever is checked out could invalidate comparison. |
| Separate peers | Independent temporary identities and ledgers prevent reused receipts from masking differences. | A single ledger would obscure contamination. |
| Observe native outcomes | Rust checks the projected bundle after native delivery, including digest and binding. | Routing through an imaginary service would overstate the test. |
| Preserve human review | A correction or withdrawal invalidates a prior review. The practice owns submitted work. | Automatic claim cancellation would exceed the exchange's authority. |

The reviewed inputs are listed in [evidence](evidence.md). No live patient, payer,
site or operational validation was used to resolve these choices.
