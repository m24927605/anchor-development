# Intent Anchor: Multi-Agent Parallel Development

- Risk tier: Tier 2
- Problem: Parallel AI agents can each follow the overall project scope while still colliding with each other or changing files outside their assigned ownership.
- Motivation: Support multi-agent development where every agent has an explicit Anchor Development assignment, bounded file scope, and verifiable gates.
- Scope:
  - Add optional per-agent assignments to the active anchor manifest.
  - Add validator support for checking a specific agent's staged or changed files.
  - Update Git hooks so `ANCHOR_AGENT_ID` narrows local validation to one agent assignment.
  - Document the main-agent integration contract and worker-agent responsibilities.
- Out of scope:
  - Implementing a scheduler or task queue.
  - Resolving merge conflicts automatically.
  - Trusting agent self-reports without file, test, review, or CI evidence.
- Acceptance criteria:
  - Manifest template shows how to define per-agent scopes.
  - `anchor_check.py --agent <id>` validates files against that agent's assignment.
  - Hook adapters support `ANCHOR_AGENT_ID`.
  - Docs state that each parallel agent must have an assignment anchor and disjoint ownership unless the plan explicitly allows shared files.
- User confirmation: 2026-04-17, user wants multi-agent parallel development where every agent follows Anchor Development.
