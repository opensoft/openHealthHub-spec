# Participant session model

- Assignment — immutable per launch. A trusted run maps one role to its
  TLS context, server and scope. A separate display maps the tenant and
  route to safe aliases. A fresh channel binds one process to each end.
- Review — one current state, unsigned 64-bit revision, digest and two
  independent booleans. Initial disabled is revision zero, empty digest
  and both false. A draft, pause or active state needs a positive revision
  and 64 lowercase hexadecimal characters. Active requires both grants.
- Decision — one applicable operation and random confirmation bound to the
  entire review. Selecting another operation, bad input, cancellation,
  replacement, expiry, dispatch and exit invalidate it. At most one in flight.
- Outcome — definitive refusal, expired, confirmed or uncertain. A successful
  mutation flips only the assigned bit and advances by one without overflow.
  Preserve digest and state except active withdrawal moves to paused.
  A fresh editor draft replaces the digest and clears both choices.
  Publication or resume belongs exclusively to independent approval.
- Observation — compare authoritative state, audit outcome and receiver
  count. Keep no client history. Run material and keys expire on teardown
  or at 24 hours from creation, whichever is first. Redacted audit exports
  expire within 30 days. Keep no raw data in evidence.
