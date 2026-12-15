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

## T006 · Patient consent in the disposable release

The controller uses the source's portal enrollment service for two generated
patients. A fresh browser context presents each patient's own login and the
source's consent form. Decline once and require a state-matched denial with
no code. In separate contexts, approve exactly the four patient reads with
PKCE. Each approval must return to the fixed loopback callback with the
matching state. Each code is exchanged once. A successful registration,
redirect or login cannot establish consent by itself.

Only the generated patient's own access token may accompany a read. The
reader checks the returned patient context against its independent fixture
binding and checks scope and expiry. Its resource client carries no browser
cookies. Restrict the real read exercise to two known resource paths for each
patient. Verify each returned resource identity and encounter subject. Compare
the current binding again after the read and before use. An ended link refuses
the held observation even when source permission may still exist. Keep patient
denial, local link termination and source revocation distinct.

The [8.6.0 response formatter](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Common/Auth/OpenIDConnect/OEIdTokenResponse.php)
omits API labels in the response scope field and the
[scope repository](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Common/Auth/OpenIDConnect/Repositories/ScopeRepository.php)
can include the nonce marker. Neither variation changes the required patient
read scopes. Reject wider, missing or unrecognized privileges. Discard credentials,
form data and responses in the disposable run. Only closed aggregate fields
may leave it.
