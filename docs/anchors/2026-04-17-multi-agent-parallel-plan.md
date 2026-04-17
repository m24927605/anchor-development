# Planned Implementation Anchor: Multi-Agent Parallel Development

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-multi-agent-parallel-intent.md`
- Design anchor: `docs/anchors/2026-04-17-multi-agent-parallel-design.md`
- User confirmation: 2026-04-17, user wants multi-agent parallel development where every agent follows Anchor Development.

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | Per-agent manifest validation | Design anchor | `adapters/ci/anchor_check.py` | Agent assignment validation and scope narrowing | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
| 2 | Hook adapter integration | Design anchor | `adapters/git/pre-commit` | `ANCHOR_AGENT_ID` support for local agent-specific guardrails | Hook command review |
| 3 | Manifest template | Design anchor | `templates/anchor/current.json` | Clear optional `agents` example | JSON parse |
| 4 | Documentation | Intent and design anchors | `README.md`, `ANCHOR_DEVELOPMENT.md` | Multi-agent contract and integration ownership | Diff review |
| 5 | Active manifest | Design anchor | `.anchor/current.json` | Scope includes multi-agent files and anchors | `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` |
