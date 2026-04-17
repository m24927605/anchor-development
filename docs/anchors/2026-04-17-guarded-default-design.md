# Design Anchor: Guarded Default

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-guarded-default-intent.md`
- User confirmation: 2026-04-17, user said "user default must be Guard level".

## Approach

Make `Guarded` the default minimum enforcement target:

1. Loader files remain required because they define agent behavior.
2. Installation should also add local guardrails where supported.
3. Update flow should preserve or restore at least `Guarded`.
4. `Not enforced` remains a reportable status only when the user explicitly chooses loader-only setup or local guardrails are unavailable.
5. `Enforced` remains the recommended upgrade for repository or release boundaries.

## Affected Components

- `README.md`
- `ANCHOR_DEVELOPMENT.md`
- `loaders/AGENTS.md`
- `loaders/CLAUDE.md`
- `loaders/cursor-rules.md`
- `.anchor/current.json`
- `docs/anchors/2026-04-17-guarded-default-*.md`

## Risks and Trade-offs

- Some agent tools may not have a local adapter yet; the docs should require the agent to report that blocker instead of silently accepting loader-only setup.
- `Guarded` is still bypassable by unrestricted shell access, so docs must keep recommending `Enforced` for merge or release protection.
- Making `Guarded` default adds setup work, but it better matches the project goal of preventing common bypasses.

## Acceptance Criteria

- Install guidance says the default target is `Guarded`.
- Update guidance says existing projects should preserve or restore at least `Guarded`.
- `Not enforced` is framed as an explicit exception.
