# Persistent profile data model

All examples use isolated synthetic references. No hub table or backup may contain facts. Retain only bounded aggregate observations outside the installation.

| Record | Identity and validation | Transition or invariant |
|---|---|---|
| Candidate | Profile, platform, distribution digest, guide, signer, configuration, binary, inventory and pinned revisions | Independently verified or refused before mutation. Changes reopen qualification |
| Installation | Candidate, target, mediated and disjoint control resource sets, trust epoch | Absent → verified disabled → separately approved window → fenced. No grant at startup |
| Principal | Issuer, unique key, role, purpose, audience, scope, generation, validity and revocation | Fresh verification on action and effect. Replace atomically, reject previous. Monitor has no write capability |
| Route | Tenant, participants, exact binding and versions, source link, grants, publication and pause | Independent participant decisions and publication. Retirement terminal. Pause dominates. Resume needs a separate approver |
| Window | Installation, run, binding, holder, authority, real start and cutoff, modeled offset | Disabled until fresh approval. Three 480-second windows or 20-second trial windows. Deny and fence on loss, expiry or conflict. Real attendance remains a separate site record |
| Sender | Immutable generation, predecessor, witness, started time, count, current writer and checkpoint | Disabled → exclusive → draining → fenced or retired. At most 240 seconds and 64 decisions. No restart reset |
| Obligation | Opaque event, message and delivery, bound digest, predecessor, attempt count, lease, native commitment and receipt | Queued → leased → settled or held. Three attempts maximum. Never infer absence. No change of recipient |
| Read | Independent request, single-use nonce, exact source, consent, link, versions, lineage, review revision and finality | Recheck at transient release. Consumed even across restart. No clinical content in the record |
| Witness | Independent monotonic revision, active writer, checkpoint, effect totals, spent requests, revocations | Outside restore set. Disagreement or missing history holds both paths |
| Observation | Installation sequence, independent elapsed time, set, slot, counts, resource bounds, cause and receipt | Unknown after two misses. Incident clears only on two healthy samples. Clearance cannot authorize work |
| Recovery | Original failure time, verified checkpoint, fenced writer, compared histories, usable authority and verified pause time | Verified within 3,600 seconds or failed. Resume is a different decision |
| Retention | Class, owner, purpose, scope, policy and version, allowed storage, oldest creation, deadline, copies, exception disposition, destruction and verification | Children inherit earliest expiry. No set closure on unreconciled effects. Destroy on time even on failure |
| Disposition | Exact candidate, reviewers, coverage, exceptions, open findings, site evidence and distinct decisions | Qualification, site, disabled installation and activation are separate. Unknown or changed inputs block the affected decision |

An independent clock covers each transition. A reboot or discontinuity cannot establish continuity. A read receipt, a spent request and a settled notification have different identities.
