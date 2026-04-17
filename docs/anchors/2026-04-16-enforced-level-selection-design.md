# Design Anchor: Enforced Level Selection

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-16-enforced-level-selection-intent.md`
- User confirmation: 2026-04-16, user selected "Enforced".

## Approach

Install the repository-level enforcement artifacts directly in this repository:

1. Use `.anchor/current.json` as the active machine-readable scope manifest.
2. Copy the CI adapter workflow into `.github/workflows/anchor-check.yml`.
3. Keep the workflow on `pull_request` so enforcement happens before merge.
4. Use `--validate-commits` so Tier 2 and Tier 3 commits carry navigation metadata.
5. Treat branch protection as the final platform gate and report whether it was configured.

## Affected Components

- `.anchor/current.json`
- `.github/workflows/anchor-check.yml`
- `README.md`
- `ANCHOR_DEVELOPMENT.md`
- `loaders/AGENTS.md`
- `loaders/CLAUDE.md`
- `loaders/cursor-rules.md`
- `docs/anchors/2026-04-16-enforced-level-selection-*.md`

## Risks and Trade-offs

- The workflow only blocks merges when GitHub branch protection requires the check.
- The active manifest must be updated for future anchored changes or CI will reject out-of-scope diffs.
- Commit validation may reject older or casual commits in a pull request if they lack Anchor Development metadata.

## Acceptance Criteria

- Manifest validation passes locally.
- The workflow file is present at the standard GitHub Actions location.
- Branch protection status is reported before finishing.
