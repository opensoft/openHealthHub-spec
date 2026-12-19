# Implementation plan for persistent deployment

**Branch** `015-persistent-deployment-profile` · **Date** 2026-12-17 · **Spec** [015](spec.md) · **Authority** [owner decision](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) on `2e8695839521ebf339e2dd815c9d4b54a6fbfaa3` and subsequent local start.

## Summary

Qualify one separately signed private profile. A persistent installation supervises disposable, independently authorized writers. Keep the existing direct path, clinical contracts and all 0.14.0 artifacts intact. No real installation, network, site, QA or participant access.

## Technical Context

Use the existing pinned Rust toolchain and PostgreSQL 15 for the independent exchange, Frappe for separate administration, Python for local packaging and observation, and the locked browser and installed peer images. Use isolated Linux amd64 processes, volatile private storage, mutual authentication, independent clocks and external watchdogs. The future VM is a design target only. One synthetic pair plus a disjoint direct comparison and inherited tenant isolation. Retain 240 seconds and 64 decisions per sender. Sample every five seconds. After the [amended feasibility gate](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/design.md), measure 288 complete installed five-second intervals over 1,440 real seconds and recover separately to verified pause within one real hour. Use locked Cargo and Python tests, installed peer comparisons and independent controlled failure drills.

## Constitution Check

Constitution 1.0.0 was reviewed before design and reviewed again against the model and contract. Pass for design only. Evidence for the running implementation remains required.

| Principle | Before design | After design and evidence required |
|---|---|---|
| I | Ratified scope, local authorization and checkout exception only | Separate signed target, generated identities and independently checked isolation. Reject any cross-profile or live use |
| II | Preserve clinical ownership | Native chart and practice histories must exclude billing, diagnosis and submission effects |
| III | Keep peer contracts and version pins | Independent mapping and schema checks at admission and read. Refuse old or substituted inputs |
| IV | Preserve grants, pause, order and historical identity | Witnessed exclusive turnover and fresh votes. Prove holds across restart, revocation and uncertain receipt |
| V | Complete entry and inherited baseline first | Map each scenario, retain actual red and green results and separate reviewed evidence. Hold missing qualification |

## Project Structure

In `spec/specs/015-persistent-deployment-profile` see [research](research.md), [model](data-model.md), [contract](contracts/persistent.md) and [quickstart](quickstart.md). See the [archived profile decision](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) and [amendment](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/decision.md). Plan new profile tooling and tests under `code/persistent/` and the separate Rust writer under `code/durable-delivery/src/bin/persistent/`. Use `code/installed/`, `code/recovery/`, `code/upgrades/` and `code/operations/` as references and regression inputs. Keep peer repositories unchanged. Extend traceability in `spec/ci/` with a failing assertion first.

## Delivery and validation

After ordered entry and complete baseline, start with signed intake and refusal before mutation. Then prove exclusive succession, revocation races and independently verified native effects. Verify retention and observation controls before attempting the automated simulation. Exercise disruptions separately, including partial upgrades and rollback. Require approved compatible input or safe shutdown. Complete local specialist review and independent assessment. Revalidate exact candidates after any fix. The [015 standing decisions](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) govern publication after completed local qualification (Q8), optional provider alternatives (Q10) and conditional admission on exact reviewed inputs (Q11).

## Complexity Tracking

Independent custody, witness, observer and external fencing avoid circular proof after a restore. The supervisor cannot authorize delivery. Preserve deadlines across copies and allow only verified set closure. A missing site attendance record, unapproved receipt lookup or absent site decision cannot be inferred from local tests. Brett approved 015 checkout reuse with exact 002 restoration. Q10 and Q11 change the timing of the specified decisions only. Independent evidence, review and all mandatory checks remain required.
