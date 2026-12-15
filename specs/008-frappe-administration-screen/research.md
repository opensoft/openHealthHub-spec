# Research · 2026-12-15

## Browser dependency and sandbox

Use the locally cached Linux amd64 image
`mcr.microsoft.com/playwright@sha256:02bbb2155cd7109e3e9c741941097ed1608cf8b6fa44ee2595896da2bdc1f471`.
Its metadata identifies v1.62.0-noble, Ubuntu 24.04.4, Node 24.18.0 and
browser revision 1234. Its package listing from `dpkg-query -W` hashes to
`4c256a025f773400ca665455b221c8092bccd55d09b83faa7bf32aafc2aa1279`.
Use the full Chromium 151.0.7922.34 binary, SHA-256
`0b20b130e7edd9dd51873be867761295fe0cfad490c2b9a64f95bd3cfc08fa71`.

The [driver](https://registry.npmjs.org/playwright-core/-/playwright-core-1.62.0.tgz)
has SHA-256 `257b0e29fb807039d3d67fe7c9188a2b9696403c57821b10cb6c8d635e39789a`.
Its published SHA-512 integrity matched on acquisition and the browser
manifest identifies revision 1234. The matching
[Playwright profile](https://github.com/microsoft/playwright/blob/v1.62.0/utils/docker/seccomp_profile.json)
has SHA-256 `cc3e61cabda6bbc1e53e54d27ba4d55a9d3be829b6dd1a596f4a7b31b1cc7849`.
Retain its deny-by-default policy. Use only on this disposable browser,
which needs unprivileged namespaces for isolation. See the
[container guidance](https://playwright.dev/docs/docker) and
[explicit sandbox option](https://playwright.dev/docs/api/class-browsertype#browser-type-launch).
Use a nonroot process, private shared memory and independent observation
of nested renderer isolation. An inherited container filter alone is
insufficient evidence. Never disable sandboxing, grant host capabilities
or use a personal browser profile.

## Browser and service boundary

Keep the [007 installation](../007-frappe-integration/research.md).
The existing direct client sends a closed set of POST headers and only
the session cookie. A separate same-origin browser entry can process
browser metadata, filter framework cookies and delegate to that same
closed client. Exposing general Desk or relaxing the original parser
would expand the surface beyond the approved operations. Return only
the mapped role at login. Keep the separate participant keys and
independent outcome observer in the exchange fixture.

A lost response does not establish refusal. The screen must invalidate
in-flight work on account changes, treat uncertain mutations as unresolved
and require a fresh check. New sessions must be possible after a reload
without retaining a token. The browser must receive no control-pipe
authority. Verify the role with independent state and receipt comparisons.

## Container policy selected at preflight

The upstream seccomp policy permits the chroot call only when the
container itself has CAP_SYS_CHROOT. With every outer capability dropped,
Chromium failed while creating its inner sandbox. For the browser process
only, derive the launch profile from the verified upstream bytes by
clearing the capability selector on that single allow rule. Serialize as
sorted compact JSON. Require SHA-256
`8c2830720316af9db07c4564a5665dd761947c0d6dd17953e68faf1366491762`.
The kernel still requires authority in the caller's own namespace.
Grant no outer capability. Verify the nonroot process, read-only root,
no new privileges, nested renderer namespaces and added renderer filter
separately. No host policy changes or unsandboxed fallback.
