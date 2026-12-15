# Input review before feature selection

Reviewed on 2026-12-14. These observations concern specific Git objects and
distribution bytes. The separate checkout, Spec Kit analysis, execution
preflight, acceptance tests and admission are still outstanding. Repeat the
entry checks against the selected checkout before the first test run.

## Starting commits

GitHub main refs and local Linux remote-tracking refs agreed with the
[decision record](owner-ratification.md). Reading the committed objects
directly avoided the pending edits in the older checkout. Both assembly
gitlinks matched the contract commits. SHA-256 over sorted, NUL-separated
recursive Git tree records rejoined with one LF after each record matched
both manifests.

| Input | SHA-256 |
| --- | --- |
| Specification tree | `b3fcf68aa8eb3eca7b0f9f6673681248bb109f74927a3e86eb8dbbaffbbd730a` |
| Code tree | `5959f03b5570bf5f252c2a7fa01ee4177a3fd7f0c18525518e83595e1c44b13a` |
| [Upstream lock](../../../contracts/upstreams.lock.json) | `e53c186cb1f8990e02f30f73f8c9572ef849363ab08d3cf1ddfc8d9712d2a78d` |
| [Mapping](../../../contracts/v1/openchart-mapping.json) | `b29b3169874e0e5a372c8af6e90874ef360c635d81a443667d8891a5ee01168b` |

All 11 copied shape files matched their digests. The code launcher pins
matched the lock and mapping bytes. For each of openChart and openPractice,
the three private bare repository heads matched the lock and the two
component gitlinks matched their assembly. Both packaged copies of
clinical-facts 2.0 and both of patient-link 1.0 matched the canonical
openPractice schemas and their individual SHA-256 values. No private
repository contents were copied into the change.

## OpenEMR input

The [release](https://github.com/openemr/openemr/releases/tag/v8_6_0) tag
resolved to the [design's pinned commit](design.md#reproducible-source).
The downloaded release archive was 231252857 bytes. The SHA-256 of the
archive matched both the published checksum file and GitHub's asset digest.
The archive version file declares 8.6.0. For each source below the Git blob
ID computed from the archived bytes matched the same path at the pinned commit.

| Read surface | Observed projection | Required control |
| --- | --- | --- |
| [Encounter](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/FhirEncounterService.php#L125-L145) | Version is 1 and status is finished. | Compare the same unsigned and signed encounter. Neither field alone can establish signing. |
| [Encounter diagnosis](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/Condition/FhirConditionEncounterDiagnosisService.php#L291-L305) | The projection uses [Condition metadata](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/Condition/Trait/FhirConditionTrait.php#L54-L62) with a fixed version and a fallback time. | Compare a repeat read, a real correction and a different assertion. Neither read order nor time supplies a predecessor. |
| [Verification status](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/Condition/Trait/FhirConditionTrait.php#L251-L258) | A missing verification value defaults to confirmed. | Compare an explicitly confirmed diagnosis with one that lacks verification. Require independent evidence of the clinician's action on the exact revision. |
| [Provenance](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/src/Services/FHIR/FhirProvenanceService.php#L109-L150) | The target is formed from the resource type and ID. Recorded time can come from the last update. | Distinguish an attributed update from an attestation to a particular revision. |
| [Patient scopes](https://github.com/openemr/openemr/blob/0900a6230f1186322dd5c68cb807a58e9eca5aea/Documentation/api/AUTHORIZATION.md#L370-L390) | The documentation lists read and search for the four selected resources. | Observe the actual permitted reads under distinct synthetic bindings and loss of permission. |

These findings constrain the [assessment](specs/openemr-read-assessment/spec.md).
None demonstrates how a running source responds, whether further evidence
exists elsewhere, or whether an administrative action took effect in time.

## PHP dependencies in the release archive

The root `composer.json` allows PHP 8.4.0. The shipped autoloader checks
`PHP_VERSION_ID >= 80401`. Five locked Symfony packages (error-handler,
stopwatch, string, var-dumper and var-exporter) require at least 8.4.1.
Select a pinned PHP runtime satisfying that floor and check all 33 declared
extensions and transitive platform requirements before exercising the instance.

The SHA-256 of the archived `composer.lock` is
`9f942cc2652ed8e3e0b072c9094e3f0d3f47c54ff4e6c257fdf4141ae0d1f301`.
The archived `vendor/composer/installed.json` has SHA-256
`143efb8d28ffd34ac22c81aec8a6a657b867e52be06423fafaaeb810edc7e8bc`.
For reproduction, compare the lock's production packages with the installed
inventory by name, version, source reference and distribution reference.
All 187 matched, with no extra packages. The inventory marks development
mode off. This verifies archive metadata only. The PHP runtime, extensions
and disposable database still need qualification.
