# 015 · Synthetic admission and archive

On 19 December 2026 the primary coordinator applied [Q11](../../openspec/changes/archive/2026-12-19-add-persistent-deployment-profile/decision.md) to the candidate below after the independent assessment and hosted checks. The owner subsequently authorized merging the three PRs and archiving 015. The [amendment](../../openspec/changes/archive/2026-12-19-amend-015-synthetic-qualification/decision.md) governs the simulation.

This closes T015–T017, original tasks 5.1–5.3 and amendment tasks 4.1–4.2. The [canonical profile](../../openspec/specs/persistent-deployment-profile/spec.md) carries all nine requirements and 37 scenarios. The amendment’s PD5 already matched the profile when archived.

## Exact candidate

| Repository | Assessed commit | Merge commit | Hosted checks |
|---|---|---|---|
| [Assembly #16](https://github.com/opensoft/openHealthHub/pull/16) | `fab1f90076c79c7c01e45c3b76e4bc50fe25c851` | `40da8ea5671cbd6a95ef3841a27a33d6c05f5adb` | [1 job](https://github.com/opensoft/openHealthHub/actions/runs/50520181450) |
| [Specification #16](https://github.com/opensoft/openHealthHub-spec/pull/16) | `5321cbf64004dc78b276b4c7e250b7f051a2576f` | `b4c17a2eacc158203c2c97bc97f15f619b79cc06` | [1 job](https://github.com/opensoft/openHealthHub-spec/actions/runs/50518785108) |
| [Code #14](https://github.com/opensoft/openHealthHub-code/pull/14) | `80e05c97065f220f5f4daf498d13f8cd04fb6977` | `0f8c7c0735369fceaa0d1278dce658fe2bee7d2c` | [8 jobs](https://github.com/opensoft/openHealthHub-code/actions/runs/50518795177) |

Each merge preserved the complete reviewed tree. This archival record and later pin updates do not transfer qualification to a new fingerprint.

| Detached record | SHA-256 |
|---|---|
| Release fingerprint | `3b9b8dc4438cb25b3ac44123d27fd4a5966fa79ba76a820c7e330fd104ec7399` |
| Installation scope | `7bfc6874ed2df2f84ce7069f0075b1b44acdaaab55b5df62e54b4bfeefb375eb` |
| Formen Lead Security report | `d56c44a1146358eabc9ab73e0ed206fca4ea0440b0300cc3921e96bb91e8122b` |
| Independent proof index | `4bf72e9cd7827ab9e1af20798a93153c19d75ce90b6946cc1341cb8b6d45d9b1` |
| Q11 decision | `0832432fd99037581c56341bb801e83f08147b447e0f43ee90d3c638f1d065a1` |

## Evidence and limits

- **T015** · The owner-appointed local Formen Lead Security assessor verified all 37 synthetic scenarios. The coordinator matched all 17 candidate inputs. The evidence includes 55 specification tests, 244 host tests, 137 isolated tests and historical receipts for the 1,075 inherited checks. Earlier failed recovery attempts received no credit.
- **T016** · Both component trees, private fetches and lockstep pins were verified in the assembly workflow. All ten Actions jobs passed. SonarCloud passed the assembly and cancelled both component runs with no remaining annotations. Sourcery skipped all three private PRs. Retry attempts for unavailable checks returned HTTP 404. Independent reviewers established equivalent coverage for each affected revision under Q10. No skipped or cancelled check counted as a pass.
- **T017** · The 58 mandatory evidence entries and separate provider decisions cleared the synthetic gates. The zero-credit trial took 60 seconds. The final simulation completed 288 consecutive intervals in 1,440.001 real seconds with a minimum margin of 767 ms. Cold recovery and failover reached verified pause in 2,331 ms and 31,991 ms.

The [scenario map](matrix.md) preserves planning status. The [evidence register](evidence.md) records earlier attempts and their limits. Private review exports retain their original expiration limits.

All eight site retention policies remain open. The exercise supplies no evidence of staffed 24-hour operation. Site acceptance, installation, activation, deployment, clinical access and QA changes remain outside this decision.
