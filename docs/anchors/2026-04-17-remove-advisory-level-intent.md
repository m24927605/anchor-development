# Intent Anchor: Remove Advisory Level

- Risk tier: Tier 2
- Problem: `Advisory` is described as an enforcement level even though prompt-only guidance is not an enforcement boundary.
- Motivation: Avoid giving users a false sense that loader files alone provide enforceable protection.
- Scope:
  - Remove `Advisory` from the enforcement level model.
  - Treat loader-only installations as not enforced yet.
  - Keep `Guarded` and `Enforced` as the real enforcement levels.
  - Update install and update prompts so agents report `Not enforced`, `Guarded`, or `Enforced`.
- Out of scope:
  - Removing loader files.
  - Removing lightweight Tier 0 and Tier 1 behavior.
  - Changing validator behavior.
- Acceptance criteria:
  - Core docs no longer list `Advisory` as an enforcement level.
  - README no longer tells users to upgrade from `Advisory`.
  - Install/update prompts still ask whether the user wants to adjust enforcement.
  - The active manifest allows and tracks this documentation change.
- User confirmation: 2026-04-17, user said "Advisory Level feels removable".
