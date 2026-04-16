# Planned Implementation Anchor: Commit Navigation Index

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-16-commit-navigation-index-intent.md`
- Design anchor: `docs/anchors/2026-04-16-commit-navigation-index-design.md`
- User confirmation: 2026-04-16, user said "ok,go".

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Anchor records | This file set | `docs/anchors/**` | Clear intent, design, and plan trace | File review |
| 2 | Commit format | Design anchor | `ANCHOR_DEVELOPMENT.md` | Navigation fields and Tier 2/3 scope | Diff review |
| 3 | User docs | Intent anchor | `README.md` | Existing project usage and CI command | Diff review |
| 4 | Template | Design anchor | `templates/git/commit-message.txt` | Copyable commit format | File review |
| 5 | Validator | Design anchor | `adapters/ci/anchor_check.py` | Required fields, source heading lookup, useful errors | Python compile and sample runs |
