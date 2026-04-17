# Intent Anchor: Git Hook Guard

- Risk tier: Tier 2
- Problem: Some AI agents can still drift away from Anchor Development unless local Git operations are guarded.
- Motivation: Add Git hooks as a local Guarded enforcement path so unanchored staged diffs and Tier 2 or Tier 3 commit messages are blocked before they enter history.
- Scope:
  - Add a `pre-commit` hook adapter that validates the active manifest and staged diff scope.
  - Add a `commit-msg` hook adapter that validates Tier 2 and Tier 3 commit navigation metadata.
  - Add `anchor_check.py --staged` support so hooks do not need to generate changed-file lists.
  - Update documentation and install guidance to include Git hook guardrails.
- Out of scope:
  - Preventing `--no-verify`; that remains a known Guarded-level bypass.
  - Replacing CI or branch protection.
  - Implementing every agent-specific write wrapper.
- Acceptance criteria:
  - The hook adapter files are present under `adapters/git/`.
  - `anchor_check.py --staged` validates staged paths.
  - README describes installing Git hooks as part of default Guarded setup.
  - Local validation passes for manifest and changed-file scope.
- User confirmation: 2026-04-17, user plans to use Git commit hooks or pre-check hooks.
