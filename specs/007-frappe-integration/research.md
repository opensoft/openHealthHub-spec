# Decisions and clarification · 2026-12-15

The [ratification](../../openspec/changes/verify-frappe-sessions/decision.md)
resolves authority and scope. The scan of roles, data, failure states,
interfaces, scale, assumptions and observable outcomes found no owner-level
ambiguity. Cookie clients exercise the browser protocol. No UI is requested.

1. Use the locally available upstream Frappe 15.128.0 distribution at
   `frappe/erpnext@sha256:5892977201bf5c40146f39f5ecaa84c43a626d1652153c2187ef3b645f859f67`.
   Install only Frappe and exchange_admin. A shared bench risks existing
   users and retained state. Preserve 005's simulated coverage separately.
2. The pinned installer in `frappe/installer.py` installs apps from the site
   apps list. Create ordinary users through the User document and use
   normal HTTP login. Neither a handcrafted session nor a direct method
   call qualifies. Use private MariaDB and Redis on volatile storage.
3. The pinned `frappe/app.py` initializes the request before authentication
   completes. Resolve the binding inside the method, with current enabled
   account, cookie session and explicit CSRF header. The framework accepts
   form and token alternatives. Limit the synthetic site's ingress to the
   required paths, methods, content and headers before argument normalization.
4. Split Frappe and Rust into isolated processes with independent storage.
   A private loopback channel carries bounded operations to a controller
   associated with the current account. Keep participant, signing, delivery
   and transport material outside the site. Use direct Rust and receiver
   observations to establish effects even on a lost reply.
5. The runtime image adds Debian MariaDB and Redis to the pinned base.
   Record the exact local image digest and dependency inventory. Never use
   a floating image when the approved inputs are absent.
