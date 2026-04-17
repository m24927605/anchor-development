# Intent Anchor: Guarded Default

- Risk tier: Tier 2
- Problem: Loader-only setup is not enforceable, so the default installation outcome should not be `Not enforced`.
- Motivation: Make `Guarded` the minimum default for users so common local bypasses are blocked unless the user explicitly accepts weaker protection.
- Scope:
  - State that `Guarded` is the default minimum enforcement target.
  - Update install and update prompts to install local guardrails by default where supported.
  - Treat `Not enforced` as an explicit exception, not a default.
  - Keep `Enforced` as the stronger repository or platform boundary.
- Out of scope:
  - Removing loader files.
  - Requiring CI for every project.
  - Implementing new local adapters for tools that do not yet have one.
- Acceptance criteria:
  - README says default install/update should reach `Guarded`.
  - Core spec says loader-only setup is incomplete unless explicitly accepted.
  - Loader instructions tell agents to report when the default `Guarded` target is not reached.
- User confirmation: 2026-04-17, user said "user default must be Guard level".
