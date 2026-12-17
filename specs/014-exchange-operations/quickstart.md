# Operator qualification for 014

1. Use the approved launcher and assembly checkout. Protect 002. Set
   `SPECIFY_FEATURE=014-exchange-operations` and
   `SPECIFY_FEATURE_DIRECTORY=spec/specs/014-exchange-operations`.
   Verify [ratification](../../openspec/changes/verify-exchange-operations/decision.md),
   [the predecessor](../013-exchange-upgrades/quickstart.md),
   gitlinks, digests, protected files, core, contracts, scripts, checklist,
   analysis and prerequisites with tasks required.
2. Run locked strict validation on `verify-exchange-operations` and all
   changes. Repeat all inherited input checks, including the private
   peer and runtime inventory. Verify the two exact private releases,
   detached public verification material, guide hashes, separate
   operator and receiver isolation, deadlines and cleanup both on exit
   and abandonment. Stop on any missing check. Record every gate.
3. Reproduce the 975 checks through 013. For each new behavior or finding
   reproduce a failing assertion first. Check new inputs independently
   before execution. From the assembly, run
   `python3 -IB spec/ci/test_trace.py`, `python3 -IB spec/ci/trace.py`
   and `python3 -IB -m unittest discover -s code/operations`.
4. Use the two private predecessor directories under
   `.git/offline/openhealthhub/`. Keep private inputs out of Git.
   Use the packaging and verification procedure in the code README.
   Compare both independent builds and authorize only the exact
   candidate and guide. Use the delivered guide from a clean location.
   The independent controller supplies the declared synthetic targets
   and injects each cause without telling the operator.
5. Verify all native effects, single-generation approval, no disclosures
   or billing and complete teardown. Join results to the exact candidate.
   Repeat cumulative checks, reviews, hosted checks and private fetches.
   Record the [evidence](evidence.md) and blocked claims separately.
   Preserve QA, upstream, clinical, retention and release boundaries.
