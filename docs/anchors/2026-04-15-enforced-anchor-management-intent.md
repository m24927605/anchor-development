# Intent Anchor: Enforced Anchor Management

- Risk tier: Tier 2
- Problem: Users can install Anchor Development but agents with direct write or shell access can still skip anchor gates.
- Motivation: Make the project explicit about the difference between prompt guidance, local guardrails, and enforceable delivery gates.
- Scope:
  - Add machine-readable anchor state examples.
  - Add a portable diff validator that CI can run.
  - Add CI adapter examples for required anchor checks.
  - Update documentation to describe advisory, guarded, and enforced modes.
- Out of scope:
  - Building a full package manager or hosted enforcement service.
  - Replacing agent-specific hooks already provided in `adapters/claude-code`.
  - Enforcing filesystem permissions from this repository alone.
- Acceptance criteria:
  - A user can copy an anchor manifest template into a project.
  - A user can run a validator that fails when changed files are outside anchor scope.
  - README explains how existing projects update to enforced mode.
  - The main spec states that prompt-only instructions are advisory unless paired with tool, CI, or branch gates.
- User confirmation: 2026-04-15, user said "go".
