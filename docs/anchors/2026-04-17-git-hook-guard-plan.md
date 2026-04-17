# Planned Implementation Anchor: Git Hook Guard

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-git-hook-guard-intent.md`
- Design anchor: `docs/anchors/2026-04-17-git-hook-guard-design.md`
- User confirmation: 2026-04-17, user plans to use Git commit hooks or pre-check hooks.

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Staged diff support | Design anchor | `adapters/ci/anchor_check.py` | Correct staged file discovery and existing CLI compatibility | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
| 2 | Git hook adapter | Design anchor | `adapters/git/pre-commit`, `adapters/git/commit-msg` | Blocks staged scope drift and Tier 2/3 weak commit messages | Manual hook command review |
| 3 | Documentation | Intent and design anchors | `README.md`, `ANCHOR_DEVELOPMENT.md` | Git hooks described as default Guarded local guardrails | Diff review |
| 4 | Active manifest | Design anchor | `.anchor/current.json` | Scope includes hook adapter and anchors | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
