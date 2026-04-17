# Planned Implementation Anchor: Guarded Default

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-guarded-default-intent.md`
- Design anchor: `docs/anchors/2026-04-17-guarded-default-design.md`
- User confirmation: 2026-04-17, user said "user default must be Guard level".

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Default enforcement policy | Intent and design anchors | `ANCHOR_DEVELOPMENT.md` | Guarded as minimum default, Not enforced as exception | Diff review |
| 2 | Install and update prompts | Intent and design anchors | `README.md` | Default guarded install and clear fallback reporting | Diff review |
| 3 | Loader completion reporting | Intent and design anchors | `loaders/**` | Agent must report if Guarded default is not reached | Diff review |
| 4 | Active manifest | Design anchor | `.anchor/current.json` | Scope includes guarded default anchors and docs | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
