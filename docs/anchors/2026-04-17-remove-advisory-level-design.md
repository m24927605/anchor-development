# Design Anchor: Remove Advisory Level

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-remove-advisory-level-intent.md`
- User confirmation: 2026-04-17, user said "Advisory Level feels removable".

## Approach

Make the enforcement taxonomy explicit:

1. Loader files and prompt rules remain installation artifacts, but they do not create an enforcement level.
2. A project without local hooks, write wrappers, CI required checks, branch protection, or release gates reports `Not enforced`.
3. `Guarded` covers local enforcement that catches common bypasses but can still be skipped by unrestricted shell access.
4. `Enforced` covers repository or platform gates that block merge or release.

## Affected Components

- `README.md`
- `ANCHOR_DEVELOPMENT.md`
- `.anchor/current.json`
- `docs/anchors/2026-04-17-remove-advisory-level-*.md`

## Risks and Trade-offs

- Existing users may remember `Advisory`; the docs should make the rename clear by explaining that prompt-only setup is `Not enforced`.
- Removing `Advisory` should not imply loader files are useless; they remain the agent behavior contract.
- Install instructions should still support starting with loaders, while being honest that this is not enforcement.

## Acceptance Criteria

- Enforcement tables list only `Guarded` and `Enforced`.
- Prompt-only setup is described as `Not enforced`, not as a level.
- Update paths start from loader-only setup rather than `Advisory`.
