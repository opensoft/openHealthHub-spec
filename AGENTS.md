This is the **spec leg** of openHealthHub (`openhealthhub`): requirements, decisions
and acceptance criteria.

**The project's rules are not here.** They are in the assembly root
`opensoft/openHealthHub`, in `AGENTS-shape.md` — read that before touching anything
that spans the legs. This leg is mounted there at `spec/`, and the other leg,
`opensoft/openHealthHub-code`, beside it at `../code/`, once the root is cloned with
`--recurse-submodules`.

Working here is ordinary — an ordinary repository on an ordinary branch. What
advancing this leg does NOT do is advance the project: that is ONE commit in
`opensoft/openHealthHub` moving the gitlink, `contracts/spec-pin.yaml` and every
workflow `@<sha>` for this leg together.

Being the spec leg confers no authority over specifications. The split is
navigation.

## Feature workflow

Use the checked-out assembly's AGENTS.md, ratified constitution and Spec Kit
core for feature work. In this repository, OpenSpec changes live in openspec/
and individual Spec Kit packages in specs/. Feature 001 documents the existing
offline baseline. Preserve explicit decisions, source links and authority
status. Run Spec Kit prerequisites from the assembly root. The baseline owner
record cannot grant deployment access or approve a new phase.
