# openHealthHub specifications

[Assembly](https://github.com/opensoft/openHealthHub) · [Offline checker](https://github.com/opensoft/openHealthHub-code)

Phase 1 defines an exchange contract for synthetic comparisons. The OpenSpec change is a proposal. Passing tests do not ratify a production contract or approve a site change.

- [Why this change exists](openspec/changes/define-exchange-baseline/proposal.md)
- [Architecture and recovery](openspec/changes/define-exchange-baseline/design.md)
- [Exchange routing](openspec/changes/define-exchange-baseline/specs/exchange-routing/spec.md)
- [EHR 2.0 acceptance](openspec/changes/define-exchange-baseline/specs/ehr2-compatibility/spec.md)
- [Versioned billing profile and examples](contracts/v1/README.md)
- [Exact upstream inputs](contracts/upstreams.lock.json)
- [Phase 1 checklist and follow-up](openspec/changes/define-exchange-baseline/tasks.md)

Validate from this directory with `npx --yes @fission-ai/openspec@1.2.0 validate define-exchange-baseline --strict`. Use the assembly guide to run the comparison. Only synthetic fixtures belong here.
