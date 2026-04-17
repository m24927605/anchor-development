# Design Anchor: Git Hook Guard

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-git-hook-guard-intent.md`
- User confirmation: 2026-04-17, user plans to use Git commit hooks or pre-check hooks.

## Approach

Add a portable Git hook adapter:

1. `pre-commit` calls `anchor_check.py --manifest .anchor/current.json --staged`.
2. `commit-msg` validates the active manifest first.
3. `commit-msg` validates commit navigation metadata only for Tier 2 and Tier 3 manifests.
4. Hook scripts locate the repository root with `git rev-parse --show-toplevel`.
5. Hook scripts remain dependency-free and call the existing Python validator.

## Affected Components

- `adapters/ci/anchor_check.py`
- `adapters/git/pre-commit`
- `adapters/git/commit-msg`
- `README.md`
- `ANCHOR_DEVELOPMENT.md`
- `.anchor/current.json`
- `docs/anchors/2026-04-17-git-hook-guard-*.md`

## Risks and Trade-offs

- Git hooks are local and can be bypassed with `--no-verify`; they are Guarded, not Enforced.
- Hooks only protect Git commit flow. Agents that write files without committing still need preflight/write wrappers or CI.
- Commit metadata validation must stay scoped to Tier 2 and Tier 3 so normal Tier 0 and Tier 1 work stays lightweight.

## Acceptance Criteria

- Staged diff validation can be run without temp files.
- Commit message validation uses the same required fields as CI.
- Documentation distinguishes Git hooks from CI branch protection.
