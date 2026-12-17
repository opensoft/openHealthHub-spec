# Evidence index for the 0.14.0 rehearsal

Read each row with its feature evidence and the [cumulative results](evidence.md).
The [owner record](../../openspec/changes/verify-exchange-operations/decision.md)
binds these records to reviewed revisions. The [operator procedure](quickstart.md)
describes the exact reproduction boundary. A row identifies the test or
observation to inspect. It cannot certify a passing result on its own.

**Local** covers reproducible isolated contracts and service fixtures.
**Installed** includes exercises with disposable runtimes, peers or browsers
and their supporting negative tests. **Controlled** covers fault injection
and measured timing. Hosted results, skipped coverage and private fetches
are recorded separately. An installed row does not imply hosted installation.
All results are synthetic. Site approval, public release, real credentials,
live billing and clinical eligibility remain outside this decision.

The 001 mapping is retrospective. OpenEMR 8.6.0 evidence qualifies only
the approved negative assessment. It gives no clinical credit. The 010
submitted-state exercise used a policy flag and no previously submitted claim.

| Requirement | Scope | Observation to check | Evidence |
|---|---|---|---|
| 001.FR-001 | local | peer and schema pin verification | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-002 | local | temporary comparison ledgers | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-003 | local | signed evidence and finality refusals | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-004 | local | native predecessor and correction holds | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-005 | local | withdrawal scope and access stop | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-006 | local | replay and conflict handling | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-007 | local | reference-only payload checks | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-008 | local | scope and evidence mismatches | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-009 | local | accepted, retry and reconcile separation | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.FR-010 | local | independent link revocation profile | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.SC-001 | local | both native ledgers and repeat | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.SC-002 | local | invalid evidence refusals | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 001.SC-003 | local | 45 native, eight comparison and four profile cases | [exchange-foundation](../001-exchange-foundation/evidence.md) |
| 002.FR-001 | local | service identity and TLS rejection | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-002 | local | binding and patient-link isolation | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-003 | local | operation-specific grants | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-004 | local | current authority and retirement | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-005 | local | scoped emergency pause | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-006 | local | historical withdrawal binding | [route-authorization](../002-route-authorization/evidence.md) |
| 002.FR-007 | local | private test trust and disposal | [route-authorization](../002-route-authorization/evidence.md) |
| 002.SC-001 | local | seven authorized and denied operations | [route-authorization](../002-route-authorization/evidence.md) |
| 002.SC-002 | local | revocation before effect | [route-authorization](../002-route-authorization/evidence.md) |
| 002.SC-003 | local | historical refusal cases | [route-authorization](../002-route-authorization/evidence.md) |
| 002.SC-004 | local | isolation and deadline probes | [route-authorization](../002-route-authorization/evidence.md) |
| 003.FR-001 | local | transactional source outbox | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-002 | local | target acknowledgment gate | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-003 | local | identity conflict refusals | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-004 | local | predecessor and ordering checks | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-005 | local | bounded attempts and retry intervals | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-006 | local | recipient ledger commit | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-007 | local | receipt and action binding | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-008 | local | paused restore and witnessed state | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-009 | local | agreement before resumption | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.FR-010 | local | private retention controls | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.SC-001 | local | commit interruption cases | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.SC-002 | local | expired lease and recovery checks | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.SC-003 | local | lost reply deduplication | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.SC-004 | local | stale restore and missing evidence refusals | [durable-delivery](../003-durable-delivery/evidence.md) |
| 003.SC-005 | local | cumulative reference and authorization suites | [durable-delivery](../003-durable-delivery/evidence.md) |
| 004.FR-001 | local | private HTTPS and client authentication | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-002 | local | native origin validation | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-003 | local | tenant status and capabilities | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-004 | local | durable duplicate result | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-005 | local | single-use request consumption | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-006 | local | finality and confirmation checks | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-007 | local | correction lineage | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-008 | local | withdrawal completeness | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-009 | local | comparison with native ledger | [exchange-api](../004-exchange-api/evidence.md) |
| 004.FR-010 | local | expiry and teardown probes | [exchange-api](../004-exchange-api/evidence.md) |
| 004.SC-001 | local | five operation cases | [exchange-api](../004-exchange-api/evidence.md) |
| 004.SC-002 | local | repeat sends and acknowledgments | [exchange-api](../004-exchange-api/evidence.md) |
| 004.SC-003 | local | two synthetic participant bindings | [exchange-api](../004-exchange-api/evidence.md) |
| 004.SC-004 | local | independent history comparison | [exchange-api](../004-exchange-api/evidence.md) |
| 004.SC-005 | local | negative isolation controls | [exchange-api](../004-exchange-api/evidence.md) |
| 005.FR-001 | local | scoped administrative identity | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-002 | local | draft from disabled state | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-003 | local | independent grants and publication | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-004 | local | current pause boundary | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-005 | local | retry limited to original work | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-006 | local | redacted scoped result | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-007 | local | management audit outcomes | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-008 | local | marker and allowlist checks | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-009 | local | temporary state and encryption | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.FR-010 | local | absolute expiry on recovery | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.SC-001 | local | two-tenant publication controls | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.SC-002 | local | pause effect verification | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.SC-003 | local | accepted and denied audit checks | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.SC-004 | local | abandonment and expiry | [exchange-administration](../005-exchange-administration/evidence.md) |
| 005.SC-005 | local | inherited and management suites | [exchange-administration](../005-exchange-administration/evidence.md) |
| 006.FR-001 | installed | pinned 8.6.0 and issuer verification | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-002 | installed | separate patient sessions and read attempts | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-003 | installed | 36 invalid local bindings refused | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-004 | installed | no inferred finality from unavailable history | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-005 | installed | no credit for default verification | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-006 | installed | no unsupported successor claim | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-007 | installed | no implicit withdrawal claim | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-008 | installed | consent and link loss assessed separately | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-009 | installed | negative assessment disposition only | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.FR-010 | installed | private teardown with zero publication | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.SC-001 | installed | no invalid binding qualified, clinical histories unavailable | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.SC-002 | installed | zero false credits | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.SC-003 | installed | individual refusals, no invented transitions | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.SC-004 | installed | read limitation retained, no inference of access | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 006.SC-005 | installed | six refusals per history, zero targets | [openemr-read-assessment](../006-openemr-read-assessment/evidence.md) |
| 007.FR-001 | installed | pinned Frappe installation | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-002 | installed | protected request and CSRF handling | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-003 | installed | current role and tenant resolution | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-004 | installed | scoped editor draft | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-005 | installed | participant authority excluded | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-006 | installed | independent pause | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-007 | installed | scoped retry | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-008 | installed | private non-cacheable response | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-009 | installed | separate Rust observation | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.FR-010 | installed | exit and watchdog removal | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.SC-001 | installed | two-tenant seven operation flow | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.SC-002 | installed | concurrent approval | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.SC-003 | installed | pause and retry boundaries | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.SC-004 | installed | sensitive markers absent | [frappe-integration](../007-frappe-integration/evidence.md) |
| 007.SC-005 | installed | normal and abandoned cleanup | [frappe-integration](../007-frappe-integration/evidence.md) |
| 008.FR-001 | installed | current browser sessions | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-002 | installed | denied or ambiguous request | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-003 | installed | role-aware view and version | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-004 | installed | independent confirmation | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-005 | installed | browser pause controls | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-006 | installed | original retry control | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-007 | installed | pending and uncertain responses | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-008 | installed | keyboard and viewport checks | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-009 | installed | inert redacted content | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.FR-010 | installed | isolated browser and session cleanup | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.SC-001 | installed | seven operations and independent Rust evidence | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.SC-002 | installed | concurrent approval race | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.SC-003 | installed | uncertain responses and cancellation | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.SC-004 | installed | four roles across supported widths | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 008.SC-005 | installed | privacy and disposal probes | [frappe-administration-screen](../008-frappe-administration-screen/evidence.md) |
| 009.FR-001 | installed | separate participant scope | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-002 | installed | restricted review and opt-in | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-003 | installed | trusted view and side | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-004 | installed | single-use confirmation | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-005 | installed | dual grants before publication | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-006 | installed | atomic withdrawal pause | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-007 | installed | current permission at effect | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-008 | installed | denial and uncertainty handling | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-009 | installed | isolated tenant comparison | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.FR-010 | installed | retention and audit limits | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.SC-001 | installed | four assignments | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.SC-002 | installed | both orders and explicit publication | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.SC-003 | installed | active withdrawal stop | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.SC-004 | installed | no unauthorized retries or disclosures | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 009.SC-005 | installed | 16 participant scenarios | [participant-opt-in](../009-participant-opt-in/evidence.md) |
| 010.FR-001 | installed | freshly installed peer sets | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-002 | installed | current grants and approval | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-003 | installed | cross-tenant denial | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-004 | installed | committed reference handoff | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-005 | installed | native receipts and lost reply | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-006 | installed | current authorized review | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-007 | installed | stop before final effect | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-008 | installed | either participant can revoke | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-009 | installed | native histories compared with direct control | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.FR-010 | installed | isolated disposal | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.SC-001 | installed | two tenant pairs and separate control | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.SC-002 | installed | single native effect per accepted final | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.SC-003 | installed | history and direct outcome comparison | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.SC-004 | installed | both participant stop paths | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 010.SC-005 | installed | 17 scenarios in 18 cases | [installed-peer-exchange](../010-installed-peer-exchange/evidence.md) |
| 011.FR-001 | installed | interrupted source and journal commits | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-002 | installed | original binding recovery | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-003 | installed | single sender and ordered outbox | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-004 | installed | three attempts with bounded waits | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-005 | installed | uncertain receipt reconciliation | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-006 | installed | generation change on restore | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-007 | installed | multi-ledger agreement before release | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-008 | installed | direct path handback fencing | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-009 | controlled | original 64 decisions and 240 seconds | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.FR-010 | installed | private key and resource removal | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.SC-001 | installed | four interruption points | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.SC-002 | installed | no duplicate effects on restart | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.SC-003 | installed | paused recovery from outdated copy | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.SC-004 | installed | handover in both directions | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 011.SC-005 | controlled | absolute deadline and teardown | [exchange-recovery](../011-exchange-recovery/evidence.md) |
| 012.FR-001 | installed | closed versioned release | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-002 | installed | two matching builds and detached signature | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-003 | installed | service and offline administration payload | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-004 | installed | configuration rejection paths | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-005 | installed | target prerequisites and ownership | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-006 | installed | clean offline installation | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-007 | installed | disjoint service scopes | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-008 | installed | exclusive target identity | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-009 | installed | interrupted durable installation | [exchange-package](../012-exchange-package/evidence.md) |
| 012.FR-010 | installed | stop, restart and removal | [exchange-package](../012-exchange-package/evidence.md) |
| 012.SC-001 | installed | same binary and package from two builds | [exchange-package](../012-exchange-package/evidence.md) |
| 012.SC-002 | installed | unchanged state on refusal | [exchange-package](../012-exchange-package/evidence.md) |
| 012.SC-003 | installed | two fresh independent installations | [exchange-package](../012-exchange-package/evidence.md) |
| 012.SC-004 | installed | idempotence after restart | [exchange-package](../012-exchange-package/evidence.md) |
| 012.SC-005 | installed | sentinel-preserving removal | [exchange-package](../012-exchange-package/evidence.md) |
| 013.FR-001 | installed | verified base and signed delta | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-002 | installed | transition binding to original owner | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-003 | installed | single coordinator checks | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-004 | installed | additive PostgreSQL journal migration | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-005 | installed | mixed generations refused | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-006 | installed | 21 recorded boundaries | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-007 | installed | conflict and uncertain progress hold | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-008 | installed | compatible paused reversal | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-009 | installed | coordinated restore and late evidence | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.FR-010 | installed | unsafe handback rejection | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.SC-001 | installed | approved version and database pair | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.SC-002 | installed | disjoint tenant histories | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.SC-003 | installed | interrupted intent and applied steps | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.SC-004 | installed | both returns with fresh release authority | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 013.SC-005 | installed | no unverified sender | [exchange-upgrades](../013-exchange-upgrades/evidence.md) |
| 014.FR-001 | installed | binary, authority and journal probe | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-002 | installed | independent pause after receiver loss | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-003 | installed | two five-second misses | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-004 | controlled | bounded counters and input refusals | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-005 | controlled | immediate alerts and stall threshold | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-006 | controlled | deduplication and verified recovery | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-007 | local | guide identity and unsafe action refusals | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-008 | installed | cold operation and four hidden faults | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-009 | local | detached identity and requirement inventory | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.FR-010 | local | drift and missing evidence rejection | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.SC-001 | installed | independent observation and unknown state | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.SC-002 | controlled | 30-second boundary and two-sample recovery | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.SC-003 | installed | tenant, baseline ledger and marker checks | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.SC-004 | installed | clean operator, return and disposal | [exchange-operations](../014-exchange-operations/evidence.md) |
| 014.SC-005 | local | 13 scenarios and all 204 references | [exchange-operations](../014-exchange-operations/evidence.md) |
