# Design Anchor: Enforced Anchor Management

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-15-enforced-anchor-management-intent.md`
- User confirmation: 2026-04-15, user said "go".

## Approach

Add a portable enforcement layer that complements the existing loaders:

1. Keep loaders as the prompt-level contract.
2. Add a machine-readable current anchor manifest template.
3. Add a dependency-free validator script for CI and local hooks.
4. Add CI adapter examples so unanchored changes can be blocked outside the agent.
5. Document enforcement modes and their limits.

## Affected Components

- `ANCHOR_DEVELOPMENT.md`
- `README.md`
- New `templates/anchor/current.json`
- New `adapters/ci/anchor_check.py`
- New `adapters/ci/github-actions.yml`
- New anchor files under `docs/anchors/`

## Risks and Trade-offs

- A local validator cannot prevent bypass when an agent has unrestricted shell write access.
- CI examples are only enforceable when projects enable branch protection and required checks.
- Glob matching must stay simple and portable; advanced policy engines are out of scope for this change.
- The template should be strict enough to validate scope without forcing every project into one issue tracker or PR workflow.

## Acceptance Criteria

- The validator accepts a manifest, base ref, and head ref.
- The validator checks required fields and changed files against `allowed_files` and `blocked_files`.
- Docs clearly distinguish advisory, guarded, and enforced modes.
- Existing Claude Code hook adapter remains compatible.
