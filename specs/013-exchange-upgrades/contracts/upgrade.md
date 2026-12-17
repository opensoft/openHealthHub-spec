# Private upgrade contract

## Inputs

Supply authenticated 0.12.0 archive and 0.13.0 candidate, each with an
independently approved digest, public signer and detached proof. Pin
the [earlier release identity](https://github.com/opensoft/openHealthHub/pull/13).
Preserve plan 1, recovery 1 and administration 0.1.0. Require the exact
participant, adapter, schema, peer, compiler and platform inventories
in the manifests. The only new schema is the version 1 upgrade journal
from an installation without that journal. Keep peer schemas unchanged.

## Commands

- Plan without mutation. Report versions, expected migration, checkpoint, return policy and affected category on refusal. Do not connect to external destinations.
- Bind one exclusive coordinator to a target, generation and approved plan. Fence ingress and account for work in flight. Verify independent high water and sealed backup before the database change.
- Migrate once under a transaction, inspect the schema and committed identity, switch the executable and verify the running binary and every endpoint before handback. Admit no traffic while a mismatch exists.
- Resume interrupted coordination only with consistent authenticated progress and independently observed effects. A completed migration remains unique even if its reply was lost. Leave contradictory progress intact.
- Return to the earlier executable only with proven read compatibility and no missing commitments. An incompatible manifest forbids direct downgrade. A late receipt requires a new recovery generation and exact peer reconciliation. Retain the independent witness and current commitments.
- Hand back paused. Require current bilateral evidence, complete reconciliation and separate fresh approval. A revoked route cannot resume. Never synthesize receipts or retry automatically.

## Observation and errors

Inspect service state through the private operator pipe and compare with
the actual installed artifacts and both native ledgers. Reject missing,
stale, repeated, cross-installation or unverifiable observations. Return
only bounded categories and aggregate outcomes. Preserve the original
240 seconds, 64 decisions and three attempts per job. No rollback or
restart renews any of these. Preserve clinical and submission histories,
the direct control and the [shared constraints](../../../openspec/changes/verify-installed-peer-exchange/gates.md).
