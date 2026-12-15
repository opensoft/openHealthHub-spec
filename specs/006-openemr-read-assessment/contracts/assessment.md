# Read and reporting contract

The controller prepares two synthetic patients in one disposable release. It records
which source actions succeeded. Only the observer consumes patient-level Patient,
Encounter, Condition and Provenance reads. Accept the exact issuer and audience,
current link and scope, and scoped references only. Require loopback TLS with
run-specific trust. Deny changes of authority on both sides of the read.
No shared database access for the observer, write scope, export or exchange sink.

| Capability | Minimum distinguishing evidence | Counterexample or missing control |
| --- | --- | --- |
| Identity | Distinct authorized subjects and scoped references | Any ambiguity stops use |
| Finality | Verified signature specific to the signed visit and revision | Constant status cannot distinguish the states |
| Confirmation | Explicit clinician action on that assertion revision | Default confirmation confers no credit |
| Provenance | Exact clinician and target revision | Generic authorship is insufficient |
| Correction | Known predecessor and different successor, repeat unchanged | A timestamp supplies no predecessor |
| Withdrawal | Explicit retraction of the exact expected set | Search absence supplies no targets |
| Source permission | First post-loss denial after success with unaffected control | Transport loss supplies no denial |
| Local link | Fresh denial between read and use | A cached grant cannot extend authority |

Report only enumerated capabilities, verdicts and reason codes and bounded relative
times in milliseconds. A result is complete only with all required source exercises
and verified cleanup. Never echo raw errors. Discard all raw materials at teardown,
always within 24 hours. Do not persist per-run reports. Redacted audit output expires
within 30 days. Commit reproducible procedures and aggregate conclusions only.
