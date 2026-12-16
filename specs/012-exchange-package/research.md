# Design decisions for 012

See the [ratified design](../../openspec/changes/package-exchange-runtime/design.md)
and [011 service contract](../011-exchange-recovery/contracts/recovery.md).

## Build identity

The existing `code/ci/Dockerfile.delivery` exchange and recovery targets
contain debug executables or tests. Select the dependency and bare runtime
stages separately. Empty compiler outputs and offline crate caches populated
from the immutable builder are independent per invocation. Copy only named
committed inputs. Use the locked optimized Rust build with a constant work
path, normalized metadata and an explicit file list. Do not include test
drivers. Compare complete archive bytes in addition to individual hashes.

Record the actual code commit used for the build and the exact specification
revision providing contracts. Include the assembly baseline identifying the
predecessor. A self-referential final assembly commit would be impossible
to embed. Link later pins and merge-tree verification in evidence instead.
Private dependencies and their licenses remain separately supplied, with
identities and redistribution limits in the inventory.

## Trust and runtime

Use a detached Ed25519 signature with OpenSSL. Provision the expected
public key and the initial verification tool separately. An installer
cannot trust a key or executable obtained solely from an unverified
archive. Keep the signing key in a separate disposable process. The
operator supplies release identity, site input and runtime references over
private channels. No package feature generates a grant, default key,
clinical record or clock. The typed Rust boot record and signed command
protocol remain the final service boundary.

Use Linux amd64 and the pinned Debian 12 runtime in the [plan](plan.md).
Enter a private namespace as the runtime user with a read-only base, no
host volumes or routes, and private volatile storage. The release service
uses the 011 PostgreSQL socket and independent witness. Keep test controls
and peer provisioning on the external qualification side. Distribute
administration and participant tools as separate clients, with their
existing role and transport constraints. Keep the service disabled until
the authorized parties act separately.

## Interruption and scope

Use a single installation per private target. Bind ownership to the
verified plan, target and release. Prepare files and the database privately,
publish only complete state and serialize lifecycle calls. Recover incomplete
setup only inside a verified reservation. An ambiguous ownership marker or
missing committed ledger fails closed. Do not repair an existing release
by reinitializing it. A deliberate transition to another version belongs
to 013. Preserve the reproducible release inputs, never a populated site.
