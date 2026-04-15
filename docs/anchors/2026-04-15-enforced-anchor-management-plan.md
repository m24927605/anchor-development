# Planned Implementation Anchor: Enforced Anchor Management

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-15-enforced-anchor-management-intent.md`
- Design anchor: `docs/anchors/2026-04-15-enforced-anchor-management-design.md`
- User confirmation: 2026-04-15, user said "go".

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Anchor records | This file set | `docs/anchors/**` | Scope and acceptance clarity | File review |
| 2 | Machine-readable template | Design anchor | `templates/anchor/current.json` | Required state fields and examples | JSON parse |
| 3 | CI validator | Design anchor | `adapters/ci/anchor_check.py` | Field validation, glob scope checks, useful errors | Python compile and sample runs |
| 4 | CI adapter | Design anchor | `adapters/ci/github-actions.yml` | Required check usability | YAML review |
| 5 | Documentation | Intent and design anchors | `README.md`, `ANCHOR_DEVELOPMENT.md` | Enforcement mode clarity and limits | Diff review |
