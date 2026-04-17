# Planned Implementation Anchor: Enforced Level Selection

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-16-enforced-level-selection-intent.md`
- Design anchor: `docs/anchors/2026-04-16-enforced-level-selection-design.md`
- User confirmation: 2026-04-16, user selected "Enforced".

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Enforcement-level reporting rule | Intent and design anchors | `README.md`, `ANCHOR_DEVELOPMENT.md`, `loaders/**` | Install/update reporting behavior | Diff review |
| 2 | Active anchor manifest | Design anchor | `.anchor/current.json` | Confirmed gates, allowed files, required checks | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
| 3 | Required CI workflow | Design anchor | `.github/workflows/anchor-check.yml` | Pull request diff and commit validation | YAML review |
| 4 | Platform gate | Design anchor | GitHub branch protection | Required status check cannot be bypassed by the agent | GitHub repository settings check |
