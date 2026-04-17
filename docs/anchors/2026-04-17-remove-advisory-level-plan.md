# Planned Implementation Anchor: Remove Advisory Level

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-remove-advisory-level-intent.md`
- Design anchor: `docs/anchors/2026-04-17-remove-advisory-level-design.md`
- User confirmation: 2026-04-17, user said "Advisory Level feels removable".

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Core enforcement model | Intent and design anchors | `ANCHOR_DEVELOPMENT.md` | Remove advisory-as-level without weakening loader contract | Diff review |
| 2 | User-facing setup guidance | Intent and design anchors | `README.md` | Clear install/update reporting for `Not enforced`, `Guarded`, `Enforced` | Diff review |
| 3 | Active manifest | Design anchor | `.anchor/current.json` | Scope includes current docs and enforcement artifacts | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
