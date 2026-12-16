# Research and clarification · 2026-12-15

The [ratification](../../openspec/changes/add-participant-opt-in/decision.md)
settles the scope, users, state model, limited authority, failure modes,
interaction, concurrency, lifetime and exclusions. No further owner decision
was needed for specification. A lost reply never establishes a stop.

1. Reuse the [005 management contract](../005-exchange-administration/contracts/management.md)
   on the existing private Rust service. The [pilot](https://github.com/opensoft/openHealthHub-code/blob/d9926600eda64a017760bbb91fa4f4e002a11c0e/tests/pilot.py)
   provisions a fresh issuer and disjoint TLS contexts. Sharing its general
   API or a key with the terminal would expose clinical operations.
2. Use the existing exchange image, Python 3.12 and its libseccomp 2 on
   Linux amd64. Launch each terminal and decision adapter with separate
   descriptor sets and an additional default-deny filter before input.
   Direct filesystem access, network sockets and process inspection are
   unnecessary. An ordinary same-user subprocess could read shared files.
   A dedicated trusted transport owns each fixed control connection. A
   private channel avoids a new listener or site. Verify isolation before use.
3. Bind confirmation to one prompt using fresh randomness. The digest
   survives a grant. A revision and both decisions distinguish competing
   approvals. Treat a lost reply as unknown even if later review agrees.
4. Keep the independent editor, approver, operator, auditor and receiver
   in the existing synthetic harness. Use the actual Rust journal and
   receiver counts. A transcript alone cannot establish a committed effect.
   Preserve separate [installed session](../007-frappe-integration/quickstart.md)
   and [browser qualification](../008-frappe-administration-screen/quickstart.md).
5. Use the locked CLI, actual private peers and existing inputs. Recompute
   the 006 and 007 archive digests, dependency inventories and browser
   hashes before suites. No new packages or live installation.
