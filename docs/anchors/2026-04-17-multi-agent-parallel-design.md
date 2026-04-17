# Design Anchor: Multi-Agent Parallel Development

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-17-multi-agent-parallel-intent.md`
- User confirmation: 2026-04-17, user wants multi-agent parallel development where every agent follows Anchor Development.

## Approach

Extend the active manifest with optional `agents` entries:

```json
{
  "agent_id": "worker-docs",
  "role": "worker",
  "assignment_anchor": "docs/anchors/03-plan.md#docs-worker",
  "plan_items": ["2"],
  "allowed_files": ["docs/**"],
  "blocked_files": ["src/**"],
  "required_checks": ["markdownlint"],
  "status": "active"
}
```

Validation rules:

1. The global manifest gates and global file scope still apply.
2. When `--agent <id>` is supplied, changed files must also fit that agent's `allowed_files`.
3. Agent-level `blocked_files` override agent-level and global allowed patterns.
4. Each agent must have an `assignment_anchor`, `allowed_files`, and `status`.
5. Shared files are allowed only when the plan and manifest assign them deliberately.

## Affected Components

- `adapters/ci/anchor_check.py`
- `adapters/git/pre-commit`
- `templates/anchor/current.json`
- `README.md`
- `ANCHOR_DEVELOPMENT.md`
- `.anchor/current.json`
- `docs/anchors/2026-04-17-multi-agent-parallel-*.md`

## Risks and Trade-offs

- Per-agent scope validation depends on each agent using the correct `ANCHOR_AGENT_ID`; CI still needs global validation as the repository boundary.
- Shared files can cause conflicts; they should be minimized and called out in the planned implementation anchor.
- Agent-specific checks are useful local evidence but should not replace integration checks owned by the main agent.

## Acceptance Criteria

- Agents can validate local work with `ANCHOR_AGENT_ID=<id> .git/hooks/pre-commit`.
- CI remains compatible when no `--agent` is supplied.
- The manifest template documents multi-agent assignments without making them mandatory for single-agent work.
