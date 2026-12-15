# Research and clarifications

The [input review](../../openspec/changes/assess-openemr-read-only/input-review.md)
documents pinned archive contents, declared dependencies, fixed encounter status
and version, verification defaults and provenance targets. Those observations guide
controls. They cannot establish runtime behavior.

The owner’s decision and [design](../../openspec/changes/assess-openemr-read-only/design.md)
resolve all material scope questions. Restrict the observer to patient-authorized
FHIR reads against the isolated release. Use two synthetic histories, one unchanged.
An unavailable control means unproven, even if the projection appears conclusive.
A completed comparison with identical values can disprove the inference from that
field alone. Ended authority overrides a cached observation before use.

Pin a Linux runtime including PHP meeting the shipped autoloader floor and MariaDB.
An unversioned hosted demo cannot establish either source integrity or isolation.
Use only source-supported provisioning and transition paths. If authorization
cannot be staged, separate installation evidence from observation evidence.

## Clarification · 2026-12-15

The [approved amendment](../../openspec/changes/assess-openemr-read-only/owner-ratification.md#006-amendment--negative-assessment-of-openemr-860)
settles the distinction between an absent experiment and an observed refusal.
A complete controlled refusal can establish ineligibility. Attribution remains
unproven. Neither transport failure nor silence is an observed refusal.
