# Intent Anchor: Enforced Level Selection

- Risk tier: Tier 2
- Problem: The repository documents Enforced mode but was not itself configured with an active anchor manifest and required CI workflow.
- Motivation: Make this repository use the same repository-boundary enforcement model it recommends to downstream projects.
- Scope:
  - Add an active `.anchor/current.json` manifest for this change.
  - Add a GitHub Actions workflow that runs `anchor_check.py` with commit navigation validation.
  - Keep the previously added install/update enforcement-level reporting rules.
  - Identify any branch protection setup that still requires platform configuration.
- Out of scope:
  - Changing the validator semantics.
  - Rewriting existing enforcement documentation.
  - Guaranteeing branch protection without repository admin permissions.
- Acceptance criteria:
  - `.anchor/current.json` exists and passes manifest validation.
  - `.github/workflows/anchor-check.yml` exists and invokes the CI adapter.
  - The workflow validates changed files and Tier 2 or Tier 3 commit metadata.
  - The final report states the current enforcement status and any manual platform setup still needed.
- User confirmation: 2026-04-16, user selected "Enforced".
